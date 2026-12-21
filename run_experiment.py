#!/usr/bin/env python3
"""Experiment 1 runner: every model x N repetitions, one fresh Hermes session each.

For each run it saves the raw report to runs/<model>/<rep>/report.md and appends
one row to runs/results.csv (wall time, tokens, cost if reported, status, errors,
exact model IDs, Hermes version, prompt hash, date).

Two ways to call Hermes (both documented in the Hermes CLI reference):
  --mode stream (default)  hermes chat --oneshot --query-file <file> --format stream-json
                           + --ignore-rules (no memory / preloaded skills)  + -t <toolsets>
                           + --max-turns.  Gives tokens, tool calls, exit code.
                           Does NOT give a dollar cost -> only free models allowed
                           unless --allow-untracked-cost.
  --mode z                 hermes -z "<prompt>" --usage-file usage.json
                           Gives tokens AND estimated_cost_usd, but -z has no
                           per-run toolset/memory flags: isolate with a dedicated
                           Hermes profile (--profile gtl-bench, see README).

Safety:
  * Needs --yes for anything except --dry-run / --plan.
  * Budget guard: aborts before a run if (spent + largest cost seen for that model)
    would exceed --budget-usd, and right after any run that crosses it.
    Limit 0 means "no money at all": any non-zero cost aborts.
  * Secrets: keys are only read from the environment / .env, never printed, and
    every file we write is scrubbed of anything that looks like a key.

Examples:
  python run_experiment.py --plan
  python run_experiment.py --dry-run                      # 1 cheap model, 1 repetition
  python run_experiment.py --dry-run --models glm-5.3     # dry run on a model that answers today
  python run_experiment.py --yes --reps 3                 # the real experiment
  python run_experiment.py --yes --models nemotron-3.5-lightning,glm-5.3 --reps 1
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import os
import platform
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "task"))
from render_prompt import render, sha256  # noqa: E402

FIELDS = [
    "run_id", "phase", "started_utc", "model_key", "model_id", "model_reported", "provider",
    "rep", "attempt", "mode", "profile", "toolsets", "max_turns", "reasoning", "run_budget_s", "prompt_file", "prompt_sha256",
    "hermes_version", "status", "exit_code", "wall_time_s", "api_calls", "input_tokens",
    "output_tokens", "reasoning_tokens", "cache_read_tokens", "cache_write_tokens",
    "total_tokens", "total_tokens_incl_aux", "estimated_cost_usd", "tool_calls_total",
    "tool_calls_web", "report_words", "report_path", "session_id", "error",
    # filled in by hand from notes/lab-notebook.md (the runner never overwrites them)
    "manual_interventions", "intervention_types", "minutes_of_my_time", "notes",
]

RATE_LIMIT_HINTS = ["rate limit", "rate-limit", "rate_limit", "ratelimit", "429",
                    "too many requests", "quota", "free-models-per-day", "credits"]


# ----------------------------------------------------------------------------- secrets
SECRET_NAME = re.compile(r"(KEY|TOKEN|SECRET|PASSWORD)", re.I)
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_\-]{16,}"),
    re.compile(r"nvapi-[A-Za-z0-9_\-]{16,}"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}"),
]


def scrub(text: str) -> str:
    """Remove anything that looks like an API key before text touches disk or screen."""
    if not text:
        return text
    for name, value in os.environ.items():
        if SECRET_NAME.search(name) and len(value) >= 8:
            text = text.replace(value, "[REDACTED]")
    for pat in SECRET_PATTERNS:
        text = pat.sub("[REDACTED]", text)
    return text


def load_dotenv(path: Path) -> None:
    """Minimal .env reader. Existing environment variables win. Values are never printed."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip(), v.strip().strip('"').strip("'")
        if k and v and k not in os.environ:
            os.environ[k] = v


# ----------------------------------------------------------------------------- budget
class BudgetExceeded(RuntimeError):
    pass


