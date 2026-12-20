#!/usr/bin/env python3
"""Validate rubric.yaml after you edit it.

Checks: YAML parses, criterion ids are unique, modes are valid, weights are
non-negative and sum to 100, auto/hybrid criteria carry a mapping or checks,
every mapping score lies on the scale, and no rule row is duplicated.

Usage:  python check_rubric.py [rubric.yaml]
Exit code 0 = OK, 1 = problems found.
"""
from __future__ import annotations

import pathlib
import sys

import yaml

MODES = {"auto", "manual", "hybrid"}


def main() -> int:
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "rubric.yaml")
    try:
        cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - show any parse problem to the user
        print(f"ERROR: cannot parse {path}: {exc}")
        return 1

    problems: list[str] = []
    lo, hi = cfg["scale"]["min"], cfg["scale"]["max"]
    seen: set[str] = set()
    total_weight = 0.0

    for c in cfg["criteria"]:
        cid = c.get("id", "<missing id>")
        if cid in seen:
            problems.append(f"{cid}: duplicate id")
        seen.add(cid)

        if c.get("mode") not in MODES:
            problems.append(f"{cid}: mode must be one of {sorted(MODES)}")

        w = c.get("weight")
        if not isinstance(w, (int, float)) or w < 0:
            problems.append(f"{cid}: weight must be a number >= 0")
        else:
            total_weight += w

        # Collect every {score: N, rule: ...} row under this criterion.
        rows = []
        auto = c.get("auto") or {}
        rows += auto.get("mapping") or []
        rows += c.get("mapping") if isinstance(c.get("mapping"), list) else []
        for r in rows:
            s = r.get("score")
            if not isinstance(s, int) or not lo <= s <= hi:
                problems.append(f"{cid}: mapping score {s!r} is outside {lo}..{hi}")
        rules = [r.get("rule") for r in rows] + [r.get("rule") for r in (auto.get("penalties") or [])]
        for rule in rules:
            if rule and rule.strip() != "otherwise":
                try:
                    compile(rule, "<rule>", "eval")
                except SyntaxError as exc:
                    problems.append(f"{cid}: rule {rule!r} is not a valid expression ({exc.msg})")
        if len([r.get("rule") for r in rows]) != len({r.get("rule") for r in rows}):
            problems.append(f"{cid}: duplicate rule rows in mapping")

        if c.get("mode") in {"auto", "hybrid"} and not (rows or c.get("checks") or c.get("mapping")):
            problems.append(f"{cid}: auto/hybrid criterion needs a mapping or checks")
        if c.get("mode") == "manual" and not (c.get("anchors") or c.get("checklist") or c.get("mapping")):
            problems.append(f"{cid}: manual criterion needs anchors, a checklist or a mapping")

    if abs(total_weight - 100) > 1e-9:
        problems.append(f"weights sum to {total_weight}, expected 100")

    if problems:
        print("Problems found:")
        for p in problems:
            print(f"  - {p}")
        return 1

    print(f"OK: {len(seen)} criteria, weights sum to {total_weight:g}")
    for c in cfg["criteria"]:
        print(f"  {c['id']:<18} {c['mode']:<7} weight={c['weight']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
