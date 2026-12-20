#!/usr/bin/env python3
"""STUB that imitates the parts of the Hermes CLI the harness uses. For tests only.

It never calls a model. Its "reports" are marked FAKE so they cannot be mistaken
for real output. Behaviour is chosen with the FAKE_HERMES env var:
  ok (default) | rate_limit | fail | slow | cost   ("cost" reports a non-zero price)

Mimics (per the Hermes CLI reference):
  fake_hermes.py --version
  fake_hermes.py [-p NAME] chat --oneshot --query-file FILE --format stream-json ...
  fake_hermes.py [-p NAME] -z "<prompt>" --provider P -m M --usage-file PATH
"""
import json
import os
import sys
import time

MODE = os.environ.get("FAKE_HERMES", "ok")
args = sys.argv[1:]


def opt(name, default=""):
    return args[args.index(name) + 1] if name in args else default


if "--version" in args:
    print("Hermes Agent v0.0.0-FAKE (test stub) - local deadbeef0000")
    sys.exit(0)

model = opt("-m") or opt("--model")
provider = opt("--provider")
report = ("# FAKE REPORT (harness test, no model was called)\n\n"
          "## 1. Executive Summary\nThis is a stub. T1566.001 appears here. "
          "See https://attack.mitre.org/techniques/T1566/ [1].\n")
if MODE == "slow":
    time.sleep(30)

if MODE == "rate_limit":
    sys.stderr.write("Error: HTTP 429 Too Many Requests - free-models-per-day limit reached\n")
    sys.exit(1)
if MODE == "fail":
    sys.stderr.write("Error: provider returned a broken response\n")
    sys.exit(1)

cost = 0.0123 if MODE == "cost" else 0.0

if "chat" in args:
    qf = opt("--query-file")
    if qf == "-":
        sys.stdin.read()
    else:
        open(qf, encoding="utf-8").read()  # fail loudly if the prompt file is missing
    ev = [
        {"type": "system", "subtype": "init", "model": model, "session_id": "fake-session"},
        {"type": "tool_use", "name": "web_search", "input": {"q": "x"}},
        {"type": "tool_result", "name": "web_search", "output": "ok", "is_error": False},
        {"type": "tool_use", "name": "web_extract", "input": {}},
        {"type": "text", "text": report},
        {"type": "result", "session_id": "fake-session", "exit_code": 0, "text": report,
         "tokens": {"input": 1000, "output": 500, "total": 1500, "cache_read": 0, "cache_write": 0},
         "duration_ms": 1234},
    ]
    for e in ev:
        print(json.dumps(e))
    sys.exit(0)

if "-z" in args:
    path = opt("--usage-file")
    if path:
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"estimated_cost_usd": cost, "input_tokens": 1000, "output_tokens": 500,
                       "reasoning_tokens": 0, "cache_read_tokens": 0, "cache_write_tokens": 0,
                       "total_tokens": 1500, "api_calls": 7, "model": model, "provider": provider,
                       "session_id": "fake-session", "completed": True, "failed": False,
                       "partial": False, "interrupted": False,
                       "total_including_auxiliary": {"estimated_cost_usd": cost,
                                                     "total_tokens": 1600, "api_calls": 8}}, f)
    print(report)
    sys.exit(0)

sys.stderr.write("fake_hermes: unsupported invocation\n")
sys.exit(2)
