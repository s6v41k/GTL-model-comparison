#!/usr/bin/env python3
"""Tests for the pure parts of run_team.py (config, role files, metric extraction from a Hermes-like SQLite DB).

The Kanban dispatching itself needs a real Hermes and is exercised by the dry run (see README).
Run:  python tests/test_team.py
"""
from __future__ import annotations

import sqlite3
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import run_team as rt  # noqa: E402

PASS = FAIL = 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global PASS, FAIL
    PASS += ok
    FAIL += not ok
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f"  -> {detail}" if detail and not ok else ""))


def main() -> int:
    print("config")
    cfg = rt.load_cfg(ROOT / "team" / "team.yaml")
    check("four roles in pipeline order", [r["key"] for r in cfg["roles"]] == ["collector", "analyst", "mapper", "critic"])
    check("every role has soul and task files", all((ROOT / r["soul"]).exists() and (ROOT / r["task"]).exists() for r in cfg["roles"]))
    check("profile names unique", len({r["profile"] for r in cfg["roles"]}) == 4)
    st = dict(rt.settings(cfg))
    check("memory switched off", st["memory.memory_enabled"] == "false" and st["memory.user_profile_enabled"] == "false")
    check("model comes from models.yaml and is free", st["model.default"] == cfg["model"]["model_id"] and cfg["model"]["pricing"] == "free")
    check("same reasoning as experiment 1", st["agent.reasoning_effort"] == "medium")
    check("skills and delegation are disabled", "skills" in st["agent.disabled_toolsets"] and "delegation" in st["agent.disabled_toolsets"])
    check("web, file and terminal stay enabled", not any(t in cfg["disabled_toolsets"] for t in ("web", "file", "terminal")))
    check("critic is the last role and writes the final file",
          cfg["roles"][-1]["key"] == "critic" and "report.md" in (ROOT / cfg["roles"][-1]["task"]).read_text(encoding="utf-8"))
    check("task bodies point at the shared spec file", all("00_task_prompt.md" in (ROOT / r["task"]).read_text(encoding="utf-8") for r in cfg["roles"]))

    print("metrics from the session database")
    with tempfile.TemporaryDirectory() as t:
        home = Path(t)
        db_dir = home / "profiles" / "gtl-x"
        db_dir.mkdir(parents=True)
        con = sqlite3.connect(db_dir / "state.db")
        con.executescript("""
            CREATE TABLE sessions (id TEXT PRIMARY KEY);
            CREATE TABLE messages (id INTEGER PRIMARY KEY, session_id TEXT, role TEXT, tool_name TEXT, content TEXT);
            CREATE TABLE session_model_usage (session_id TEXT, model TEXT, task TEXT, api_call_count INT, input_tokens INT,
                output_tokens INT, cache_read_tokens INT, cache_write_tokens INT, reasoning_tokens INT,
                estimated_cost_usd REAL, actual_cost_usd REAL);
            INSERT INTO sessions VALUES ('s1'), ('s2'), ('other');
            INSERT INTO session_model_usage VALUES ('s1','m','',3,1000,100,10,0,50,0.0,0.0);
            INSERT INTO session_model_usage VALUES ('s1','m2','title_generation',1,200,20,0,0,0,0.0,0.0);
            INSERT INTO session_model_usage VALUES ('s2','m','',2,500,50,0,0,5,0.0,0.0);
            INSERT INTO session_model_usage VALUES ('other','m','',9,9999,999,0,0,0,0.0,0.0);
            INSERT INTO messages (session_id, role, tool_name) VALUES ('s1','tool','web_search'), ('s1','tool','web_extract'),
                ('s1','tool','write_file'), ('s2','tool','web_search'), ('s2','tool','kanban_complete'), ('s2','assistant',NULL),
                ('other','tool','web_search');
            INSERT INTO messages (session_id, role, content) VALUES ('s1','user','# Kanban task t_aaa: Collect'),
                ('s2','user','# Kanban task t_bbb: Analyse'), ('other','user','# Kanban task t_aaa2: x');
        """)
        con.commit(); con.close()
        rt.STATE_DIRS = home
        m = rt.session_metrics("gtl-x", ["s1", "s2"])
        check("main tokens exclude auxiliary calls and other sessions", m["main_total"] == 1650, str(m))
        check("tokens incl aux add the auxiliary call", m["all_total"] == 1870, str(m))
        check("api calls and reasoning tokens", m["api_calls"] == 5 and m["reasoning"] == 55)
        check("tool counts per name, only tool messages of these sessions",
              m["tools"] == {"web_search": 2, "web_extract": 1, "write_file": 1, "kanban_complete": 1}, str(m["tools"]))
        check("zero cost stays zero", m["cost"] == 0)
        check("sessions are found by task id even without run metadata", rt.sessions_for_task("gtl-x", "t_aaa") == ["s1"],
              str(rt.sessions_for_task("gtl-x", "t_aaa")))
        check("task id must match exactly (t_aaa is not t_aaa2)", "other" not in rt.sessions_for_task("gtl-x", "t_aaa"))
        check("missing database gives zeros", rt.session_metrics("nope", ["s1"])["main_total"] == 0)
        check("no sessions gives zeros", rt.session_metrics("gtl-x", [])["all_total"] == 0)
    print(f"\n{PASS} passed, {FAIL} failed")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