class Budget:
    def __init__(self, limit_usd: float, max_tokens: int, spent: float = 0.0, tokens: int = 0):
        self.limit_usd, self.max_tokens = limit_usd, max_tokens
        self.spent, self.tokens = spent, tokens
        self.max_cost: dict[str, float] = collections.defaultdict(float)
        self.max_run_tokens: dict[str, int] = collections.defaultdict(int)

    def check_before(self, model_key: str) -> None:
        projected = self.spent + self.max_cost[model_key]
        if projected > self.limit_usd + 1e-12:
            raise BudgetExceeded(
                f"projected cost ${projected:.4f} (spent ${self.spent:.4f} + largest run of "
                f"{model_key} ${self.max_cost[model_key]:.4f}) exceeds limit ${self.limit_usd:.4f}")
        if self.max_tokens and self.tokens + self.max_run_tokens[model_key] > self.max_tokens:
            raise BudgetExceeded(
                f"projected tokens {self.tokens + self.max_run_tokens[model_key]} exceed "
                f"--max-total-tokens {self.max_tokens}")

    def record(self, model_key: str, cost: float | None, tokens: int | None) -> None:
        c, t = cost or 0.0, tokens or 0
        self.spent += c
        self.tokens += t
        self.max_cost[model_key] = max(self.max_cost[model_key], c)
        self.max_run_tokens[model_key] = max(self.max_run_tokens[model_key], t)
        if self.spent > self.limit_usd + 1e-12:
            raise BudgetExceeded(f"spent ${self.spent:.4f} passed limit ${self.limit_usd:.4f}")
        if self.max_tokens and self.tokens > self.max_tokens:
            raise BudgetExceeded(f"tokens {self.tokens} passed --max-total-tokens {self.max_tokens}")


# ----------------------------------------------------------------------------- hermes calls
def split_cmd(s: str) -> list[str]:
    return shlex.split(s, posix=True)


def kill_tree(p: subprocess.Popen) -> None:
    try:
        if os.name == "posix":
            os.killpg(os.getpgid(p.pid), signal.SIGKILL)
        else:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)],
                           capture_output=True, check=False)
    except (ProcessLookupError, PermissionError, OSError):
        p.kill()


def run_proc(cmd: list[str], stdin_text: str | None, timeout: int):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")  # same encoding on any OS
    kw: dict = dict(stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                    encoding="utf-8", errors="replace", env=env)
    kw["stdin"] = subprocess.PIPE if stdin_text is not None else subprocess.DEVNULL
    if os.name == "posix":
        kw["start_new_session"] = True  # lets us kill Hermes' child processes on timeout
    p = subprocess.Popen(cmd, **kw)
    try:
        out, err = p.communicate(stdin_text, timeout=timeout)
        return p.returncode, out, err, False
    except subprocess.TimeoutExpired:
        kill_tree(p)
        out, err = p.communicate()
        return None, out or "", err or "", True


def hermes_version(hermes_cmd: list[str]) -> str:
    try:
        rc, out, err, _ = run_proc(hermes_cmd + ["--version"], None, 60)
        line = (out or err).strip().splitlines()[0] if (out or err).strip() else "unknown"
        return scrub(line)
    except (OSError, IndexError):
        return "unknown (hermes not runnable)"


def build_cmd(a, model: dict, prompt: str, usage_path: Path, prompt_path: Path):
    """Return argv. The prompt goes via --query-file (stream) or argv (z), never via stdin:
    on Windows a blocking stdin write would defeat the timeout when Hermes hangs."""
    base = split_cmd(a.hermes_bin)
    if a.profile:
        base += ["-p", a.profile]
    if a.mode == "z":
        return base + ["-z", prompt, "--provider", model["provider"], "-m", model["model_id"],
                       "--usage-file", str(usage_path)]
    cmd = base + ["chat", "--oneshot", "--query-file", str(prompt_path), "--format", "stream-json",
                  "--provider", model["provider"], "-m", model["model_id"],
                  "-t", a.toolsets, "--ignore-rules"]
    if a.max_turns:
        cmd += ["--max-turns", str(a.max_turns)]
    if a.reasoning:
        cmd += ["--reasoning", a.reasoning]
    if a.run_budget:
        cmd += ["--run-budget", str(a.run_budget)]
    if a.isolate_config:
        cmd += ["--ignore-user-config"]
    return cmd


def blank_metrics() -> dict:
    return dict(report="", session_id="", model_reported="", api_calls=None, input_tokens=None,
                output_tokens=None, reasoning_tokens=None, cache_read_tokens=None,
                cache_write_tokens=None, total_tokens=None, total_tokens_incl_aux=None,
                cost=None, completed=None, partial=False, error="", tools=collections.Counter(),
                events_raw="", usage_raw="")


