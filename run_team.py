#!/usr/bin/env python3
"""Experiment 2: the same GTL task done by a team of Hermes profiles on a Kanban board.

Pipeline (team/team.yaml): collector -> analyst -> ATT&CK mapper -> critic. Each role is its own Hermes
profile (own SOUL.md, own session), all on the SAME model, frozen prompt and reasoning level as the
single-agent runs of experiment 1, so any difference is down to the team architecture. The roles pass
files through one shared workspace directory per repetition; the critic writes the final report.md.

Commands (run inside the VM, in the repo copy):
  python run_team.py plan                  # show what would happen, change nothing
  python run_team.py setup                 # create/configure the four profiles (idempotent, no API calls)
  python run_team.py run --yes --reps 1    # one board per repetition; results -> runs/team-<model>/<rep>/ + runs/results.csv
  python run_team.py run --yes --dry-run   # one repetition into runs/_dryrun/
  python run_team.py run --yes --dry-run --resume <board>   # continue an interrupted board (printed when a run stops)

What is scripted and what is not (be honest about it in the paper):
  scripted     profile creation and configuration, board and task creation with dependencies, dispatching,
               polling, metric collection from the Hermes databases, report extraction.
  not scripted taking screenshots of the Kanban dashboard (`hermes dashboard`), judging the team's quality
               (that is score.py + your manual scores), and deciding whether to rerun a blocked task.

Metrics use the same columns as experiment 1 (runs/results.csv, phase 'team', model_key 'team-<model>', mode 'team'):
  wall_time_s   sum of the durations of all worker runs, WITHOUT rate-limited runs, dispatcher gaps and waits for the
                free-tier quota to reset (meta.json keeps the real elapsed time of the invocation)
  tokens        summed over every worker session of the board; total_tokens = main-model calls,
                total_tokens_incl_aux = plus auxiliary calls (page summaries etc.), as in experiment 1
  meta.json     per-role breakdown (active time, tokens, tool calls, attempts)

Safety: free models only (cost must stay 0), keys are never read or printed here (the profiles hold a
copy of ~/.hermes/.env), everything written is scrubbed, a run needs --yes, and two rate-limited attempts in a
row stop the run with exit code 4 exactly like experiment 1.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import run_experiment as rx  # noqa: E402  (FIELDS, scrub, append_row, ...)

HERMES = ["hermes"]
STATE_DIRS = (Path(os.environ.get("HERMES_HOME", "")) if os.environ.get("HERMES_HOME") else Path.home() / ".hermes")


# ----------------------------------------------------------------------------- hermes wrapper
def hx(args: list[str], timeout: int = 180, check: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.run(HERMES + args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=timeout, env=env, stdin=subprocess.DEVNULL)
    if check and p.returncode != 0:
        raise RuntimeError(f"hermes {' '.join(args[:4])} failed ({p.returncode}): {rx.scrub((p.stderr or p.stdout).strip())[-300:]}")
    return p


def hjson(args: list[str], timeout: int = 120):
    out = hx(args, timeout).stdout
    start = min([i for i in (out.find("["), out.find("{")) if i >= 0], default=-1)
    if start < 0:
        raise RuntimeError(f"no JSON in output of hermes {' '.join(args[:4])}: {rx.scrub(out[:200])}")
    return json.loads(out[start:])


def load_cfg(path: Path) -> dict:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    models = {m["key"]: m for m in yaml.safe_load((ROOT / "models.yaml").read_text(encoding="utf-8"))["models"]}
    if cfg["model_key"] not in models:
        sys.exit(f"team.yaml: unknown model_key {cfg['model_key']}")
    cfg["model"] = models[cfg["model_key"]]
    if cfg["model"].get("pricing") != "free":
        sys.exit("run_team.py only runs free models (the budget is zero).")
    return cfg


def profile_home(profile: str) -> Path:
    out = hx(["-p", profile, "config", "path"]).stdout.strip().splitlines()[-1]
    return Path(out).parent


def profile_exists(profile: str) -> bool:
    out = hx(["profile", "list"]).stdout
    return re.search(rf"(^|\s){re.escape(profile)}(\s|$)", out, re.M) is not None


# ----------------------------------------------------------------------------- setup
def settings(cfg: dict) -> list[tuple[str, str]]:
    return [("model.default", cfg["model"]["model_id"]), ("model.provider", cfg["model"]["provider"]),
            ("memory.memory_enabled", "false"), ("memory.user_profile_enabled", "false"),
            ("agent.reasoning_effort", cfg["reasoning"]), ("agent.max_turns", str(cfg["max_turns"])),
            ("agent.disabled_toolsets", "[" + ", ".join(cfg["disabled_toolsets"]) + "]")]


def _seconds(v) -> float:
    """'45m' / '2h' / '90s' / 2700 -> seconds."""
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([smh]?)\s*", str(v))
    if not m:
        return 1e9
    return float(m.group(1)) * {"": 1, "s": 1, "m": 60, "h": 3600}[m.group(2)]


def cmd_setup(a, cfg) -> int:
    for role in cfg["roles"]:
        p = role["profile"]
        if profile_exists(p):
            print(f"profile {p}: exists, reconfiguring")
        else:
            hx(["profile", "create", p, "--clone", "--no-alias"], timeout=300)
            print(f"profile {p}: created (cloned config, key and skills from the default profile)")
        for k, v in settings(cfg):
            hx(["-p", p, "config", "set", k, v])
        soul = (ROOT / role["soul"]).read_text(encoding="utf-8")
        (profile_home(p) / "SOUL.md").write_text(soul, encoding="utf-8", newline="\n")
    print(f"configured {len(cfg['roles'])} profiles for {cfg['model']['model_id']} (memory off, reasoning {cfg['reasoning']}, "
          f"max_turns {cfg['max_turns']}, toolsets disabled: {', '.join(cfg['disabled_toolsets'])})")
    return check_profiles(cfg, quiet=False)


def check_profiles(cfg: dict, quiet: bool = True) -> int:
    bad = []
    for role in cfg["roles"]:
        p = role["profile"]
        try:
            for k, want in (("model.default", cfg["model"]["model_id"]), ("model.provider", cfg["model"]["provider"]),
                            ("memory.memory_enabled", "false"), ("memory.user_profile_enabled", "false")):
                got = hx(["-p", p, "config", "get", k]).stdout.strip().splitlines()[-1].strip().lower()
                if got != want.lower():
                    bad.append(f"{p}: {k} is '{got}', expected '{want}'")
            soul = (profile_home(p) / "SOUL.md").read_text(encoding="utf-8")
            if soul != (ROOT / role["soul"]).read_text(encoding="utf-8"):
                bad.append(f"{p}: SOUL.md differs from {role['soul']}")
        except (RuntimeError, OSError, IndexError) as exc:
            bad.append(f"{p}: {exc}")
    for b in bad:
        print("PROFILE PROBLEM:", b)
    if bad:
        print("Run `python run_team.py setup` and retry.")
        return 1
    if not quiet:
        print("profiles verified (model, provider, memory off, SOUL.md match the repo files)")
    return 0


# ----------------------------------------------------------------------------- metrics from the Hermes databases
def sessions_for_task(profile: str, task_id: str) -> list[str]:
    """Sessions whose first prompt is this Kanban task. Runs that ended in a provider error carry no worker_session_id in
    their metadata, but their sessions (and tokens) exist in the profile database."""
    db = STATE_DIRS / "profiles" / profile / "state.db"
    if not db.exists():
        return []
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        return [r[0] for r in con.execute(
            "SELECT DISTINCT session_id FROM messages WHERE role='user' AND content LIKE ?", (f"# Kanban task {task_id}:%",))]
    except sqlite3.Error:
        return []
    finally:
        con.close()


def session_metrics(profile: str, session_ids: list[str]) -> dict:
    out = {"api_calls": 0, "input": 0, "output": 0, "reasoning": 0, "cache_read": 0, "cache_write": 0,
           "main_total": 0, "all_total": 0, "cost": 0.0, "tools": {}, "found": 0}
    if not session_ids:
        return out
    db = STATE_DIRS / "profiles" / profile / "state.db"
    if not db.exists():
        return out
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        q = ",".join("?" * len(session_ids))
        for task, calls, i, o, r, cr, cw, cost in con.execute(
                f"SELECT task, SUM(api_call_count), SUM(input_tokens), SUM(output_tokens), SUM(reasoning_tokens), "
                f"SUM(cache_read_tokens), SUM(cache_write_tokens), SUM(COALESCE(estimated_cost_usd,0)+COALESCE(actual_cost_usd,0)) "
                f"FROM session_model_usage WHERE session_id IN ({q}) GROUP BY task", session_ids):
            i, o = i or 0, o or 0
            out["all_total"] += i + o
            if (task or "") in ("", "main", "agent"):
                out["main_total"] += i + o
                out["api_calls"] += calls or 0
                out["input"] += i; out["output"] += o; out["reasoning"] += r or 0
                out["cache_read"] += cr or 0; out["cache_write"] += cw or 0
            out["cost"] += cost or 0
        for name, n in con.execute(f"SELECT tool_name, COUNT(*) FROM messages WHERE role='tool' AND session_id IN ({q}) GROUP BY tool_name",
                                   session_ids):
            out["tools"][name or "?"] = n
        out["found"] = con.execute(f"SELECT COUNT(*) FROM sessions WHERE id IN ({q})", session_ids).fetchone()[0]
    finally:
        con.close()
    return out


# ----------------------------------------------------------------------------- one repetition
def slug_part(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def render_body(tpl: str) -> str:
    return tpl.strip() + "\n"


def run_one(a, cfg: dict, rep: int, attempt: int, phase: str, prompt: str, prompt_sha: str, hermes_ver: str, base: Path,
            resume_board: str | None = None) -> dict:
    model_key = "team-" + cfg["model_key"]
    started = rx.utcnow()
    stamp = started.strftime("%Y%m%dT%H%M%SZ")
    run_id = f"{phase}-{model_key}-r{rep}-a{attempt}-{stamp}"
    run_dir = (base / model_key / str(rep)).resolve()
    work = run_dir / "work"
    work.mkdir(parents=True, exist_ok=True)
    if not resume_board:
        (work / "00_task_prompt.md").write_text(prompt, encoding="utf-8", newline="\n")
    board = resume_board or f"gtl-team-{slug_part(cfg['model_key'])}-r{rep}-{stamp.lower()}"
    t0 = time.perf_counter()
    ids: dict[str, str] = {}
    if resume_board:
        # continue a board that was interrupted (typically by the free-tier daily cap): same tasks, same workspace
        by_profile = {r["profile"]: r["key"] for r in cfg["roles"]}
        for t in hjson(["kanban", "--board", board, "list", "--json"]):
            if t.get("assignee") in by_profile:
                ids[by_profile[t["assignee"]]] = t["id"]
        if len(ids) != len(cfg["roles"]):
            sys.exit(f"board {board} does not have one task per role (found {sorted(ids)})")
        ids = {r["key"]: ids[r["key"]] for r in cfg["roles"]}
        for t in hjson(["kanban", "--board", board, "list", "--json"]):
            if t["id"] in ids.values() and t["status"] in ("blocked", "scheduled"):
                hx(["kanban", "--board", board, "unblock", t["id"]])
    else:
        hx(["kanban", "boards", "create", board, "--name", f"GTL team {cfg['model_key']} rep {rep}"])
        prev = None
        for role in cfg["roles"]:
            body_file = run_dir / "task_bodies" / f"{role['key']}.md"
            rx.write_text(body_file, render_body((ROOT / role["task"]).read_text(encoding="utf-8")))
            args = ["kanban", "--board", board, "create", role["title"], "--assignee", role["profile"],
                    "--workspace", f"dir:{work}", "--body-file", str(body_file), "--max-runtime", str(cfg["task_max_runtime"]),
                    "--max-retries", str(cfg["task_max_retries"]), "--idempotency-key", f"{board}-{role['key']}", "--json"]
            if prev:
                args += ["--parent", prev]
            ids[role["key"]] = prev = hjson(args)["id"]
    print(f"  board {board}: " + ", ".join(f"{k}={v}" for k, v in ids.items()), flush=True)

    status, error = "running", ""
    accepted = False
    rate_limited_runs = 0
    deadline = t0 + a.timeout
    last_print = ""
    polls = 0
    epoch0 = time.time() - 5
    by: dict[str, str] = {}
    while True:
        polls += 1
        try:
            hx(["kanban", "--board", board, "dispatch"], timeout=120, check=False)
            tasks = hjson(["kanban", "--board", board, "list", "--json"])
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            error = rx.scrub(str(exc))[:200]
            tasks = []
        by = {t["id"]: t["status"] for t in tasks}
        line = " ".join(f"{k}:{by.get(i, '?')}" for k, i in ids.items())
        if line != last_print:
            print(f"  [{time.perf_counter() - t0:6.0f}s] {line}", flush=True)
            last_print = line
        if tasks and all(by.get(i) == "done" for i in ids.values()):
            status = "done"
            break
        last_id = list(ids.values())[-1]
        ff = work / cfg["final_file"]
        if (getattr(a, "accept_report", False) and tasks and all(by.get(i) == "done" for i in list(ids.values())[:-1])
                and by.get(last_id) != "done" and ff.exists() and ff.read_text(encoding="utf-8", errors="replace").strip()):
            status, error, accepted = "done", f"operator accepted {cfg['final_file']}: the last worker could not close its task ({by.get(last_id)})", True
            break
        stuck = [k for k, i in ids.items() if by.get(i) in ("blocked", "archived")]
        if stuck:
            status, error = "blocked", f"task(s) blocked: {', '.join(stuck)}"
            break
        daily = ""
        if polls % 6 == 0:  # every ~minute; each check starts hermes once per task
            rate_limited_runs = 0  # only runs started in THIS invocation count (a resumed board keeps its old ones)
            for i in ids.values():
                try:
                    rate_limited_runs += sum(r.get("outcome") == "rate_limited" and (r.get("started_at") or 0) >= epoch0
                                             for r in hjson(["kanban", "--board", board, "runs", i, "--json"]))
                except (RuntimeError, subprocess.TimeoutExpired, json.JSONDecodeError):
                    pass
            if rate_limited_runs >= 2:  # a daily cap will not clear in minutes: stop early, `--resume` continues later
                for i in ids.values():
                    if by.get(i) not in ("done", None):
                        m = re.search(r"free-models-per-day.*?resets at (\d\d:\d\d)",
                                      rx.scrub(hx(["kanban", "--board", board, "log", i, "--tail", "20000"], check=False).stdout), re.S)
                        if m:
                            daily = m.group(1)
                            break
        if daily or rate_limited_runs >= a.max_rate_limited:
            status = "rate_limited"
            error = (f"OpenRouter free-models-per-day cap reached (resets at {daily} VM time); continue with --resume {board}" if daily
                     else f"{rate_limited_runs} rate-limited worker runs (provider limit); continue later with --resume {board}")
            break
        if time.perf_counter() > deadline:
            status, error = "timeout", f"board not finished after {a.timeout}s"
            break
        time.sleep(a.poll)
    wall = time.perf_counter() - t0

    if status != "done":  # park whatever is still open so no worker keeps running unnoticed
        for k, i in ids.items():
            if by.get(i) not in ("done", "blocked", "archived"):
                hx(["kanban", "--board", board, "block", i, f"run_team.py stopped the board: {status}"], check=False)

    # ---- collect
    per_role, sess_all, shows = {}, {}, {}
    totals = {"api_calls": 0, "input": 0, "output": 0, "reasoning": 0, "cache_read": 0, "cache_write": 0,
              "main_total": 0, "all_total": 0, "cost": 0.0}
    tools_all: dict[str, int] = {}
    active = 0.0
    excluded_total = 0.0
    for role in cfg["roles"]:
        tid = ids[role["key"]]
        try:
            runs = hjson(["kanban", "--board", board, "runs", tid, "--json"])
            show = hjson(["kanban", "--board", board, "show", tid, "--json"])
        except (RuntimeError, json.JSONDecodeError):
            runs, show = [], {}
        shows[role["key"]] = show
        sessions = [r["metadata"]["worker_session_id"] for r in runs if (r.get("metadata") or {}).get("worker_session_id")]
        sessions = list(dict.fromkeys(sessions + sessions_for_task(role["profile"], tid)))
        m = session_metrics(role["profile"], sessions)
        # runs that ended in a provider limit or were reclaimed (worker killed, e.g. by a WSL restart) are not active work
        max_s = _seconds(cfg["task_max_runtime"])
        secs = sum((r["ended_at"] - r["started_at"]) for r in runs
                   if r.get("ended_at") and r.get("started_at") and r.get("outcome") not in ("rate_limited", "reclaimed")
                   and (r["ended_at"] - r["started_at"]) <= max_s)
        active += secs
        # time of runs that ended in a provider 429 (they often did real work before the final call failed): reported separately
        excl = sum((r["ended_at"] - r["started_at"]) for r in runs
                   if r.get("ended_at") and r.get("started_at") and r.get("outcome") == "rate_limited"
                   and 60 < (r["ended_at"] - r["started_at"]) <= max_s)
        excluded_total += excl
        for k in totals:
            totals[k] += m[k]
        for k, v in m["tools"].items():
            tools_all[k] = tools_all.get(k, 0) + v
        per_role[role["key"]] = {"task_id": tid, "profile": role["profile"], "runs": len(runs),
                                 "outcomes": [r.get("outcome") for r in runs], "active_s": round(secs, 1), "provider_429_runs_s": round(excl, 1),
                                 "api_calls": m["api_calls"], "tokens_main": m["main_total"], "tokens_incl_aux": m["all_total"],
                                 "tool_calls": sum(m["tools"].values()), "tool_calls_web": sum(v for k, v in m["tools"].items() if k.startswith("web")),
                                 "sessions": sessions, "summary": rx.scrub(str(show.get("latest_summary") or ""))[:300]}
        sess_all[role["key"]] = sessions
        try:
            log = hx(["kanban", "--board", board, "log", tid, "--tail", "400000"], check=False).stdout
            rx.write_text(run_dir / "logs" / f"{role['key']}.log", log)
        except subprocess.TimeoutExpired:
            pass
    rx.write_text(run_dir / "board.json", json.dumps({"board": board, "tasks": ids, "show": shows}, indent=2, default=str))

    report_text = ""
    rf = work / cfg["final_file"]
    if rf.exists():
        report_text = rf.read_text(encoding="utf-8", errors="replace")
    report_path = ""
    if status == "done" and report_text.strip():
        rx.write_text(run_dir / "report.md", report_text.rstrip() + "\n")
        report_path = str((run_dir / "report.md").relative_to(ROOT)) if run_dir.is_relative_to(ROOT) else str(run_dir / "report.md")
        final = "completed"
    elif status == "done":
        final, error = "failed", f"board done but {cfg['final_file']} is missing or empty"
    else:
        final = {"rate_limited": "rate_limited", "timeout": "timeout"}.get(status, "failed")
    if totals["cost"] > 0:
        error = (error + "; " if error else "") + f"NON-ZERO COST reported: {totals['cost']:.4f} USD"

    row = {
        "run_id": run_id, "phase": phase, "started_utc": started.isoformat(timespec="seconds"), "model_key": model_key,
        "model_id": cfg["model"]["model_id"], "model_reported": cfg["model"]["model_id"], "provider": cfg["model"]["provider"],
        "rep": rep, "attempt": attempt, "mode": "team", "profile": ",".join(r["profile"] for r in cfg["roles"]),
        "toolsets": "web,file,terminal,todo,kanban", "max_turns": cfg["max_turns"], "reasoning": cfg["reasoning"],
        "run_budget_s": a.timeout, "prompt_file": "00_task_prompt.md", "prompt_sha256": prompt_sha, "hermes_version": hermes_ver,
        "status": final, "exit_code": "", "wall_time_s": round(active, 1), "api_calls": totals["api_calls"],
        "input_tokens": totals["input"], "output_tokens": totals["output"], "reasoning_tokens": totals["reasoning"],
        "cache_read_tokens": totals["cache_read"], "cache_write_tokens": totals["cache_write"],
        "total_tokens": totals["main_total"], "total_tokens_incl_aux": totals["all_total"],
        "estimated_cost_usd": round(totals["cost"], 6),
        "tool_calls_total": sum(v for k, v in tools_all.items() if not k.startswith("kanban")),
        "tool_calls_web": sum(v for k, v in tools_all.items() if k.startswith("web")),
        "report_words": len(report_text.split()), "report_path": report_path,
        "session_id": ";".join(sess_all.get("critic", [])), "error": error,
    }
    meta = dict(row, operator_accepted_report=accepted, provider_429_runs_s=round(excluded_total, 1), board=board, elapsed_s_this_invocation=round(wall, 1), resumed=bool(resume_board), per_role=per_role,
                tools_all=tools_all,
                note="wall_time_s = sum of worker run durations excluding rate-limited runs (no dispatcher gaps, no waiting for the "
                     "free-tier quota to reset); elapsed_s_this_invocation is the real elapsed time of this invocation")
    rx.write_text(run_dir / "meta.json", json.dumps(meta, indent=2, default=str))
    rx.append_row(a.runs_dir / "results.csv", row)
    return row


# ----------------------------------------------------------------------------- commands
def cmd_plan(a, cfg) -> int:
    prompt = rx.render(a.prompt, a.brief)
    print(f"model       : {cfg['model']['model_id']} (free)\nprompt sha  : {rx.sha256(prompt)[:12]} (same frozen prompt as experiment 1)")
    print(f"reps        : {a.reps}   timeout per board: {a.timeout}s   per task: {cfg['task_max_runtime']}, retries {cfg['task_max_retries']}")
    print("pipeline    : " + " -> ".join(f"{r['key']} ({r['profile']})" for r in cfg["roles"]))
    print(f"toolsets off: {', '.join(cfg['disabled_toolsets'])}")
    print(f"output      : runs/team-{cfg['model_key']}/<rep>/report.md (+ work/, logs/, meta.json), row in runs/results.csv")
    return 0


def cmd_run(a, cfg) -> int:
    if not a.yes:
        sys.exit("Refusing to run without --yes (it makes real API calls to a free model). Use `plan` to preview.")
    if check_profiles(cfg):
        return 1
    prompt = rx.render(a.prompt, a.brief)
    sha = rx.sha256(prompt)
    ver = rx.hermes_version(HERMES)
    phase, reps = ("dryrun", 1) if a.dry_run else ("main", a.reps)
    base = a.runs_dir / ("_dryrun" if a.dry_run else "")
    rx.record_environment(a.runs_dir, ver, ROOT / "models.yaml")
    print(f"phase={phase} reps={reps} model={cfg['model']['model_id']} prompt_sha256={sha[:12]} hermes={ver}")
    done_rows = rx.read_rows(a.runs_dir / "results.csv")
    consecutive = 0
    resume = a.resume
    if resume:
        m = re.search(r"-r(\d+)-\d{8}t", resume)
        if not m:
            sys.exit("--resume needs a board slug like gtl-team-glm-5-3-r1-20261220t214013z")
        reps_list = [int(m.group(1))]
    else:
        reps_list = list(range(1, reps + 1))
    for rep in reps_list:
        run_dir = base / ("team-" + cfg["model_key"]) / str(rep)
        if rx.already_completed(run_dir):
            print(f"rep {rep}: already completed, skipping")
            continue
        attempt = 1 + sum(1 for r in done_rows if r["model_key"] == "team-" + cfg["model_key"] and r["phase"] == phase and r["rep"] == str(rep))
        if run_dir.exists() and not resume:
            rx.archive_old(run_dir, a.runs_dir / "_attempts", f"team-{cfg['model_key']}-r{rep}-a{attempt - 1}-{int(time.time())}")
        print(f"rep {rep}: attempt {attempt} ...", flush=True)
        row = run_one(a, cfg, rep, attempt, phase, prompt, sha, ver, base, resume_board=resume)
        done_rows.append({k: str(v) for k, v in row.items()})
        print(f"  -> {row['status']}  {row['wall_time_s']}s  tokens={row['total_tokens']}  words={row['report_words']}"
              + (f"  error={row['error']}" if row["error"] else ""))
        consecutive = consecutive + 1 if row["status"] == "rate_limited" else 0
        if consecutive >= 2:
            print("STOP: two repetitions in a row were rate limited. Rerun later (completed repetitions are skipped).")
            return 4
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["plan", "setup", "run"])
    ap.add_argument("--config", type=Path, default=ROOT / "team" / "team.yaml")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--yes", action="store_true", help="confirm real API calls")
    ap.add_argument("--dry-run", action="store_true", help="one repetition into runs/_dryrun/")
    ap.add_argument("--timeout", type=int, default=7200, help="seconds per board (default 7200)")
    ap.add_argument("--poll", type=int, default=10, help="seconds between board polls")
    ap.add_argument("--accept-report", action="store_true",
                    help="with --resume: if every task but the last is done and the final file exists, accept the board even though the "
                         "last worker could not close its task (recorded in the error column and in meta.json as an operator decision)")
    ap.add_argument("--max-rate-limited", type=int, default=6, help="rate-limited worker runs per board before giving up")
    ap.add_argument("--resume", metavar="BOARD", help="continue an interrupted board (e.g. after the free-tier daily cap reset)")
    ap.add_argument("--runs-dir", type=Path, default=ROOT / "runs")
    ap.add_argument("--prompt", type=Path, default=ROOT / "task" / "prompt_v1.md")
    ap.add_argument("--brief", type=Path, default=ROOT / "task" / "org_brief.md")
    ap.add_argument("--hermes", default="hermes", help="hermes command (default: hermes)")
    a = ap.parse_args()
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    global HERMES
    HERMES = rx.split_cmd(a.hermes)
    cfg = load_cfg(a.config)
    return {"plan": cmd_plan, "setup": cmd_setup, "run": cmd_run}[a.cmd](a, cfg)


if __name__ == "__main__":
    sys.exit(main())
