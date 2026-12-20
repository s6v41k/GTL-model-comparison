#!/usr/bin/env python3
"""ATT&CK Navigator layers from the generated GTL reports.

Three layers (Navigator layer format 4.5, ATT&CK Enterprise v20, see attack_data.py):

  attack   which techniques the report(s) name, scored by how many of the reports name them
  defense  how well the organisation is believed to defend each technique (from a file YOU provide)
  risk     attack x (1 - defense), see "Risk logic" below

Usage:
  python attack_layer.py attack  --model glm-5.3                   # all completed runs of one model
  python attack_layer.py attack  --model all                       # every model together
  python attack_layer.py attack  --report path/to/report.md        # any report(s); repeatable
  python attack_layer.py template --model glm-5.3                  # CSV to fill in -> layers/defense_template.csv
  python attack_layer.py defense --defense defense.csv
  python attack_layer.py risk    --model glm-5.3 --defense defense.csv
  python attack_layer.py all     --model glm-5.3 --defense defense.csv

Output goes to layers/ (use --out to change). Load a file in the ATT&CK Navigator
(https://mitre-attack.github.io/attack-navigator/ -> Open Existing Layer -> Upload from local).

Attack score
  For a set of N reports, score(t) = number of reports whose ATT&CK table names technique t (0..N).
  Only techniques that exist in the pinned ATT&CK version are written; IDs that do not exist are
  listed in the console and in layers/<name>_attack.skipped.txt. Revoked/deprecated techniques are
  kept but flagged in the comment. No tactic is set on a technique, so Navigator shows it under every
  tactic it belongs to (ATT&CK v20 split Defense Evasion, so tactic names written by a model may be stale).

Defense file (CSV, columns: technique_id, strength, evidence, note)
  strength is an integer 0..4 on an anchored scale:
    0 no control known           1 ad hoc / partial, not verified   2 control exists, coverage unclear
    3 control exists, broad coverage, some evidence   4 strong, layered, evidence it works
  Leave strength empty when you do not know: that is NOT the same as 0.
  Only public information may be used as evidence (project rule); put the source in `evidence`.

Risk logic (a prioritisation index, not a measured probability)
  a(t) = score(t) / N                    how consistently the reports name t (0..1)
  d(t) = strength / 4                    believed defence strength (0..1)
  risk(t) = round(100 * a(t) * (1 - d(t)))
  Defence lookup order for technique t:
     1. a row for t itself
     2. a row for its parent technique (T1566 covers T1566.001 ...), flagged "inherited"
     3. nothing: d = --missing-defense (default 0 = assume no control) and the comment says "no defense data"
  Why this form: a technique that nobody names has no risk however weak the defence, and a technique
  that is perfectly defended (d = 1) has none either; in between, risk falls linearly with defence.
  Caveats that belong in the paper: how often LLMs name a technique is a proxy for plausibility, not for
  attacker behaviour, and the defence scale is the author's own judgement. Techniques with unknown
  defence are the real finding: collect evidence for them first.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import attack_data  # noqa: E402
import report_parse as rp  # noqa: E402

NAVIGATOR = "5.2.0"
LAYER_FORMAT = "4.5"
DEFENSE_FIELDS = ["technique_id", "strength", "evidence", "note"]
TEMPLATE_FIELDS = ["technique_id", "technique_name", "named_in_reports", "strength", "evidence", "note"]


# ----------------------------------------------------------------------------- inputs
def read_reports(models: str | None, files: list[str], runs_dir: Path) -> list[tuple[str, str]]:
    """Return [(label, report text)]. Only completed main runs are used for --model."""
    out: list[tuple[str, str]] = []
    if models:
        import score  # reuse the single definition of "a completed main run"
        wanted = None if models == "all" else {m.strip() for m in models.split(",")}
        for run in score.completed_runs(runs_dir):
            if wanted is None or run["model_key"] in wanted:
                out.append((f"{run['model_key']}/rep{run['rep']}", run["text"]))
        if wanted is not None:
            found = {label.split("/")[0] for label, _ in out}
            for m in sorted(wanted - found):
                print(f"warning: no completed runs for model '{m}'", file=sys.stderr)
    for f in files:
        out.append((Path(f).name, Path(f).read_text(encoding="utf-8", errors="replace")))
    if not out:
        sys.exit("No reports found: give --model (needs completed runs under runs/) or --report FILE.")
    return out


def technique_counts(reports: list[tuple[str, str]], attack: dict) -> tuple[dict, list[str]]:
    """{technique_id: {"count": n, "labels": [...]}} and the list of IDs that are not in ATT&CK."""
    known = attack["techniques"]
    counts: dict[str, dict] = {}
    invalid: set[str] = set()
    for label, text in reports:
        ids = set()
        for row in rp.analyse(text)["attack"]["rows"]:
            ids.update(row["ids"])
        for tid in ids:
            if tid in known:
                counts.setdefault(tid, {"count": 0, "labels": []})
                counts[tid]["count"] += 1
                counts[tid]["labels"].append(label)
            else:
                invalid.add(tid)
    return counts, sorted(invalid)


def read_defense(path: Path, attack: dict) -> tuple[dict[str, dict], list[str]]:
    """{technique_id: {"strength": int|None, "evidence": str, "note": str}} and problems found."""
    known = attack["techniques"]
    out, problems = {}, []
    with path.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        miss = [c for c in ("technique_id", "strength") if c not in (rd.fieldnames or [])]
        if miss:
            sys.exit(f"{path}: missing column(s) {', '.join(miss)} (expected {', '.join(DEFENSE_FIELDS)})")
        for n, row in enumerate(rd, start=2):
            tid = (row.get("technique_id") or "").strip().upper()
            if not tid:
                continue
            if tid not in known:
                problems.append(f"line {n}: {tid} is not an ATT&CK v{attack['version']} technique")
                continue
            raw = (row.get("strength") or "").strip()
            strength = None
            if raw:
                try:
                    strength = int(float(raw))
                    if not 0 <= strength <= 4 or float(raw) != strength:
                        raise ValueError
                except ValueError:
                    problems.append(f"line {n}: strength '{raw}' for {tid} must be an integer 0..4 or empty")
                    continue
            if tid in out:
                problems.append(f"line {n}: {tid} appears twice, the later row wins")
            out[tid] = {"strength": strength, "evidence": (row.get("evidence") or "").strip(),
                        "note": (row.get("note") or "").strip()}
    return out, problems


# ----------------------------------------------------------------------------- scoring
def lookup_defense(tid: str, defense: dict[str, dict]) -> tuple[int | None, str]:
    """Return (strength or None, how it was found: 'direct' | 'inherited' | 'none')."""
    row = defense.get(tid)
    if row and row["strength"] is not None:
        return row["strength"], "direct"
    parent = tid.split(".")[0]
    if parent != tid:
        prow = defense.get(parent)
        if prow and prow["strength"] is not None:
            return prow["strength"], "inherited"
    return None, "none"


def risk_value(count: int, n_reports: int, strength: int | None, missing_defense: float = 0.0) -> int:
    """risk = round(100 * a * (1 - d)); see the module docstring."""
    a = count / n_reports
    d = missing_defense if strength is None else strength / 4
    return round(100 * a * (1 - d))


def risk_rows(counts: dict, n_reports: int, defense: dict, attack: dict, missing_defense: float) -> list[dict]:
    rows = []
    for tid, c in counts.items():
        strength, how = lookup_defense(tid, defense)
        rows.append({
            "technique_id": tid, "technique_name": attack["techniques"][tid]["name"],
            "named_in_reports": c["count"], "n_reports": n_reports,
            "attack_a": round(c["count"] / n_reports, 3),
            "defense_strength": "" if strength is None else strength,
            "defense_source": how,
            "defense_d": round(missing_defense if strength is None else strength / 4, 3),
            "risk": risk_value(c["count"], n_reports, strength, missing_defense),
        })
    rows.sort(key=lambda r: (-r["risk"], -r["named_in_reports"], r["technique_id"]))
    return rows


# ----------------------------------------------------------------------------- layer building
def base_layer(name: str, description: str, attack: dict, colors: list[str], max_value: float, techniques: list[dict],
               legend: list[tuple[str, str]], meta: dict[str, str]) -> dict:
    return {
        "name": name,
        "versions": {"attack": attack["version"].split(".")[0], "navigator": NAVIGATOR, "layer": LAYER_FORMAT},
        "domain": "enterprise-attack",
        "description": description,
        "sorting": 3,
        "layout": {"layout": "side", "showName": True, "showID": True, "showAggregateScores": False,
                   "expandedSubtechniques": "annotated"},
        "hideDisabled": False,
        "techniques": techniques,
        "gradient": {"colors": colors, "minValue": 0, "maxValue": max_value},
        "legendItems": [{"label": l, "color": c} for l, c in legend],
        "showTacticRowBackground": False,
        "selectTechniquesAcrossTactics": True,
        "selectSubtechniquesWithParent": False,
        "selectVisibleTechniques": False,
        "metadata": [{"name": k, "value": v} for k, v in meta.items()],
    }


def tech_entry(tid: str, score: float, comment: str) -> dict:
    # showSubtechniques is left out on purpose: layout.expandedSubtechniques="annotated" opens annotated parents
    return {"techniqueID": tid, "score": score, "comment": comment, "enabled": True}


def status_note(tid: str, attack: dict) -> str:
    st = attack["techniques"][tid].get("status", "active")
    return "" if st == "active" else f" [ATT&CK status: {st}]"


def build_attack(reports, counts, attack, name):
    n = len(reports)
    techs = [tech_entry(tid, c["count"],
                        f"Named in {c['count']} of {n} report(s): {', '.join(c['labels'])}.{status_note(tid, attack)}")
             for tid, c in sorted(counts.items())]
    meta = {"layer": "attack (from generated GTL reports)", "reports": ", ".join(l for l, _ in reports),
            "score meaning": f"number of reports (0..{n}) whose ATT&CK table names the technique",
            "ATT&CK": f"Enterprise v{attack['version']}"}
    return base_layer(name, f"Techniques named by {n} GTL report(s). Score = number of reports naming the technique.",
                      attack, ["#cce3fd", "#0e3d7e"], max(n, 1), techs,
                      [("named by few reports", "#cce3fd"), ("named by most reports", "#0e3d7e")], meta)


def build_defense(defense, attack, name):
    techs = []
    for tid, row in sorted(defense.items()):
        if row["strength"] is None:
            continue
        ev = f" Evidence: {row['evidence']}." if row["evidence"] else ""
        nt = f" {row['note']}" if row["note"] else ""
        techs.append(tech_entry(tid, row["strength"], f"Defense strength {row['strength']}/4.{ev}{nt}"))
    meta = {"layer": "defense strength (user-provided file)",
            "score meaning": "0 no control known ... 4 strong, layered, evidence it works; techniques with unknown strength are left out",
            "ATT&CK": f"Enterprise v{attack['version']}"}
    return base_layer(name, "Believed defense strength per technique, from a user-provided file (0..4).", attack,
                      ["#ec4647", "#f2a600", "#00b894"], 4, techs,
                      [("0 no control known", "#ec4647"), ("2 partial", "#f2a600"), ("4 strong", "#00b894")], meta)


def build_risk(rows, n_reports, missing_defense, attack, name):
    techs = []
    for r in rows:
        how = {"direct": "defense strength from file", "inherited": "defense inherited from the parent technique",
               "none": f"no defense data, assumed d={missing_defense:g}"}[r["defense_source"]]
        techs.append(tech_entry(
            r["technique_id"], r["risk"],
            f"risk {r['risk']} = 100 x a({r['attack_a']}) x (1 - d({r['defense_d']})); named in {r['named_in_reports']}/{n_reports}; {how}."
            f"{status_note(r['technique_id'], attack)}"))
    unknown = sum(r["defense_source"] == "none" for r in rows)
    meta = {"layer": "risk = attack x (1 - defense)",
            "formula": "risk = round(100 * a * (1 - d)); a = reports naming t / N; d = defense strength / 4",
            "missing defense": f"d = {missing_defense:g} for {unknown} of {len(rows)} techniques",
            "caveat": "prioritisation index, not a measured probability",
            "ATT&CK": f"Enterprise v{attack['version']}"}
    return base_layer(name, "Prioritisation index: how consistently reports name a technique x how weak the defense is believed to be.",
                      attack, ["#00b894", "#f2a600", "#ec4647"], 100, techs,
                      [("low", "#00b894"), ("medium", "#f2a600"), ("high", "#ec4647")], meta)


# ----------------------------------------------------------------------------- output
def write_json(path: Path, layer: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(layer, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}  ({len(layer['techniques'])} techniques)")


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}  ({len(rows)} rows)")


def slug(a) -> str:
    if a.name:
        return a.name
    if a.model:
        return a.model.replace(",", "+").replace("/", "-")
    return "reports"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["attack", "template", "defense", "risk", "all"])
    ap.add_argument("--model", help="model key, comma-separated keys, or 'all' (completed main runs)")
    ap.add_argument("--report", action="append", default=[], help="report file (repeatable)")
    ap.add_argument("--defense", help="defense CSV (technique_id,strength,evidence,note)")
    ap.add_argument("--missing-defense", type=float, default=0.0,
                    help="d used for techniques with no defense data, 0..1 (default 0 = assume no control)")
    ap.add_argument("--runs", default=str(ROOT / "runs"), help="runs directory")
    ap.add_argument("--out", default=str(ROOT / "layers"), help="output directory")
    ap.add_argument("--name", help="base name of the output files (default: model key)")
    a = ap.parse_args()
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    if not 0 <= a.missing_defense <= 1:
        sys.exit("--missing-defense must be between 0 and 1")
    attack = attack_data.load()
    out = Path(a.out)
    base = slug(a)
    need_reports = a.cmd in ("attack", "template", "risk", "all")
    need_defense = a.cmd in ("defense", "risk", "all")
    if need_defense and not a.defense:
        sys.exit(f"'{a.cmd}' needs --defense FILE (create a template with: python attack_layer.py template --model ...)")

    reports = counts = None
    if need_reports:
        reports = read_reports(a.model, a.report, Path(a.runs))
        counts, invalid = technique_counts(reports, attack)
        print(f"{len(reports)} report(s), {len(counts)} distinct valid techniques (ATT&CK v{attack['version']})")
        if invalid:
            print(f"skipped {len(invalid)} ID(s) not in ATT&CK v{attack['version']}: {', '.join(invalid)}")
            (out / f"{base}_attack.skipped.txt").parent.mkdir(parents=True, exist_ok=True)
            (out / f"{base}_attack.skipped.txt").write_text("\n".join(invalid) + "\n", encoding="utf-8", newline="\n")
    defense = None
    if need_defense:
        defense, problems = read_defense(Path(a.defense), attack)
        for p in problems:
            print(f"defense file: {p}")
        if any("must be" in p or "not an ATT&CK" in p for p in problems):
            print("fix the lines above (those rows were ignored)")
        print(f"defense file: {sum(r['strength'] is not None for r in defense.values())} technique(s) with a strength")

    if a.cmd in ("attack", "all"):
        write_json(out / f"{base}_attack.json", build_attack(reports, counts, attack, f"{base}: attack (GTL reports)"))
    if a.cmd == "template":
        rows = [{"technique_id": t, "technique_name": attack["techniques"][t]["name"], "named_in_reports": c["count"]}
                for t, c in sorted(counts.items(), key=lambda kv: (-kv[1]["count"], kv[0]))]
        write_csv(out / f"{base}_defense_template.csv", TEMPLATE_FIELDS, rows)
        print("Fill `strength` (0..4, empty = unknown) and `evidence` (public source), save as e.g. defense.csv.")
    if a.cmd in ("defense", "all"):
        write_json(out / f"{base}_defense.json", build_defense(defense, attack, f"{base}: defense strength"))
    if a.cmd in ("risk", "all"):
        rows = risk_rows(counts, len(reports), defense, attack, a.missing_defense)
        write_json(out / f"{base}_risk.json", build_risk(rows, len(reports), a.missing_defense, attack, f"{base}: risk"))
        write_csv(out / f"{base}_risk_table.csv",
                  ["technique_id", "technique_name", "named_in_reports", "n_reports", "attack_a", "defense_strength",
                   "defense_source", "defense_d", "risk"], rows)
        unknown = [r["technique_id"] for r in rows if r["defense_source"] == "none"]
        if unknown:
            print(f"{len(unknown)} of {len(rows)} named techniques have no defense data (d={a.missing_defense:g} assumed): "
                  f"{', '.join(unknown[:10])}{' ...' if len(unknown) > 10 else ''}")
        print("top risks: " + "; ".join(f"{r['technique_id']} {r['risk']}" for r in rows[:5]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