def parse_stream(stdout: str) -> dict:
    m = blank_metrics()
    texts, result = [], None
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        t = ev.get("type")
        if t == "system" and ev.get("subtype") == "init":
            m["model_reported"], m["session_id"] = ev.get("model", ""), ev.get("session_id", "")
        elif t == "text":
            texts.append(ev.get("text", ""))
        elif t == "tool_use":
            m["tools"][ev.get("name", "?")] += 1
        elif t == "result":
            result = ev
    m["events_raw"] = stdout
    if result:
        tok = result.get("tokens") or {}
        m["report"] = result.get("text") or "".join(texts)
        m["session_id"] = result.get("session_id") or m["session_id"]
        m["input_tokens"], m["output_tokens"] = tok.get("input"), tok.get("output")
        m["cache_read_tokens"], m["cache_write_tokens"] = tok.get("cache_read"), tok.get("cache_write")
        m["total_tokens"] = tok.get("total")
        m["completed"] = result.get("exit_code") == 0 and not result.get("error")
        m["error"] = result.get("error") or ""
    else:
        m["report"] = "".join(texts)
        m["error"] = "no terminal 'result' event in stream"
    return m


def parse_usage(stdout: str, usage_path: Path) -> dict:
    m = blank_metrics()
    m["report"] = stdout.strip()
    if not usage_path.exists():
        m["error"] = "usage file missing"
        return m
    raw = usage_path.read_text(encoding="utf-8", errors="replace")
    m["usage_raw"] = raw
    try:
        u = json.loads(raw)
    except json.JSONDecodeError:
        m["error"] = "usage file not valid JSON"
        return m
    tot = u.get("total_including_auxiliary") or {}
    m.update(session_id=u.get("session_id", ""), model_reported=u.get("model", ""),
             api_calls=u.get("api_calls"), input_tokens=u.get("input_tokens"),
             output_tokens=u.get("output_tokens"), reasoning_tokens=u.get("reasoning_tokens"),
             cache_read_tokens=u.get("cache_read_tokens"), cache_write_tokens=u.get("cache_write_tokens"),
             total_tokens=u.get("total_tokens"), total_tokens_incl_aux=tot.get("total_tokens"),
             cost=tot.get("estimated_cost_usd", u.get("estimated_cost_usd")))
    m["partial"] = bool(u.get("partial") or u.get("failed") or u.get("interrupted"))
    m["completed"] = u.get("completed")
    if u.get("turn_exit_reason") and m["completed"] is False:
        m["error"] = str(u["turn_exit_reason"])
    return m


def classify(timed_out: bool, rc, m: dict, stderr: str) -> str:
    words = len(m["report"].split())
    if timed_out:
        return "timeout"
    if rc == 0 and words > 0 and m["completed"] is not False and not m["partial"]:
        return "completed"
    blob = f"{stderr}\n{m['error']}\n{m['report'][:1500]}".lower()
    if any(h in blob for h in RATE_LIMIT_HINTS):
        return "rate_limited"
    if words > 0:
        return "partial"
    return "failed"


# ----------------------------------------------------------------------------- bookkeeping
def utcnow() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def append_row(csv_path: Path, row: dict) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    exists = csv_path.exists() and csv_path.stat().st_size > 0
    if exists:
        with csv_path.open(encoding="utf-8", newline="") as f:
            header = next(csv.reader(f), [])
        if header != FIELDS:
            sys.exit(f"ERROR: {csv_path} has a different column layout than this script. "
                     f"Move it aside (e.g. to results.old.csv) and rerun.")
    with csv_path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        if not exists:
            w.writeheader()
        w.writerow(row)


def read_rows(csv_path: Path) -> list[dict]:
    if not csv_path.exists():
        return []
    with csv_path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(scrub(text), encoding="utf-8", newline="\n")


def record_environment(runs_dir: Path, hermes_ver: str, models_yaml: Path) -> None:
    out = runs_dir / "environment.txt"
    if out.exists():
        return
    try:
        freeze = subprocess.run([sys.executable, "-m", "pip", "freeze"], capture_output=True,
                                text=True, timeout=120).stdout
    except (OSError, subprocess.TimeoutExpired):
        freeze = "(pip freeze failed)"
    lines = [
        f"recorded_utc: {utcnow().isoformat(timespec='seconds')}",
        f"platform: {platform.platform()}",
        f"python: {sys.version.split()[0]}",
        f"hermes: {hermes_ver}",
        f"models_yaml_sha256: {sha256(models_yaml.read_text(encoding='utf-8'))}",
        f"rubric_yaml_sha256: {sha256((ROOT / 'rubric.yaml').read_text(encoding='utf-8'))}"
        if (ROOT / "rubric.yaml").exists() else "rubric_yaml_sha256: (missing)",
        "", "pip freeze:", freeze,
    ]
    write_text(out, "\n".join(lines))


