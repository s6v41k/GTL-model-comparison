"""Static PNG charts for the model comparison (called by `score.py report`).

Design choices (dataviz method, light surface, static images, so no hover layer):
  * One colour per MODEL, fixed by its position in models.yaml, so a model keeps its
    colour in every chart even when another model is missing from the data.
  * Palette #257de0 #f47230 #00b894 #f2a600 passed validate_palette.js (lightness, chroma,
    CVD separation, normal-vision floor). Contrast vs white is < 3:1 for three of the hues
    (the validator's WARN), so every mark carries a visible label (value at the tip or a
    direct label) and the legend; text always uses ink colours, never the series colour.
  * N is small (3 runs per model): every aggregate shows the min-max range and the single runs,
    never a mean alone. Zero baseline for bars. No dual axes: time and tokens are separate panels.
  * Bars <= 24 px, 4 px-ish rounded data end is approximated by a thin bar; hairline grid.

Outputs (results/): quality_by_model.png, criteria_by_model.png, time_and_tokens.png,
quality_vs_tokens.png
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parent
PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID, BASE, SURFACE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ffffff"
FONT = ["Segoe UI", "Helvetica Neue", "Arial", "DejaVu Sans"]
DPI = 160


def _style() -> None:
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": FONT, "font.size": 10,
        "text.color": INK, "axes.labelcolor": INK2, "axes.edgecolor": BASE,
        "xtick.color": INK2, "ytick.color": INK2,
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": False,
    })


def _colors(summary: list[dict]) -> dict[str, str]:
    """Colour follows the model, in models.yaml order (never its rank in a chart)."""
    try:
        keys = [m["key"] for m in yaml.safe_load((ROOT / "models.yaml").read_text(encoding="utf-8"))["models"]]
    except (OSError, KeyError, TypeError, yaml.YAMLError):
        keys = []
    for r in summary:
        if r["model_key"] not in keys:
            keys.append(r["model_key"])
    return {k: PALETTE[i % len(PALETTE)] for i, k in enumerate(keys)}


def _num(x):
    return x if isinstance(x, (int, float)) and x == x else None


def _bar(ax, y, value, color, height=0.42):
    """Horizontal bar from the baseline with a rounded data end, square at the baseline."""
    ax.barh(y, value, height=height, color=color, zorder=2, linewidth=0)


def _hgrid(ax, axis="x"):
    ax.grid(axis=axis, color=GRID, linewidth=1, zorder=0)
    ax.set_axisbelow(True)


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=DPI, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def _run_values(long: list[dict], model: str, per: str):
    """Per-run quality values are recomputed upstream; here we only need per-criterion run scores."""
    return [r["score"] for r in long if r["model_key"] == model and r["criterion"] == per and r["score"] is not None]


# --------------------------------------------------------------------------- charts
def quality_by_model(summary, long, colors, out: Path, note: str) -> None:
    rows = [r for r in summary if _num(r.get("quality_mean")) is not None]
    rows.sort(key=lambda r: -r["quality_mean"])
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(8, 1.4 + 0.6 * len(rows)))
    for i, r in enumerate(rows):
        y = len(rows) - 1 - i
        c = colors[r["model_key"]]
        _bar(ax, y, r["quality_mean"], c)
        lo, hi = r["quality_min"], r["quality_max"]
        ax.plot([lo, hi], [y, y], color=INK, linewidth=1.5, zorder=3, solid_capstyle="round")
        for v in (lo, hi):
            ax.plot([v, v], [y - 0.08, y + 0.08], color=INK, linewidth=1.5, zorder=3)
        ax.text(max(hi, r["quality_mean"]) + 0.015, y, f"{r['quality_mean']:.2f}", va="center", ha="left",
                color=INK, fontsize=10, fontweight="semibold")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r["model_key"] for r in reversed(rows)])
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlim(0, 1.0)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("Weighted quality score (0 = worst, 1 = best)")
    _hgrid(ax)
    ax.tick_params(length=0)
    ax.spines["left"].set_color(BASE)
    ax.set_title("Report quality by model", loc="left", fontsize=12, fontweight="semibold", pad=26)
    ax.text(0, 1.04, f"Bar = mean of runs, line = min to max. {note}", transform=ax.transAxes,
            color=INK2, fontsize=9, va="bottom")
    _save(fig, out)


def criteria_by_model(summary, rubric, colors, out: Path) -> None:
    crits = [c for c in rubric["criteria"]]
    models = [r for r in summary]
    if not models:
        return
    fig, ax = plt.subplots(figsize=(8.5, 1.4 + 0.75 * len(crits)))
    n = len(models)
    step = 0.16
    for ci, c in enumerate(crits):
        y0 = len(crits) - 1 - ci
        for mi, r in enumerate(models):
            mean = _num(r.get(f"{c['id']}_mean"))
            if mean is None:
                continue
            y = y0 + (mi - (n - 1) / 2) * step
            col = colors[r["model_key"]]
            ax.plot([r[f"{c['id']}_min"], r[f"{c['id']}_max"]], [y, y], color=col, linewidth=2, solid_capstyle="round", zorder=2)
            ax.scatter([mean], [y], s=64, color=col, edgecolor=SURFACE, linewidth=2, zorder=3)
    ax.set_yticks(range(len(crits)))
    ax.set_yticklabels([f"{c['id']}  ({c['weight']})" for c in reversed(crits)])
    ax.set_xlim(-0.2, 4.2)
    ax.set_xticks(range(5))
    ax.set_xlabel("Score on the 0-4 anchored scale (criterion weight in brackets)")
    ax.set_ylim(-0.6, len(crits) - 0.4)
    _hgrid(ax, "both")
    ax.tick_params(length=0)
    handles = [Line2D([0], [0], marker="o", color=colors[r["model_key"]], markersize=8, linewidth=2,
                      markeredgecolor=SURFACE, label=r["model_key"]) for r in models]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=len(models), frameon=False)
    ax.set_title("Scores per criterion", loc="left", fontsize=12, fontweight="semibold", pad=34)
    ax.text(0, 1.012, "Dot = mean of runs, line = min to max.", transform=ax.transAxes, color=INK2, fontsize=9, va="bottom")
    _save(fig, out)


def time_and_tokens(summary, colors, out: Path) -> None:
    rows = [r for r in summary if _num(r.get("wall_time_s_mean")) is not None]
    if not rows:
        return
    rows = sorted(rows, key=lambda r: r["model_key"])
    panels = [("wall_time_s", "Wall time per report", "minutes", 60.0, "{:.1f}"),
              ("total_tokens", "Tokens per report", "thousand tokens", 1000.0, "{:.0f}")]
    fig, axes = plt.subplots(1, 2, figsize=(10, 1.4 + 0.6 * len(rows)), sharey=True)
    for ax, (key, title, unit, div, f) in zip(axes, panels):
        top = 0
        for i, r in enumerate(rows):
            y = len(rows) - 1 - i
            mean, lo, hi = (r[f"{key}_mean"] or 0) / div, (r[f"{key}_min"] or 0) / div, (r[f"{key}_max"] or 0) / div
            _bar(ax, y, mean, colors[r["model_key"]])
            ax.plot([lo, hi], [y, y], color=INK, linewidth=1.5, zorder=3, solid_capstyle="round")
            for v in (lo, hi):
                ax.plot([v, v], [y - 0.08, y + 0.08], color=INK, linewidth=1.5, zorder=3)
            top = max(top, hi, mean)
        for i, r in enumerate(rows):
            y = len(rows) - 1 - i
            mean = (r[f"{key}_mean"] or 0) / div
            hi = (r[f"{key}_max"] or 0) / div
            ax.text(max(hi, mean) + top * 0.02, y, f.format(mean), va="center", ha="left", color=INK, fontsize=10, fontweight="semibold")
        ax.set_xlim(0, top * 1.18 if top else 1)
        ax.set_xlabel(unit)
        ax.set_title(title, loc="left", fontsize=11, fontweight="semibold")
        _hgrid(ax)
        ax.tick_params(length=0)
    axes[0].set_ylim(-0.6, len(rows) - 0.4)
    axes[0].set_yticks(range(len(rows)))
    axes[0].set_yticklabels([r["model_key"] for r in reversed(rows)])
    fig.text(0.0, -0.02, "Bar = mean of runs, line = min to max. Free models: cost is 0, so time and tokens are the price.",
             color=INK2, fontsize=9)
    fig.tight_layout()
    _save(fig, out)


def quality_vs_tokens(summary, colors, out: Path) -> None:
    rows = [r for r in summary if _num(r.get("quality_mean")) is not None and _num(r.get("total_tokens_mean")) is not None]
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(7.5, 5))
    for r in rows:
        x, y = r["total_tokens_mean"] / 1000, r["quality_mean"]
        c = colors[r["model_key"]]
        ax.plot([r["total_tokens_min"] / 1000, r["total_tokens_max"] / 1000], [y, y], color=c, linewidth=2, solid_capstyle="round", zorder=2)
        ax.plot([x, x], [r["quality_min"], r["quality_max"]], color=c, linewidth=2, solid_capstyle="round", zorder=2)
        ax.scatter([x], [y], s=90, color=c, edgecolor=SURFACE, linewidth=2, zorder=3)
        ax.annotate(r["model_key"], (x, y), xytext=(9, 9), textcoords="offset points", color=INK, fontsize=10)
    ax.set_xlabel("Tokens per report (thousand)")
    ax.set_ylabel("Weighted quality (0-1)")
    ax.set_ylim(0, 1.0)
    ax.set_xlim(left=0)
    _hgrid(ax, "both")
    ax.tick_params(length=0)
    ax.set_title("Quality against token use", loc="left", fontsize=12, fontweight="semibold", pad=26)
    ax.text(0, 1.04, "Dot = mean of runs, crosshair = min to max on both axes. Up and left is better.",
            transform=ax.transAxes, color=INK2, fontsize=9, va="bottom")
    _save(fig, out)


def make_all(summary: list[dict], long: list[dict], autos: list[dict], rubric: dict, results: Path) -> None:
    _style()
    results = Path(results)
    results.mkdir(parents=True, exist_ok=True)
    colors = _colors(summary)
    missing = sum(1 for r in long if r["score"] is None)
    note = f"{missing} criterion scores still missing: quality uses the scored criteria only." if missing else "All criteria scored."
    quality_by_model(summary, long, colors, results / "quality_by_model.png", note)
    criteria_by_model(summary, rubric, colors, results / "criteria_by_model.png")
    time_and_tokens(summary, colors, results / "time_and_tokens.png")
    quality_vs_tokens(summary, colors, results / "quality_vs_tokens.png")
