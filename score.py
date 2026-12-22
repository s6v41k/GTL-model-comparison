#!/usr/bin/env python3
"""Scoring pipeline: blind copies -> claim sampling -> automatic metrics -> merged tables and charts.

Workflow (see README):
  python score.py blind        # anonymous copies in blind/<id>.md; the id->model map stays in results/
  python score.py sample       # picks the claims to fact-check -> accuracy_claims.csv (you fill 'verdict')
  python score.py auto         # automatic metrics + auto scores -> results/auto_metrics.csv
  (you) fill scores.csv and accuracy_claims.csv, WITHOUT opening results/blind_map.csv
  python score.py report       # merge everything -> results/*.csv, summary.md, charts   (de-blinds)
  python score.py consistency  # your own agreement between round 1 and round 2 of scoring

Only completed runs of phase 'main' (experiment 1) and 'team' (experiment 2) are scored (latest completed attempt per model and repetition).
All thresholds and weights come from rubric.yaml.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import math
import random
import re
import secrets
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import attack_data  # noqa: E402
import report_parse as rp  # noqa: E402

RESULTS = ROOT / "results"
RUNS = ROOT / "runs"
BLIND = ROOT / "blind"
MAP_CSV = RESULTS / "blind_map.csv"
SEED_FILE = RESULTS / ".blind_seed"
CLAIM_FIELDS = ["blind_id", "claim_no", "stratum", "claim_text", "ref_numbers", "reference_url",
                "url_status", "page_title", "verdict", "note", "checked_at"]
SCORE_FIELDS = ["blind_id", "criterion", "score", "override", "note", "scorer", "scored_at", "round"]
SCORED_PHASES = ("main", "team")  # experiment 1 and experiment 2 (model_key "team-<model>")
VERDICT_VALUE = {"supported": 1.0, "partially_supported": 0.5, "unsupported": 0.0, "contradicted": 0.0}


# ----------------------------------------------------------------------------- io helpers
def read_csv(path: Path) -> list[dict]:
    if not path.exists() or path.stat().st_size == 0:
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def load_rubric() -> dict:
    return yaml.safe_load((ROOT / "rubric.yaml").read_text(encoding="utf-8"))


def fnum(x, default=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


# ----------------------------------------------------------------------------- runs
def completed_runs(runs_dir: Path | None = None) -> list[dict]:
    """Latest completed attempt per (model_key, rep) of phase 'main', with the report text attached."""
    runs_dir = runs_dir or RUNS  # looked up at call time so tests can point RUNS elsewhere
    best: dict[tuple, dict] = {}
    for r in read_csv(runs_dir / "results.csv"):
        if r["phase"] not in SCORED_PHASES or r["status"] != "completed":
            continue
        k = (r["model_key"], int(r["rep"]))
        if k not in best or int(r["attempt"]) > int(best[k]["attempt"]):
            best[k] = r
    out = []
    for (model, rep), r in sorted(best.items()):
        p = runs_dir / model / str(rep) / "report.md"
        if p.exists():
            r = dict(r, rep=rep, report_file=p, text=p.read_text(encoding="utf-8", errors="replace"))
            out.append(r)
    return out


def blind_key(seed: str, model: str, rep: int) -> str:
    digest = hashlib.sha256(f"{seed}:{model}:{rep}".encode()).digest()
    return "r" + base64.b32encode(digest)[:5].decode().lower()


def get_seed() -> str:
    if SEED_FILE.exists():
        return SEED_FILE.read_text(encoding="utf-8").strip()
    RESULTS.mkdir(parents=True, exist_ok=True)
    seed = secrets.token_hex(8)
    SEED_FILE.write_text(seed, encoding="utf-8")
    return seed


def blind_map() -> dict[tuple, str]:
    return {(r["model_key"], int(r["rep"])): r["blind_id"] for r in read_csv(MAP_CSV)}


# ----------------------------------------------------------------------------- rule engine
def grade(rows: list[dict], metrics: dict) -> int:
    """First matching row of a rubric mapping wins; `otherwise` always matches."""
    env = {k: (0 if v is None else v) for k, v in metrics.items()}
    for row in rows:
        rule = row["rule"].strip()
        if rule == "otherwise" or eval(rule, {"__builtins__": {}}, env):  # rule text comes from the user's own rubric.yaml
            return int(row["score"])
    return 0


def penalties(rules: list[dict], metrics: dict) -> int:
    env = {k: (0 if v is None else v) for k, v in metrics.items()}
    total = 0
    for p in rules or []:
        if eval(p["rule"], {"__builtins__": {}}, env):
            m = re.search(r"-(\d+)", p["effect"])
            total += int(m.group(1)) if m else 1
    return total


# ----------------------------------------------------------------------------- automatic metrics
def auto_metrics(run: dict, rubric: dict, attack: dict, runs_dir: Path = RUNS) -> dict:
    crit = {c["id"]: c for c in rubric["criteria"]}
    a = rp.analyse(run["text"])
    m: dict = {"model_key": run["model_key"], "rep": run["rep"], "words": a["words"]}

    # structure
    checks = {
        "headings": a["headings_ok"], "attack_table": a["attack"]["found"] and a["attack"]["columns_exact"],
        "id_format": a["id_format_ok"], "references": a["refs_all_have_url"],
        "inline_citations": a["citations_resolve"], "length": a["length_ok"], "clean_output": a["clean_output"],
    }
    m["structure_points"] = sum(checks.values())
    m["structure_failed"] = ";".join(k for k, v in checks.items() if not v)
    m["score_structure"] = round(4 * m["structure_points"] / len(checks))

    # sources
    s = a["sources"]
    m.update(core_types=s["core_types"], extra_types=s["extra_types"],
             source_types=",".join(k for k, v in s["types"].items() if v))
    m["score_source_coverage"] = grade(crit["source_coverage"]["auto"]["mapping"], m)

    # depth
    ids = set(a["technique_ids"])
    T = attack["techniques"]
    valid = {i for i in ids if i in T}
    outdated = {i for i in valid if T[i]["status"] != "active"}
    invalid = ids - valid
    tactics = {t for i in valid for t in T[i]["tactics"]}
    m.update(total_ids=len(a["technique_ids"]), distinct_ids=len(ids), valid_techniques=len(valid),
             outdated_ids=len(outdated), invalid_ids=len(invalid), invalid_list=";".join(sorted(invalid)),
             tactics_covered=len(tactics), tactics_total=len(attack["tactic_order"]),
             invalid_ratio=round(len(invalid) / len(ids), 3) if ids else 0.0,
             tied_ratio=round(a["tied_rows"] / a["total_rows"], 3) if a["total_rows"] else 0.0,
             atlas_ids=len(set(a["attack"]["atlas_ids"])))
    d = crit["depth_attack"]["auto"]
    m["score_depth_attack"] = max(0, grade(d["mapping"], m) - penalties(d.get("penalties"), m))

    # links (from check_links.py)
    lj = runs_dir / run["model_key"] / str(run["rep"]) / "links.json"
    if lj.exists():
        st = json.loads(lj.read_text(encoding="utf-8"))["stats"]
        vr = fnum(st.get("valid_ratio"))
        m.update(unique_urls=st["unique_urls"], urls_ok=st["ok"], urls_dead=st["dead"],
                 urls_suspicious=st["suspicious"], urls_unknown=st["unknown"], urls_skipped=st["skipped"],
                 valid_ratio=vr)
        lc = crit["link_validity"]["auto"]
        sc = grade(lc["mapping"], {"valid_ratio": vr})
        if st["unique_urls"] < lc.get("minimum_links", 0):
            sc = min(sc, 1)
        m["score_link_validity"] = sc
    else:
        m["score_link_validity"] = None

    # efficiency (from results.csv)
    m.update(wall_time_s=fnum(run["wall_time_s"]), total_tokens=fnum(run["total_tokens_incl_aux"]) or fnum(run["total_tokens"]),
             output_tokens=fnum(run["output_tokens"]), tool_calls_web=fnum(run["tool_calls_web"]),
             hermes_version=run["hermes_version"], model_id=run["model_id"], model_reported=run["model_reported"],
             prompt_sha256=run["prompt_sha256"][:12], run_date=run["started_utc"][:10])
    return m


# ----------------------------------------------------------------------------- claim sampling
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\[(\"])")
STAT_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|percent|per cent|million|billion|thousand|k\b)|[€$£]\s?\d|"
                     r"\b\d+\s+(?:of|out of)\s+\d+\b|\b\d{1,3}(?:,\d{3})+\b|\b\d{3,}\b(?<!\b19\d\d)(?<!\b20\d\d)")
STAT_SECTIONS = (3, 4, 5, 6)  # factual sections; recommendations (9) and PIRs (10) are not claims to fact-check


def claim_candidates(text: str, attack: dict) -> dict[str, list[dict]]:
    a = rp.analyse(text)
    T = attack["techniques"]
    secs = a["sections"]
    refs = a["refs"]
    out = {"statistics": [], "incidents": [], "attack_mappings": []}

    def units(body: str):
        for line in body.splitlines():
            line = line.strip()
            if not line or line.startswith("|") or line.startswith("#"):
                continue
            line = re.sub(r"^[-*]\s+|^\d+[.)]\s+", "", line)
            for sent in SENT_SPLIT.split(line):
                sent = sent.strip()
                if len(sent) > 25:
                    yield sent

    for num, sec in sorted(secs.items()):
        if num == 7:
            stratum = "incidents"
        elif num in STAT_SECTIONS:
            stratum = "statistics"
        else:  # summary repeats claims; 8 = table (handled below); 9-12 are not factual claims
            continue
        for sent in units(sec["body"]):
            cites = [int(n) for n in rp.CITE_RE.findall(sent)]
            if not cites:
                continue
            if stratum == "statistics" and not STAT_RE.search(sent):
                continue
            if re.match(r"(?i)^\W*(source|sources|see|note)\b", sent) or len(rp.CITE_RE.sub("", sent).strip()) < 40:
                continue
            out[stratum].append({"text": sent, "refs": cites})
    for r in a["attack"]["rows"]:
        cites = [int(n) for n in rp.CITE_RE.findall(r["reference"])]
        official = "; ".join(f"{i} = '{T[i]['name']}' ({','.join(T[i]['tactics'])})" if i in T else f"{i} = NOT IN ATT&CK v{attack['version']}"
                             for i in r["ids"])
        mitre_urls = [T[i]["url"] for i in r["ids"] if i in T and T[i].get("url")]
        out["attack_mappings"].append({
            "text": f"{r['id_cell']} {r['name']} | tactic: {r['tactic']} | scenario: {r['scenario']}  ||  OFFICIAL: {official}",
            "refs": cites, "urls": mitre_urls + rp.urls_in(r["reference"])})
    for k in out:
        for c in out[k]:
            if not c.get("urls"):
                c["urls"] = [refs[n]["url"] for n in c["refs"] if n in refs and refs[n]["url"]]
            c["urls"] = list(dict.fromkeys(c["urls"]))[:3]
            c["url"] = c["urls"][0] if c["urls"] else None
    return out


def pick_claims(cands: dict[str, list], quotas: dict[str, int], rng_seed: str) -> list[tuple[str, dict]]:
    chosen: list[tuple[str, dict]] = []
    leftovers: list[tuple[str, dict]] = []
    for stratum, quota in quotas.items():
        pool = list(cands.get(stratum, []))
        rng = random.Random(f"{rng_seed}:{stratum}")
        rng.shuffle(pool)
        picked = pool[:quota]
        chosen += [(stratum, c) for c in sorted(picked, key=lambda c: c["text"])]
        leftovers += [(stratum, c) for c in pool[quota:]]
    need = sum(quotas.values()) - len(chosen)
    if need > 0:
        random.Random(f"{rng_seed}:fill").shuffle(leftovers)
        chosen += leftovers[:need]
    return chosen


def cmd_sample(a) -> int:
    rubric = load_rubric()
    attack = attack_data.load()
    spec = next(c for c in rubric["criteria"] if c["id"] == "accuracy")["sampling"]
    quotas = spec["strata"]
    bmap = blind_map()
    if not bmap:
        sys.exit("Run `python score.py blind` first.")
    seed = get_seed()
    existing = read_csv(ROOT / "accuracy_claims.csv")
    done_ids = {r["blind_id"] for r in existing}
    rows = list(existing)
    for run in completed_runs():
        bid = bmap.get((run["model_key"], run["rep"]))
        if not bid or bid in done_ids:
            continue
        links = {}
        lj = RUNS / run["model_key"] / str(run["rep"]) / "links.json"
        if lj.exists():
            links = {u["url"]: u for u in json.loads(lj.read_text(encoding="utf-8"))["urls"]}
        picks = pick_claims(claim_candidates(run["text"], attack), quotas, f"{seed}:{bid}")
        for n, (stratum, c) in enumerate(picks, start=1):
            lk = links.get(c["url"] or "", {})
            rows.append({"blind_id": bid, "claim_no": n, "stratum": stratum, "claim_text": c["text"][:600],
                         "ref_numbers": ",".join(map(str, c["refs"])), "reference_url": " ; ".join(c["urls"]),
                         "url_status": lk.get("cls", ""), "page_title": lk.get("title", ""),
                         "verdict": "", "note": "", "checked_at": ""})
        print(f"{bid}: {len(picks)} claims ({Counter(s for s, _ in picks)})")
    write_csv(ROOT / "accuracy_claims.csv", CLAIM_FIELDS, rows)
    print(f"wrote accuracy_claims.csv ({len(rows)} rows). Fill 'verdict' with: {', '.join(VERDICT_VALUE)}")
    return 0


# ----------------------------------------------------------------------------- blind
def cmd_blind(a) -> int:
    seed = get_seed()
    runs = completed_runs()
    if not runs:
        sys.exit("No completed main runs found in runs/results.csv")
    old = read_csv(MAP_CSV)
    have = {(r["model_key"], int(r["rep"])) for r in old}
    rows = list(old)
    for r in runs:
        k = (r["model_key"], r["rep"])
        if k not in have:
            rows.append({"model_key": r["model_key"], "rep": r["rep"], "blind_id": blind_key(seed, *k)})
    write_csv(MAP_CSV, ["model_key", "rep", "blind_id"], rows)
    BLIND.mkdir(exist_ok=True)
    cfg = yaml.safe_load((ROOT / "models.yaml").read_text(encoding="utf-8"))
    names = sorted({w for m in cfg["models"] for w in re.split(r"[\s/:_-]+", f"{m['key']} {m['vendor']} {m['model_id']}")
                    if len(w) >= 3 and not w.replace(".", "").isdigit()
                    and w.lower() not in ("free", "open", "weights", "model", "prime", "4", "ultra", "31b", "550b", "a55b")},
                   key=str.lower)
    bm = blind_map()
    for r in runs:
        bid = bm[(r["model_key"], r["rep"])]
        text = r["text"]
        hits = {n: len(re.findall(rf"\b{re.escape(n)}\b", text, flags=re.I)) for n in names}
        hits = {n: c for n, c in hits.items() if c}
        if a.redact:
            for n in hits:
                text = re.sub(rf"\b{re.escape(n)}\b", "[MODEL]", text, flags=re.I)
        (BLIND / f"{bid}.md").write_text(text, encoding="utf-8", newline="\n")
        if hits:
            print(f"  note {bid}: mentions model/vendor words {hits} (use --redact to mask, or ignore)")
    print(f"wrote {len(runs)} blind copies to blind/. Do NOT open {MAP_CSV.relative_to(ROOT)} until scoring is finished.")
    return 0


# ----------------------------------------------------------------------------- auto
def cmd_auto(a) -> int:
    rubric = load_rubric()
    attack = attack_data.load()
    runs = completed_runs()
    bm = blind_map()
    rows = []
    for run in runs:
        m = auto_metrics(run, rubric, attack)
        m["blind_id"] = bm.get((run["model_key"], run["rep"]), "")
        rows.append(m)
    if not rows:
        sys.exit("No completed main runs.")
    fields = ["blind_id"] + [k for k in rows[0] if k != "blind_id"]
    write_csv(RESULTS / "auto_metrics.csv", fields, rows)
    print(f"wrote results/auto_metrics.csv ({len(rows)} runs, ATT&CK v{attack['version']})")
    for m in rows:
        print(f"  {m['model_key']:<14} rep {m['rep']}  structure={m['score_structure']} sources={m['score_source_coverage']} "
              f"depth={m['score_depth_attack']} links={m['score_link_validity']}  (fails: {m['structure_failed'] or '-'})")
    return 0


# ----------------------------------------------------------------------------- merge
def accuracy_for(blind_id: str, claims: list[dict], crit: dict):
    mine = [c for c in claims if c["blind_id"] == blind_id]
    if not mine or any(c["verdict"].strip() not in VERDICT_VALUE for c in mine):
        return None, {}
    n = len(mine)
    ratio = sum(VERDICT_VALUE[c["verdict"].strip()] for c in mine) / n
    fab = sum(c["verdict"].strip() == "contradicted" for c in mine) / n
    met = {"accuracy_ratio": round(ratio, 3), "fabrication_rate": round(fab, 3), "claims_checked": n}
    return grade(crit["mapping"], met), met


def merge(rubric: dict, runs: list[dict], attack: dict) -> tuple[list[dict], list[dict]]:
    """Return (long rows per run x criterion, per-run auto rows)."""
    crit = {c["id"]: c for c in rubric["criteria"]}
    bm = blind_map()
    scores = [r for r in read_csv(ROOT / "scores.csv") if (r.get("round") or "1") == "1"]
    by = {(r["blind_id"], r["criterion"]): r for r in scores}
    claims = read_csv(ROOT / "accuracy_claims.csv")
    long, autos = [], []
    for run in runs:
        bid = bm.get((run["model_key"], run["rep"]), "")
        am = auto_metrics(run, rubric, attack)
        am["blind_id"] = bid
        autos.append(am)
        for cid, c in crit.items():
            val, src = None, "missing"
            man = by.get((bid, cid))
            if c["mode"] == "auto":
                val, src = am.get(f"score_{cid}"), "auto"
            elif c["mode"] == "hybrid":
                if man and (man.get("override") or "").strip():
                    val, src = int(float(man["override"])), "override"
                else:
                    val, src = am.get(f"score_{cid}"), "auto"
            else:  # manual
                if cid == "accuracy":
                    val, met = accuracy_for(bid, claims, c)
                    src = "claims" if val is not None else "missing"
                    am.update({f"acc_{k}": v for k, v in met.items()})
                if val is None and man and (man.get("score") or "").strip():
                    val, src = int(float(man["score"])), "manual"
            long.append({"blind_id": bid, "model_key": run["model_key"], "rep": run["rep"], "criterion": cid,
                         "weight": c["weight"], "score": val, "source": src})
    return long, autos


def quality(scores: dict[str, int | None], weights: dict[str, float], equal: bool = False):
    items = [(c, s) for c, s in scores.items() if s is not None and (weights[c] > 0 or equal)]
    if not items:
        return None, 0
    w = {c: (1.0 if equal else weights[c]) for c, _ in items}
    return sum(w[c] * s / 4 for c, s in items) / sum(w.values()), len(items)


def stats(vals: list[float]) -> dict:
    v = [x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))]
    if not v:
        return {"n": 0, "mean": None, "min": None, "max": None}
    return {"n": len(v), "mean": round(statistics.fmean(v), 3), "min": round(min(v), 3), "max": round(max(v), 3)}


def cmd_report(a) -> int:
    rubric = load_rubric()
    attack = attack_data.load()
    runs = completed_runs()
    if not runs:
        sys.exit("No completed main runs.")
    if not blind_map():
        sys.exit("Run `python score.py blind` first (scores are keyed by blind id).")
    weights = {c["id"]: c["weight"] for c in rubric["criteria"]}
    long, autos = merge(rubric, runs, attack)
    write_csv(RESULTS / "scores_merged.csv", ["blind_id", "model_key", "rep", "criterion", "weight", "score", "source"], long)

    per_run = defaultdict(dict)
    for r in long:
        per_run[(r["model_key"], r["rep"])][r["criterion"]] = r["score"]
    am = {(x["model_key"], x["rep"]): x for x in autos}
    all_rows = read_csv(RUNS / "results.csv")
    models = sorted({k[0] for k in per_run})
    summary = []
    for model in models:
        keys = sorted(k for k in per_run if k[0] == model)
        row = {"model_key": model, "n_runs": len(keys)}
        qs, qe = [], []
        for k in keys:
            q, n_av = quality(per_run[k], weights)
            qe_, _ = quality(per_run[k], weights, equal=True)
            qs.append(q); qe.append(qe_)
        for cid in weights:
            st = stats([per_run[k][cid] for k in keys])
            row.update({f"{cid}_mean": st["mean"], f"{cid}_min": st["min"], f"{cid}_max": st["max"], f"{cid}_n": st["n"]})
        sq, se = stats(qs), stats(qe)
        row.update(quality_mean=sq["mean"], quality_min=sq["min"], quality_max=sq["max"], quality_n=sq["n"],
                   quality_equal_weights_mean=se["mean"])
        mine = [r for r in all_rows if r["phase"] in SCORED_PHASES and r["model_key"] == model]
        done = [r for r in mine if r["status"] == "completed"]
        row.update(attempts=len(mine), completed=len(done),
                   completion_rate=round(len(done) / len(mine), 3) if mine else None,
                   rate_limited=sum(r["status"] == "rate_limited" for r in mine),
                   failed=sum(r["status"] in ("failed", "partial", "timeout") for r in mine),
                   manual_interventions=sum(int(fnum(r.get("manual_interventions"), 0)) for r in mine))
        for key in ("wall_time_s", "total_tokens", "output_tokens", "tool_calls_web", "words"):
            st = stats([am[k][key] for k in keys])
            row.update({f"{key}_mean": st["mean"], f"{key}_min": st["min"], f"{key}_max": st["max"]})
        if sq["mean"]:
            row["minutes_per_quality_point"] = round(row["wall_time_s_mean"] / 60 / (sq["mean"] * 4), 2)
            row["ktokens_per_quality_point"] = round((row["total_tokens_mean"] or 0) / 1000 / (sq["mean"] * 4), 1)
        summary.append(row)
    fields = list(dict.fromkeys(k for r in summary for k in r))
    write_csv(RESULTS / "summary_by_model.csv", fields, summary)
    write_auto = list(autos)
    af = ["blind_id"] + [k for k in write_auto[0] if k != "blind_id"]
    for x in write_auto:
        for k in x:
            if k not in af:
                af.append(k)
    write_csv(RESULTS / "auto_metrics.csv", af, write_auto)

    write_markdown(rubric, summary, long, per_run, weights)
    try:
        import charts
        charts.make_all(summary, long, autos, rubric, RESULTS)
        print("charts written to results/")
    except ImportError:
        print("charts.py not found: skipping charts")
    miss = Counter(r["criterion"] for r in long if r["score"] is None)
    if miss:
        print("MISSING scores (quality is computed on available criteria only):",
              ", ".join(f"{c} x{n}" for c, n in miss.items()))
    print("wrote results/summary_by_model.csv, scores_merged.csv, auto_metrics.csv, summary.md")
    return 0


def fmt(x, d=2):
    return "-" if x is None or x == "" else (f"{x:.{d}f}" if isinstance(x, float) else str(x))


def write_markdown(rubric, summary, long, per_run, weights) -> None:
    lines = ["# Results summary", "", "Generated by `score.py report`. Scores 0-4; quality is the weighted mean on 0..1.",
             "With N=3 per model treat differences smaller than the min-max range as noise.", ""]
    lines += ["## Quality by model", "", "| model | runs | quality mean | min | max | equal-weights mean | criteria scored |", "|---|---|---|---|---|---|---|"]
    for r in sorted(summary, key=lambda r: -(r["quality_mean"] or 0)):
        lines.append(f"| {r['model_key']} | {r['n_runs']} | {fmt(r['quality_mean'])} | {fmt(r['quality_min'])} | "
                     f"{fmt(r['quality_max'])} | {fmt(r['quality_equal_weights_mean'])} | {r['quality_n']}/{r['n_runs']} |")
    cids = [c["id"] for c in rubric["criteria"]]
    lines += ["", "## Criteria (mean score 0-4, [min-max])", "", "| model | " + " | ".join(cids) + " |", "|---|" + "---|" * len(cids)]
    for r in summary:
        cells = [f"{fmt(r[f'{c}_mean'])} [{fmt(r[f'{c}_min'],0)}-{fmt(r[f'{c}_max'],0)}]" if r[f"{c}_n"] else "-" for c in cids]
        lines.append(f"| {r['model_key']} | " + " | ".join(cells) + " |")
    lines += ["", "## Speed, tokens, reliability", "",
              "| model | attempts | completed | rate_limited | failed | time mean s [min-max] | tokens mean | web calls mean | words mean | interventions |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in summary:
        lines.append(f"| {r['model_key']} | {r['attempts']} | {r['completed']} | {r['rate_limited']} | {r['failed']} | "
                     f"{fmt(r['wall_time_s_mean'],0)} [{fmt(r['wall_time_s_min'],0)}-{fmt(r['wall_time_s_max'],0)}] | "
                     f"{fmt(r['total_tokens_mean'],0)} | {fmt(r['tool_calls_web_mean'],1)} | {fmt(r['words_mean'],0)} | {r['manual_interventions']} |")
    lines += ["", "## Where each score came from", ""]
    src = Counter((r["criterion"], r["source"]) for r in long)
    for (c, s), n in sorted(src.items()):
        lines.append(f"- {c}: {s} x{n}")
    (RESULTS / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


# ----------------------------------------------------------------------------- consistency
def cmd_consistency(a) -> int:
    rows = read_csv(ROOT / "scores.csv")
    r1 = {(r["blind_id"], r["criterion"]): int(float(r["score"])) for r in rows if (r.get("round") or "1") == "1" and (r.get("score") or "").strip()}
    r2 = {(r["blind_id"], r["criterion"]): int(float(r["score"])) for r in rows if r.get("round") == "2" and (r.get("score") or "").strip()}
    common = sorted(set(r1) & set(r2))
    if not common:
        print("No round-2 scores found in scores.csv (round column = 2).")
        return 1
    by = defaultdict(list)
    for k in common:
        by[k[1]].append(abs(r1[k] - r2[k]))
    print(f"{'criterion':<20}{'n':>3}{'exact':>8}{'MAD':>7}  verdict")
    for c, d in sorted(by.items()):
        mad = sum(d) / len(d)
        print(f"{c:<20}{len(d):>3}{sum(x == 0 for x in d) / len(d):>8.0%}{mad:>7.2f}  {'UNSTABLE (MAD > 0.5)' if mad > 0.5 else 'ok'}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("blind"); b.add_argument("--redact", action="store_true", help="mask model/vendor words in the blind copies")
    sub.add_parser("sample"); sub.add_parser("auto"); sub.add_parser("report"); sub.add_parser("consistency")
    a = ap.parse_args()
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    return {"blind": cmd_blind, "sample": cmd_sample, "auto": cmd_auto, "report": cmd_report,
            "consistency": cmd_consistency}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
