#!/usr/bin/env python3
"""Tests for attack_layer.py (synthetic reports and defense files in a temp dir, no network).

Run:  python tests/test_attack_layer.py
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import attack_data  # noqa: E402
import attack_layer as al  # noqa: E402

PASS = FAIL = 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global PASS, FAIL
    PASS += ok
    FAIL += not ok
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f"  -> {detail}" if detail and not ok else ""))


def report(*ids: str) -> str:
    rows = "\n".join(f"| Initial Access | {i} | X | S1 | [1] |" for i in ids)
    return ("## 8. ATT&CK Mapping\n\n| Tactic | Technique ID | Technique Name | Scenario | Reference |\n"
            f"|---|---|---|---|---|\n{rows}\n\n## 9. Next\n")


def cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(ROOT / "attack_layer.py"), *args], capture_output=True, text=True,
                          encoding="utf-8")


def main() -> int:
    attack = attack_data.load()
    print("risk formula")
    check("no defense: risk = 100 * a", al.risk_value(3, 3, None) == 100 and al.risk_value(1, 4, None) == 25)
    check("perfect defense: risk 0", al.risk_value(3, 3, 4) == 0)
    check("half defended halves risk", al.risk_value(2, 2, 2) == 50)
    check("missing-defense knob", al.risk_value(2, 2, None, 0.5) == 50)
    d = {"T1566": {"strength": 3, "evidence": "", "note": ""}, "T1190": {"strength": None, "evidence": "", "note": ""}}
    check("parent defense is inherited", al.lookup_defense("T1566.002", d) == (3, "inherited"))
    check("direct beats inherited", al.lookup_defense("T1566", d) == (3, "direct"))
    check("empty strength = unknown, not 0", al.lookup_defense("T1190", d) == (None, "none"))

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        r1, r2, r3 = tmp / "a.md", tmp / "b.md", tmp / "c.md"
        r1.write_text(report("T1566.002", "T1190", "T1486", "T9999"), encoding="utf-8")
        r2.write_text(report("T1566.002", "T1190"), encoding="utf-8")
        r3.write_text(report("T1190", "T1190"), encoding="utf-8")  # duplicate row counts once
        out = tmp / "layers"
        files = [x for f in (r1, r2, r3) for x in ("--report", str(f))]

        print("attack layer")
        p = cli("attack", *files, "--name", "t", "--out", str(out))
        check("exit 0", p.returncode == 0, p.stderr + p.stdout)
        L = json.loads((out / "t_attack.json").read_text(encoding="utf-8"))
        sc = {x["techniqueID"]: x["score"] for x in L["techniques"]}
        check("scores = number of reports naming it", sc == {"T1566.002": 2, "T1190": 3, "T1486": 1}, str(sc))
        check("invalid ID skipped and reported", "T9999" in p.stdout and (out / "t_attack.skipped.txt").exists())
        check("layer header per spec 4.5", L["versions"]["layer"] == "4.5" and L["domain"] == "enterprise-attack"
              and L["versions"]["attack"] == "20" and L["gradient"]["maxValue"] == 3)
        check("gradient has >= 2 colors, max > min", len(L["gradient"]["colors"]) >= 2 and L["gradient"]["maxValue"] > L["gradient"]["minValue"])

        print("template")
        p = cli("template", *files, "--name", "t", "--out", str(out))
        rows = list(csv.DictReader((out / "t_defense_template.csv").open(encoding="utf-8")))
        check("template lists techniques, most-named first", p.returncode == 0 and rows[0]["technique_id"] == "T1190", str(rows[:1]))

        print("defense + risk")
        df = tmp / "defense.csv"
        df.write_text("technique_id,strength,evidence,note\nT1566,3,https://example.org/x,mfa\nT1190,0,,\nT1486,,,unknown\n"
                      "T0000,2,,bad id\nT1059,7,,bad strength\n", encoding="utf-8")
        p = cli("all", *files, "--defense", str(df), "--name", "t", "--out", str(out))
        check("bad rows are reported, run continues", p.returncode == 0 and "T0000" in p.stdout and "must be an integer" in p.stdout,
              p.stdout + p.stderr)
        D = json.loads((out / "t_defense.json").read_text(encoding="utf-8"))
        check("defense layer has only known strengths", {x["techniqueID"] for x in D["techniques"]} == {"T1566", "T1190"})
        R = json.loads((out / "t_risk.json").read_text(encoding="utf-8"))
        rk = {x["techniqueID"]: x["score"] for x in R["techniques"]}
        # T1190: a=1.0 d=0 -> 100 ; T1566.002: a=2/3, parent strength 3 -> 100*2/3*0.25 = 17 ; T1486: a=1/3, unknown -> 33
        check("risk values", rk == {"T1190": 100, "T1566.002": 17, "T1486": 33}, str(rk))
        table = list(csv.DictReader((out / "t_risk_table.csv").open(encoding="utf-8")))
        check("risk table sorted high to low", [r["technique_id"] for r in table] == ["T1190", "T1486", "T1566.002"])
        check("unknown defense is flagged", "T1486" in p.stdout and any("no defense data" in x["comment"] for x in R["techniques"]))

        print("errors")
        check("risk without --defense fails clearly", cli("risk", *files, "--out", str(out)).returncode != 0)
        check("no reports fails clearly", cli("attack", "--out", str(out), "--runs", str(tmp / "none")).returncode != 0)
        check("bad --missing-defense rejected", cli("attack", *files, "--missing-defense", "2", "--out", str(out)).returncode != 0)

    print("real reports")
    if (ROOT / "runs" / "glm-5.3" / "1" / "report.md").exists():
        with tempfile.TemporaryDirectory() as t:
            p = cli("attack", "--model", "glm-5.3", "--out", t)
            L = json.loads((Path(t) / "glm-5.3_attack.json").read_text(encoding="utf-8"))
            check("glm-5.3 layer written", p.returncode == 0 and len(L["techniques"]) > 10)
            check("every technique exists in ATT&CK", all(x["techniqueID"] in attack["techniques"] for x in L["techniques"]))
    print(f"\n{PASS} passed, {FAIL} failed")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