def archive_old(run_dir: Path, attempts_dir: Path, tag: str) -> None:
    if run_dir.exists():
        attempts_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(run_dir), str(attempts_dir / tag))


def already_completed(run_dir: Path) -> bool:
    meta = run_dir / "meta.json"
    if not meta.exists():
        return False
    try:
        return json.loads(meta.read_text(encoding="utf-8")).get("status") == "completed"
    except json.JSONDecodeError:
        return False


# ----------------------------------------------------------------------------- one run
def execute_run(a, model: dict, rep: int, attempt: int, phase: str, prompt: str, prompt_sha: str,
                prompt_file: str, hermes_ver: str, runs_dir: Path, base_dir: Path) -> dict:
    prompt_path = (runs_dir / prompt_file).resolve()
    run_dir = base_dir / model["key"] / str(rep)
    started = utcnow()
    run_id = f"{phase}-{model['key']}-r{rep}-a{attempt}-{started.strftime('%Y%m%dT%H%M%SZ')}"
    run_dir.mkdir(parents=True, exist_ok=True)
    usage_path = run_dir / "usage.json"
    cmd = build_cmd(a, model, prompt, usage_path, prompt_path)

    t0 = time.perf_counter()
    try:
        rc, out, err, timed_out = run_proc(cmd, None, a.timeout)
    except OSError as exc:
        rc, out, err, timed_out = None, "", f"cannot start hermes: {exc}", False
    wall = time.perf_counter() - t0

    m = parse_stream(out) if a.mode == "stream" else parse_usage(out, usage_path)
    status = classify(timed_out, rc, m, err)
    # stderr only explains a failure; on success Hermes writes harmless diagnostics there (e.g. session_id)
    stderr_hint = err.strip().splitlines()[-1] if (err.strip() and status != "completed") else ""
    err_msg = scrub((m["error"] or stderr_hint)[:300])
    if timed_out:
        err_msg = f"timeout after {a.timeout}s"

    report_path = ""
    if m["report"].strip():
        write_text(run_dir / "report.md", m["report"].rstrip() + "\n")
        report_path = str((run_dir / "report.md").relative_to(ROOT)) if run_dir.is_relative_to(ROOT) \
            else str(run_dir / "report.md")
    write_text(run_dir / "stderr.txt", err)
    if m["events_raw"]:
        write_text(run_dir / "events.jsonl", m["events_raw"])
    if m["usage_raw"]:
        write_text(run_dir / "usage.json", m["usage_raw"])

    tools = m["tools"]
    row = {
        "run_id": run_id, "phase": phase, "started_utc": started.isoformat(timespec="seconds"),
        "model_key": model["key"], "model_id": model["model_id"],
        "model_reported": m["model_reported"], "provider": model["provider"], "rep": rep,
        "attempt": attempt, "mode": a.mode, "profile": a.profile or "", "toolsets": a.toolsets
        if a.mode == "stream" else "(profile)", "max_turns": a.max_turns if a.mode == "stream" else "",
        "reasoning": a.reasoning if a.mode == "stream" else "", "run_budget_s": a.run_budget if a.mode == "stream" else "",
        "prompt_file": prompt_file, "prompt_sha256": prompt_sha, "hermes_version": hermes_ver,
        "status": status, "exit_code": "" if rc is None else rc, "wall_time_s": round(wall, 1),
        "api_calls": m["api_calls"], "input_tokens": m["input_tokens"],
        "output_tokens": m["output_tokens"], "reasoning_tokens": m["reasoning_tokens"],
        "cache_read_tokens": m["cache_read_tokens"], "cache_write_tokens": m["cache_write_tokens"],
        "total_tokens": m["total_tokens"], "total_tokens_incl_aux": m["total_tokens_incl_aux"],
        "estimated_cost_usd": m["cost"],
        "tool_calls_total": sum(tools.values()) if a.mode == "stream" else "",
        "tool_calls_web": sum(v for k, v in tools.items() if k.startswith("web")) if a.mode == "stream" else "",
        "report_words": len(m["report"].split()), "report_path": report_path,
        "session_id": m["session_id"], "error": err_msg,
    }
    meta = dict(row, command=[scrub(c) if c != prompt else "<PROMPT>" for c in cmd])
    write_text(run_dir / "meta.json", json.dumps(meta, indent=2, default=str))
    append_row(runs_dir / "results.csv", row)
    return row


