#!/usr/bin/env python3
"""Static ATT&CK matrix pictures from the layers made by attack_layer.py (replaces the manual Navigator screenshot).

  python attack_heatmap.py                      # matrix for every model that has layers/<key>_risk_table.csv, plus 'all'
  python attack_heatmap.py --model glm-5.3      # one model

Writes results/attack_matrix_<key>.png (tactic columns, one cell per named technique, fill = risk 0-100, one hue)
and results/techniques_per_tactic.png (how many distinct techniques each model names per tactic).
Cells with a thick outline have a defense strength from defense.csv; all other cells assume "no known defense".
"""
from __future__ import annotations

import argparse
import csv
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402

import attack_data  # noqa: E402
import charts  # noqa: E402

ROOT = Path(__file__).resolve().parent
LAYERS = ROOT / "layers"
OUT = ROOT / "results"
BLUE = (0x25, 0x7D, 0xE0)


def shade(risk: float) -> tuple[str, str]:
    """One-hue ramp white -> blue by risk; returns (fill, text colour)."""
    t = max(0.0, min(1.0, risk / 100.0))
    rgb = [round(255 + (c - 255) * (0.12 + 0.88 * t)) for c in BLUE]
    return "#%02x%02x%02x" % tuple(rgb), ("#ffffff" if t >= 0.55 else charts.INK)


def read_table(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def matrix(key: str, rows: list[dict], attack: dict, out: Path) -> None:
    order = [t for t in attack["tactic_order"] if t in attack["tactics"]]
    cols: dict[str, list[dict]] = {t: [] for t in order}
    for r in rows:
        tech = attack["techniques"].get(r["technique_id"])
        if not tech:
            continue
        for t in tech["tactics"]:
            if t in cols:
                cols[t].append(r)
    for t in cols:
        cols[t].sort(key=lambda r: (-float(r["risk"]), r["technique_id"]))
    depth = max((len(v) for v in cols.values()), default=1)
    cw, ch = 1.0, 0.42
    fig, ax = plt.subplots(figsize=(1.15 * len(order) + 0.6, 0.45 * depth + 2.4))
    for i, t in enumerate(order):
        ax.text(i * cw + cw / 2, -0.5, textwrap.fill(attack["tactics"][t]["name"], 14, break_long_words=False), ha="center", va="bottom",
                fontsize=8.5, color=charts.INK)
        ax.text(i * cw + cw / 2, -0.12, f"{len(cols[t])}", ha="center", va="bottom", fontsize=8, color=charts.INK2)
        for j, r in enumerate(cols[t]):
            fill, ink = shade(float(r["risk"]))
            known = r["defense_strength"] not in ("", None)
            ax.add_patch(plt.Rectangle((i * cw + 0.04, j * ch + 0.04), cw - 0.08, ch - 0.08, facecolor=fill,
                                       edgecolor=charts.INK if known else "none", linewidth=1.8 if known else 0))
            ax.text(i * cw + cw / 2, j * ch + ch / 2, r["technique_id"], ha="center", va="center", fontsize=7.5, color=ink)
    ax.set_xlim(0, len(order) * cw)
    ax.set_ylim(depth * ch + 0.1, -1.1)
    ax.axis("off")
    n_known = sum(1 for r in rows if r["defense_strength"] not in ("", None))
    what = "all models' reports pooled" if key == "all" else f"the {key} reports"
    ax.set_title(f"ATT&CK techniques named in {what} (v{attack['version']}); fill = risk 0-100, "
                 f"outlined = defense evidence ({n_known} of {len(rows)})", loc="left", fontsize=10.5, color=charts.INK, pad=14)
    fig.text(0.01, 0.01, "Risk = share of reports naming the technique x (1 - defense strength/4); without defense data the "
             "defense term is 0, so the colour then shows report frequency only. Number under a tactic = techniques shown.",
             fontsize=7.5, color=charts.INK2)
    charts._save(fig, out)
    plt.close(fig)


def per_tactic(models: list[str], tables: dict[str, list[dict]], attack: dict, colors: dict[str, str], out: Path) -> None:
    order = [t for t in attack["tactic_order"] if t in attack["tactics"]]
    counts = {m: {t: 0 for t in order} for m in models}
    for m in models:
        for r in tables[m]:
            tech = attack["techniques"].get(r["technique_id"])
            for t in (tech["tactics"] if tech else []):
                if t in counts[m]:
                    counts[m][t] += 1
    fig, ax = plt.subplots(figsize=(11, 4.6))
    n = len(models)
    w = 0.8 / n
    for k, m in enumerate(models):
        xs = [i + (k - (n - 1) / 2) * w for i in range(len(order))]
        vals = [counts[m][t] for t in order]
        ax.bar(xs, vals, width=w * 0.88, color=colors[m], label=m)
        for x, v in zip(xs, vals):
            if v:
                ax.text(x, v + 0.15, str(v), ha="center", va="bottom", fontsize=7, color=charts.INK)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels([attack["tactics"][t]["name"] for t in order], rotation=30, ha="right", fontsize=8.5)
    ax.set_ylabel("distinct techniques named")
    ax.yaxis.grid(True, color=charts.GRID)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_ylim(0, max(max(c.values()) for c in counts.values()) * 1.3 + 0.5)
    ax.legend(frameon=False, fontsize=8.5, ncol=n, loc="upper left")
    ax.set_title("ATT&CK coverage by tactic: techniques named per model (all reports of a model pooled)", loc="left",
                 fontsize=10.5, color=charts.INK)
    charts._save(fig, out)
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", help="one model key (default: every model with a risk table, plus 'all')")
    a = ap.parse_args()
    charts._style()
    attack = attack_data.load()
    OUT.mkdir(exist_ok=True)
    keys = [m["key"] for m in yaml.safe_load((ROOT / "models.yaml").read_text(encoding="utf-8"))["models"]]
    have = [k for k in keys + ["all"] if (LAYERS / f"{k}_risk_table.csv").exists()]
    if a.model:
        have = [a.model]
    tables = {}
    for k in have:
        p = LAYERS / f"{k}_risk_table.csv"
        if not p.exists():
            sys.exit(f"missing {p}; run: python attack_layer.py all --model {k} --defense defense.csv")
        tables[k] = read_table(p)
        matrix(k, tables[k], attack, OUT / f"attack_matrix_{k}.png")
        print(f"wrote results/attack_matrix_{k}.png ({len(tables[k])} techniques)")
    models = [k for k in have if k != "all"]
    if len(models) >= 2:
        colors = {k: charts.PALETTE[keys.index(k) % len(charts.PALETTE)] for k in models}
        per_tactic(models, tables, attack, colors, OUT / "techniques_per_tactic.png")
        print("wrote results/techniques_per_tactic.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
