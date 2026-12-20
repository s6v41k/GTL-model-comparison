#!/usr/bin/env python3
"""End-to-end tests of run_experiment.py against a stub Hermes (no model is called).

Run:  python tests/test_harness.py
Each scenario runs the real runner in a subprocess with --runs-dir pointing at a
temporary folder that is deleted afterwards. Exit code 0 = all passed.
"""
from __future__ import annotations

import csv
import json
import os
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = str(ROOT / "run_experiment.py")
FAKE = ROOT / "tests" / "fake_hermes.py"


def q(path) -> str:
    return shlex.quote(str(path).replace("\\", "/"))


PY = q(sys.executable)
HERMES = f"{PY} {q(FAKE)}"

results: list[tuple[str, bool, str]] = []


def run(tmp: Path, *args: str, env: dict | None = None, hermes: str = HERMES):
    cmd = [sys.executable, "-I", RUNNER, "--hermes-bin", hermes, "--runs-dir", str(tmp / "runs"),
           "--cooldown", "0", *args]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=dict(os.environ, **(env or {})), cwd=str(ROOT), timeout=120)


def rows(tmp: Path) -> list[dict]:
    p = tmp / "runs" / "results.csv"
    return list(csv.DictReader(p.open(encoding="utf-8"))) if p.exists() else []


def check(name: str, cond: bool, detail: str = "") -> None:
    results.append((name, bool(cond), detail))


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)

        # 1. dry run, stream mode
        t = base / "a"; t.mkdir()
        r = run(t, "--dry-run")
        rs = rows(t)
        check("dry-run completes", r.returncode == 0 and len(rs) == 1 and rs[0]["status"] == "completed", r.stdout[-300:])
        check("dry-run goes to _dryrun", (t / "runs" / "_dryrun" / "gemma-4-31b" / "1" / "report.md").exists())
        check("stream mode records tokens + tool calls", rs and rs[0]["total_tokens"] == "1500" and rs[0]["tool_calls_web"] == "2")
        check("prompt hash recorded", rs and len(rs[0]["prompt_sha256"]) == 64)
        check("completed run has an empty error field", rs and rs[0]["error"] == "")
        check("environment.txt written", (t / "runs" / "environment.txt").exists())

        # 2. real run needs --yes
        r = run(t, "--models", "glm-5.3", "--reps", "1")
        check("refuses real run without --yes", r.returncode != 0 and "--yes" in (r.stdout + r.stderr))

        # 3. z mode + skip on rerun
        t = base / "b"; t.mkdir()
        args = ["--mode", "z", "--yes", "--models", "glm-5.3,intellect-4", "--reps", "2"]
        r = run(t, *args)
        rs = rows(t)
        check("z mode: 4 runs completed", r.returncode == 0 and len(rs) == 4 and all(x["status"] == "completed" for x in rs))
        check("z mode: cost and aux tokens recorded", rs[0]["estimated_cost_usd"] == "0.0" and rs[0]["total_tokens_incl_aux"] == "1600")
        check("interleaved order (rep 1 of all models first)", [x["rep"] for x in rs] == ["1", "1", "2", "2"])
        r = run(t, *args)
        check("rerun skips completed runs", r.returncode == 0 and len(rows(t)) == 4 and "skip" in r.stdout)

        # 4. rate limit: two in a row -> stop, exit 4
        t = base / "c"; t.mkdir()
        r = run(t, "--yes", "--models", "glm-5.3,intellect-4,gemma-4-31b", "--reps", "1",
                "--retry-rate-limited", "0", env={"FAKE_HERMES": "rate_limit"})
        rs = rows(t)
        check("rate limit: classified, stops after 2, exit 4",
              r.returncode == 4 and [x["status"] for x in rs] == ["rate_limited", "rate_limited"], r.stdout[-300:])

        # 5. budget guard with limit 0 and a run that reports a cost
        t = base / "d"; t.mkdir()
        r = run(t, "--mode", "z", "--yes", "--models", "glm-5.3,intellect-4", "--reps", "1",
                env={"FAKE_HERMES": "cost"})
        check("budget 0: aborts after a non-zero cost, exit 3", r.returncode == 3 and len(rows(t)) == 1 and "BUDGET GUARD" in r.stdout)

        # 6. projected cost check
        t = base / "e"; t.mkdir()
        r = run(t, "--mode", "z", "--yes", "--models", "glm-5.3", "--reps", "3", "--budget-usd", "0.02",
                env={"FAKE_HERMES": "cost"})
        check("projection stops BEFORE the run that would overspend",
              r.returncode == 3 and len(rows(t)) == 1 and "Aborting before starting" in r.stdout, r.stdout[-300:])

        # 7. timeout kills the process quickly
        t = base / "f"; t.mkdir()
        r = run(t, "--yes", "--models", "glm-5.3", "--reps", "1", "--timeout", "3", env={"FAKE_HERMES": "slow"})
        rs = rows(t)
        check("timeout: status=timeout and returns fast",
              rs and rs[0]["status"] == "timeout" and float(rs[0]["wall_time_s"]) < 15, str(rs[:1]))

        # 8. secrets never reach disk
        t = base / "g"; t.mkdir()
        leaky = base / "leaky.py"
        leaky.write_text(
            "import os, sys\n"
            "if '--version' in sys.argv:\n    print('Hermes leaky stub'); sys.exit(0)\n"
            "sys.stderr.write('key=' + os.environ['TEST_API_KEY'] + ' sk-abcdefghijklmnopqrstuvwxyz123456\\n')\n"
            "sys.stdout.write('# report ' + os.environ['TEST_API_KEY'] + '\\n')\n", encoding="utf-8")
        r = run(t, "--mode", "z", "--yes", "--models", "glm-5.3", "--reps", "1",
                hermes=f"{PY} {q(leaky)}", env={"TEST_API_KEY": "supersecretvalue12345"})
        blob = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (t / "runs").rglob("*") if p.is_file())
        check("secret scrubbing (files)", "supersecretvalue12345" not in blob and "sk-abcdefghijkl" not in blob and "[REDACTED]" in blob)
        check("secret scrubbing (console)", "supersecretvalue12345" not in r.stdout + r.stderr)

        # 9. paid model must not slip through the zero budget
        t = base / "h"; t.mkdir()
        mf = base / "paid.yaml"
        mf.write_text("dry_run_model: p\nmodels:\n  - {key: p, provider: openrouter, model_id: x/y, pricing: paid}\n", encoding="utf-8")
        r = run(t, "--yes", "--models-file", str(mf), "--models", "p", "--reps", "1")
        check("paid model refused with budget 0", r.returncode != 0 and "Refusing" in (r.stdout + r.stderr))

    width = max(len(n) for n, _, _ in results)
    failed = 0
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name:<{width}}" + ("" if ok or not detail else f"   <- {detail}"))
        failed += not ok
    print(f"\n{len(results) - failed}/{len(results)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