# ----------------------------------------------------------------------------- main
def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", help="comma-separated model keys from models.yaml (default: all)")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true", help="1 cheap model, 1 repetition, written to runs/_dryrun")
    ap.add_argument("--plan", action="store_true", help="print what would run and exit (no Hermes call)")
    ap.add_argument("--yes", action="store_true", help="required for a real (non dry-run) experiment")
    ap.add_argument("--mode", choices=["stream", "z"], default="stream")
    ap.add_argument("--hermes-bin", default="hermes", help="command used to start Hermes")
    ap.add_argument("--profile", default="", help="Hermes profile (agent) to use, e.g. gtl-bench")
    ap.add_argument("--toolsets", default="web", help="stream mode: Hermes toolsets (default: web only)")
    ap.add_argument("--max-turns", type=int, default=100, help="stream mode: cap on tool-calling iterations")
    ap.add_argument("--reasoning", default="", help="stream mode: Hermes reasoning effort (none..ultra). "
                    "Unset = whatever the config says, which can differ per model: pin it for fairness")
    ap.add_argument("--run-budget", type=int, default=0,
                    help="stream mode: Hermes wall-clock budget in s (wrap-up notice at 80%%); 0 = off")
    ap.add_argument("--isolate-config", action="store_true",
                    help="stream mode: also pass --ignore-user-config (decide after the dry run)")
    ap.add_argument("--timeout", type=int, default=3600, help="seconds per run")
    ap.add_argument("--cooldown", type=int, default=30, help="seconds to wait between runs")
    ap.add_argument("--retry-rate-limited", type=int, default=1)
    ap.add_argument("--rate-limit-wait", type=int, default=180)
    ap.add_argument("--budget-usd", type=float, default=None, help="default: BUDGET_LIMIT_USD env or 0")
    ap.add_argument("--max-total-tokens", type=int, default=0, help="0 = no token cap")
    ap.add_argument("--allow-untracked-cost", action="store_true",
                    help="allow paid models in stream mode, where Hermes reports no dollar cost")
    ap.add_argument("--force", action="store_true", help="redo runs that already completed")
    ap.add_argument("--prompt", type=Path, default=ROOT / "task" / "prompt_v1.md")
    ap.add_argument("--brief", type=Path, default=ROOT / "task" / "org_brief.md")
    ap.add_argument("--models-file", type=Path, default=ROOT / "models.yaml")
    ap.add_argument("--runs-dir", type=Path, default=ROOT / "runs")
    return ap.parse_args()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):  # never crash on a non-UTF-8 console (e.g. Windows cp1252)
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    a = parse_args()
    load_dotenv(ROOT / ".env")
    limit = a.budget_usd if a.budget_usd is not None else float(os.environ.get("BUDGET_LIMIT_USD", "0") or 0)

    cfg = yaml.safe_load(a.models_file.read_text(encoding="utf-8"))
    catalog = {m["key"]: m for m in cfg["models"]}
    if a.dry_run:
        first = a.models.split(",")[0].strip() if a.models else cfg["dry_run_model"]
        keys, reps, phase = [first], 1, "dryrun"
    else:
        keys = [k.strip() for k in a.models.split(",")] if a.models else list(catalog)
        reps, phase = a.reps, "main"
    unknown = [k for k in keys if k not in catalog]
    if unknown:
        sys.exit(f"ERROR: unknown model key(s) {unknown}; known: {list(catalog)}")
    models = [catalog[k] for k in keys]

    for m in models:
        if m.get("pricing") != "free" and limit <= 0:
            sys.exit(f"ERROR: {m['key']} is not marked free but the budget is 0. Refusing.")
        if m.get("pricing") != "free" and a.mode == "stream" and not a.allow_untracked_cost:
            sys.exit(f"ERROR: {m['key']} is paid and --mode stream reports no dollar cost, so the "
                     f"budget guard could not work. Use --mode z or --allow-untracked-cost.")

    prompt = render(a.prompt, a.brief)
    prompt_sha = sha256(prompt)
    base_dir = a.runs_dir / ("_dryrun" if a.dry_run else "")
    schedule = [(r, m) for r in range(1, reps + 1) for m in models]  # interleaved: rep 1 of all models first

    print(f"phase={phase} mode={a.mode} runs={len(schedule)} budget=${limit:g} "
          f"timeout={a.timeout}s prompt_sha256={prompt_sha[:12]}")
    for r, m in schedule:
        print(f"  rep {r}: {m['key']:<18} {m['provider']}/{m['model_id']}")
    if a.plan:
        cmd = build_cmd(a, models[0], "<PROMPT>", Path("usage.json"), Path("<prompt-file>"))
        print("example command:", " ".join(shlex.quote(c) for c in cmd))
        return 0
    if not a.dry_run and not a.yes:
        sys.exit("Refusing to start a real experiment without --yes (use --dry-run first).")

    hermes_cmd = split_cmd(a.hermes_bin)
    ver = hermes_version(hermes_cmd)
    print(f"hermes: {ver}")
    if ver.startswith("unknown"):
        sys.exit("ERROR: cannot run Hermes. Install it, or pass --hermes-bin.")
    a.runs_dir.mkdir(parents=True, exist_ok=True)
    record_environment(a.runs_dir, ver, a.models_file)
    prompt_file = f"prompts/prompt_{prompt_sha[:12]}.md"
    if not (a.runs_dir / prompt_file).exists():
        write_text(a.runs_dir / prompt_file, prompt)

    results_csv = a.runs_dir / "results.csv"
    prior = [r for r in read_rows(results_csv) if r["phase"] == phase]
    budget = Budget(limit, a.max_total_tokens,
                    spent=sum(float(r["estimated_cost_usd"] or 0) for r in prior),
                    tokens=sum(int(float(r["total_tokens_incl_aux"] or r["total_tokens"] or 0)) for r in prior))
    for r in prior:
        c, t = float(r["estimated_cost_usd"] or 0), int(float(r["total_tokens_incl_aux"] or r["total_tokens"] or 0))
        budget.max_cost[r["model_key"]] = max(budget.max_cost[r["model_key"]], c)
        budget.max_run_tokens[r["model_key"]] = max(budget.max_run_tokens[r["model_key"]], t)

    consecutive_rl = 0
    for i, (rep, model) in enumerate(schedule):
        run_dir = base_dir / model["key"] / str(rep)
        if already_completed(run_dir) and not a.force:
            print(f"skip   {model['key']} rep {rep}: already completed")
            continue
        attempt = 1 + sum(1 for r in prior if r["model_key"] == model["key"] and int(r["rep"]) == rep)
        for tries in range(a.retry_rate_limited + 1):
            try:
                budget.check_before(model["key"])
            except BudgetExceeded as exc:
                print(f"BUDGET GUARD: {exc}. Aborting before starting {model['key']} rep {rep}.")
                return 3
            stamp = utcnow().strftime("%Y%m%dT%H%M%SZ")
            archive_old(run_dir, base_dir / "_attempts", f"{model['key']}-r{rep}-{stamp}")
            print(f"run    {model['key']} rep {rep} attempt {attempt} ...", flush=True)
            row = execute_run(a, model, rep, attempt, phase, prompt, prompt_sha, prompt_file,
                              ver, a.runs_dir, base_dir)
            prior.append(row)
            print(f"  -> {row['status']}  {row['wall_time_s']}s  tokens={row['total_tokens']}  "
                  f"cost={row['estimated_cost_usd']}  words={row['report_words']}  "
                  f"model_reported={row['model_reported'] or '?'}"
                  + (f"  error={row['error']}" if row["error"] else ""))
            if row["model_reported"] and row["model_reported"] != model["model_id"]:
                print(f"  WARNING: Hermes reports model '{row['model_reported']}', expected '{model['model_id']}'")
            try:
                budget.record(model["key"], float(row["estimated_cost_usd"] or 0),
                              int(float(row["total_tokens_incl_aux"] or row["total_tokens"] or 0)))
            except BudgetExceeded as exc:
                print(f"BUDGET GUARD: {exc}. Aborting.")
                return 3
            attempt += 1
            if row["status"] == "rate_limited" and tries < a.retry_rate_limited:
                print(f"  rate limited; waiting {a.rate_limit_wait}s then retrying")
                time.sleep(a.rate_limit_wait)
                continue
            break
        consecutive_rl = consecutive_rl + 1 if row["status"] == "rate_limited" else 0
        if consecutive_rl >= 2:
            print("STOP: two runs in a row were rate limited. The free-tier daily cap is probably "
                  "exhausted. Rerun later (completed runs are skipped), or switch provider.")
            return 4
        if i < len(schedule) - 1 and a.cooldown:
            time.sleep(a.cooldown)

    done = [r for r in read_rows(results_csv) if r["phase"] == phase and r["status"] == "completed"]
    print(f"finished. completed runs in results.csv ({phase}): {len(done)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
