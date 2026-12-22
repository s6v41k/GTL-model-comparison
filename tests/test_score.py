#!/usr/bin/env python3
"""Tests for score.py / charts.py on a temporary copy of the repo data (no network).

Uses the three committed glm-5.3 reports as realistic input, with synthetic manual scores.
Run:  python tests/test_score.py
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import io
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import score  # noqa: E402

PASS = FAIL = 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global PASS, FAIL
    PASS += ok
    FAIL += not ok
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f"  -> {detail}" if detail and not ok else ""))


def run(fn, *args) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(*args)
    return rc, buf.getvalue()


def setup(tmp: Path) -> None:
    """Point score.py at a scratch copy so nothing in the real repo is touched."""
    (tmp / "runs").mkdir()
    for name in ("glm-5.3",):
        shutil.copytree(ROOT / "runs" / name, tmp / "runs" / name)
    import csv
    with open(ROOT / "runs" / "results.csv", encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        rows = [r for r in rd if r["model_key"] == "glm-5.3"]
        fields = rd.fieldnames
    with open(tmp / "runs" / "results.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    shutil.copy(ROOT / "rubric.yaml", tmp / "rubric.yaml")
    shutil.copy(ROOT / "models.yaml", tmp / "models.yaml")
    score.ROOT = tmp
    score.RUNS = tmp / "runs"
    score.RESULTS = tmp / "results"
    score.BLIND = tmp / "blind"
    score.MAP_CSV = score.RESULTS / "blind_map.csv"
    score.SEED_FILE = score.RESULTS / ".blind_seed"


def main() -> int:
    print("rule engine")
    rows = [{"rule": "x >= 3", "score": 4}, {"rule": "x >= 1", "score": 2}, {"rule": "otherwise", "score": 0}]
    check("first matching rule wins", score.grade(rows, {"x": 5}) == 4 and score.grade(rows, {"x": 1}) == 2)
    check("otherwise matches", score.grade(rows, {"x": 0}) == 0)
    check("None metric counts as 0", score.grade(rows, {"x": None}) == 0)

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp)

        print("blind")
        rc, out = run(score.cmd_blind, argparse.Namespace(redact=False))
        m1 = score.read_csv(score.MAP_CSV)
        check("blind ran, 3 reports mapped", rc == 0 and len(m1) == 3, out[-200:])
        ids = [r["blind_id"] for r in m1]
        check("blind ids unique", len(set(ids)) == 3)
        check("blind copies exist", all((score.BLIND / f"{i}.md").exists() for i in ids))
        run(score.cmd_blind, argparse.Namespace(redact=False))
        check("blind ids stable on rerun", [r["blind_id"] for r in score.read_csv(score.MAP_CSV)] == ids)

        print("sample")
        rc, out = run(score.cmd_sample, argparse.Namespace())
        claims = score.read_csv(tmp / "accuracy_claims.csv")
        check("10 claims per report", rc == 0 and len(claims) == 30, f"{len(claims)} claims")
        check("claims start without a verdict", all(not c["verdict"] for c in claims))
        check("no model name leaks into claim text", not any("glm" in c["claim_text"].lower() for c in claims))

        print("auto")
        rc, out = run(score.cmd_auto, argparse.Namespace())
        autos = score.read_csv(score.RESULTS / "auto_metrics.csv")
        check("auto metrics for 3 runs", rc == 0 and len(autos) == 3)
        check("auto scores in 0..4", all(0 <= int(a["score_structure"]) <= 4 for a in autos))

        print("report without manual scores")
        rc, out = run(score.cmd_report, argparse.Namespace())
        check("report runs", rc == 0, out[-300:])
        check("missing manual scores are announced", "MISSING" in out and "accuracy" in out)
        for f in ("summary_by_model.csv", "scores_merged.csv", "summary.md", "quality_by_model.png",
                  "criteria_by_model.png", "time_and_tokens.png", "quality_vs_tokens.png"):
            check(f"wrote {f}", (score.RESULTS / f).exists())
        base_q = float(score.read_csv(score.RESULTS / "summary_by_model.csv")[0]["quality_mean"])

        print("report with manual scores")
        for c in claims:
            c["verdict"] = "supported"
        score.write_csv(tmp / "accuracy_claims.csv", score.CLAIM_FIELDS, claims)
        sc = []
        for i in ids:
            for crit in ("actionability", "org_specificity", "epistemic_honesty"):
                sc.append({"blind_id": i, "criterion": crit, "score": 4, "override": "", "note": "", "scorer": "t",
                           "scored_at": "", "round": 1})
        score.write_csv(tmp / "scores.csv", score.SCORE_FIELDS, sc)
        rc, out = run(score.cmd_report, argparse.Namespace())
        merged = score.read_csv(score.RESULTS / "scores_merged.csv")
        acc = [r for r in merged if r["criterion"] == "accuracy"]
        check("accuracy derived from verdicts", all(r["source"] == "claims" and r["score"] == "4" for r in acc),
              str(acc[:1]))
        check("no MISSING left", "MISSING" not in out, out[-300:])
        q = float(score.read_csv(score.RESULTS / "summary_by_model.csv")[0]["quality_mean"])
        check("quality rose with perfect manual scores", q > base_q, f"{base_q} -> {q}")

        print("hybrid override")
        sc.append({"blind_id": ids[0], "criterion": "depth_attack", "score": "", "override": 0, "note": "t",
                   "scorer": "t", "scored_at": "", "round": 1})
        score.write_csv(tmp / "scores.csv", score.SCORE_FIELDS, sc)
        run(score.cmd_report, argparse.Namespace())
        merged = score.read_csv(score.RESULTS / "scores_merged.csv")
        ov = [r for r in merged if r["blind_id"] == ids[0] and r["criterion"] == "depth_attack"][0]
        check("override replaces the auto score", ov["source"] == "override" and ov["score"] == "0", str(ov))

        print("contradicted verdicts lower accuracy")
        for c in claims[:5]:
            c["verdict"] = "contradicted"
        score.write_csv(tmp / "accuracy_claims.csv", score.CLAIM_FIELDS, claims)
        run(score.cmd_report, argparse.Namespace())
        merged = score.read_csv(score.RESULTS / "scores_merged.csv")
        first = [r for r in merged if r["blind_id"] == claims[0]["blind_id"] and r["criterion"] == "accuracy"][0]
        check("accuracy score dropped", int(first["score"]) < 4, str(first))

        print("consistency")
        rc, out = run(score.cmd_consistency, argparse.Namespace())
        check("no round 2 -> exit 1 with a hint", rc == 1 and "round" in out)
        r2 = [dict(r, round=2, score=(3 if r["criterion"] == "actionability" else r["score"])) for r in sc
              if r["criterion"] != "depth_attack"]
        score.write_csv(tmp / "scores.csv", score.SCORE_FIELDS, sc + r2)
        rc, out = run(score.cmd_consistency, argparse.Namespace())
        check("MAD computed per criterion", rc == 0 and "actionability" in out and "1.00" in out, out)
        check("stable criteria are not flagged", "org_specificity" in out and
              [l for l in out.splitlines() if l.startswith("org_specificity")][0].rstrip().endswith("ok"), out)
        check("unstable criterion flagged", "UNSTABLE" in [l for l in out.splitlines() if l.startswith("actionability")][0])

    print(f"\n{PASS} passed, {FAIL} failed")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
