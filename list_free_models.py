#!/usr/bin/env python3
"""List OpenRouter models that are free AND support tool calling.

Uses the public model catalogue (no API key needed, nothing private is sent).
Use it to (re)validate the IDs in models.yaml right before a run: free
variants appear and disappear.

Usage:
    python list_free_models.py
    python list_free_models.py --min-context 200000
    python list_free_models.py --check models.yaml   # verify the IDs you chose
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request

URL = "https://openrouter.ai/api/v1/models"


def fetch() -> list[dict]:
    req = urllib.request.Request(URL, headers={"User-Agent": "gtl-model-comparison/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)["data"]


def is_free(m: dict) -> bool:
    p = m.get("pricing") or {}
    return str(p.get("prompt")) == "0" and str(p.get("completion")) == "0"


def has_tools(m: dict) -> bool:
    return "tools" in (m.get("supported_parameters") or [])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--min-context", type=int, default=0)
    ap.add_argument("--check", metavar="MODELS_YAML",
                    help="verify that every openrouter model_id in this file is free + tool-capable")
    args = ap.parse_args()

    models = fetch()
    by_id = {m["id"]: m for m in models}

    if args.check:
        import yaml  # PyYAML, only needed for --check
        cfg = yaml.safe_load(open(args.check, encoding="utf-8"))
        bad = 0
        for entry in cfg["models"]:
            if entry.get("provider") != "openrouter":
                continue
            m = by_id.get(entry["model_id"])
            if m is None:
                print(f"MISSING  {entry['model_id']}")
                bad += 1
            else:
                flags = ("free" if is_free(m) else "PAID", "tools" if has_tools(m) else "NO-TOOLS",
                         f"ctx={m.get('context_length')}")
                ok = is_free(m) and has_tools(m)
                bad += not ok
                print(f"{'ok      ' if ok else 'PROBLEM '}{entry['model_id']}  {' '.join(flags)}")
        return 1 if bad else 0

    rows = [m for m in models if is_free(m) and has_tools(m)
            and (m.get("context_length") or 0) >= args.min_context]
    rows.sort(key=lambda m: m["id"])
    print(f"{len(rows)} free tool-capable models (of {len(models)} total)\n")
    for m in rows:
        print(f"{m['id']:<55} ctx={m.get('context_length')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
