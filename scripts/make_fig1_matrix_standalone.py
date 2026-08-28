#!/usr/bin/env python3
"""Figure 1: dataset x evaluation-contract matrix. Self-contained matplotlib
(no external toolkit). EXACT DATA from frozen artifacts.

Output: result/figure/chi2027/v4_fig1_matrix.png
"""

# --- repository-relative paths -------------------------------------------
# Override either with an environment variable, e.g.
#   REPO_ROOT=/path/to/repo DATA_ROOT=/mnt/corpora python scripts/<this>.py
import os as _os
from pathlib import Path as _Path

REPO_ROOT = _os.environ.get("REPO_ROOT", str(_Path(__file__).resolve().parents[1]))
DATA_ROOT = _os.environ.get("DATA_ROOT", f"{REPO_ROOT}/data")
RESULTS_ROOT = f"{REPO_ROOT}/results"
FIGURES_ROOT = f"{REPO_ROOT}/figures"
SCRIPTS_ROOT = f"{REPO_ROOT}/scripts"
# -------------------------------------------------------------------------

import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

R = Path(f"{RESULTS_ROOT}")
OUT = Path(f"{FIGURES_ROOT}/v4_fig1_matrix.png")

r2 = json.load(open(R / "r2/r2_results.json"))
gru = json.load(open(R / "e6_wordgru_corrected/five_seed_summary.json"))

ROWS = [
    ("ZuCo 2.0", "sentence · EEG+gaze", "18 readers · 46 items · 828 trials",
     "reader-grouped (LOSO)",
     [("content", r2['zuco']['item_difficulty_baseline']['auc_mean'],
       "#E69F00"),
      ("sensing", gru['seed_avg_reader_auc_mean'], "#999999")], "#1a7a4a"),
    ("ROAMM", "page · EEG+gaze", "44 readers · 50 items · 2,200 trials",
     "reader-grouped (LOSO)",
     [("content", r2['roamm']['difficulty_baseline']['auc_mean'], "#E69F00"),
      ("sensing", r2['roamm']['gaze_lr']['auc_mean'], "#009E73")], "#1f5fa8"),
    ("OneStop", "paragraph · gaze",
     "180 readers · 65 items · 10,078 trials", "reader- & item-grouped",
     [("content", r2['onestop']['difficulty_baseline_readerCV']['auc_mean'],
       "#E69F00"),
      ("sensing", r2['onestop']['gaze_readerCV']['auc_mean'], "#009E73")],
     "#6a3fa0"),
]
BANNER = [("Signal", "validated labels + features", "#1a7a4a"),
          ("Prediction", "contracts, baselines, bounds", "#1f5fa8"),
          ("Decision", "matched-budget prompting burden", "#6a3fa0")]


def rounded(ax, x, y, w, h, edge, face="white", lw=1.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.004,rounding_size=0.012",
                                linewidth=lw, edgecolor=edge, facecolor=face,
                                transform=ax.transAxes, zorder=1))


def main():
    fig = plt.figure(figsize=(15, 8.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    fig.text(0.5, 0.965, "Three corpora, one audit discipline",
             ha='center', fontsize=22, fontweight='bold')
    fig.text(0.5, 0.925,
             "per-reader AUC under subject-independent evaluation; mini plots "
             "compare a sensor-free content baseline with the best sensing "
             "model (values not comparable across corpora)",
             ha='center', fontsize=11.5)

    y0, rh, gap = 0.70, 0.185, 0.035
    for i, (name, unit, size, split, bars, color) in enumerate(ROWS):
        y = y0 - i * (rh + gap)
        rounded(ax, 0.03, y, 0.94, rh, color)
        ax.add_patch(plt.Circle((0.065, y + rh * 0.72), 0.017, color=color,
                                transform=ax.transAxes, zorder=3))
        ax.text(0.065, y + rh * 0.72, str(i + 1), color='white', ha='center',
                va='center', fontsize=13, fontweight='bold',
                transform=ax.transAxes, zorder=4)
        ax.text(0.095, y + rh * 0.72, name, color=color, fontsize=16,
                fontweight='bold', va='center', transform=ax.transAxes)
        ax.text(0.10, y + rh * 0.42, unit, fontsize=11.5,
                transform=ax.transAxes)
        ax.text(0.10, y + rh * 0.16, size, fontsize=10,
                transform=ax.transAxes)
        ax.text(0.42, y + rh * 0.42, f"split: {split}", fontsize=10.5,
                transform=ax.transAxes)
        # exact-data mini plot
        mini = fig.add_axes([0.66, y + rh * 0.10, 0.28, rh * 0.78])
        xs = range(len(bars))
        mini.bar(xs, [v for _, v, _ in bars], 0.6,
                 color=[c for _, _, c in bars])
        mini.axhline(0.5, color='black', ls='--', lw=0.8)
        for xb, (_, v, _) in zip(xs, bars):
            mini.text(xb, v + 0.006, f"{v:.2f}", ha='center', fontsize=8)
        mini.set_xticks(list(xs))
        mini.set_xticklabels([l for l, _, _ in bars], fontsize=8)
        mini.set_ylim(0.45, 0.75)
        mini.tick_params(labelsize=7)
        mini.set_ylabel('AUC', fontsize=8)
        for sp in ['top', 'right']:
            mini.spines[sp].set_visible(False)

    bw, bgap, bx0, by = 0.28, 0.035, 0.05, 0.015
    for j, (title, sub, color) in enumerate(BANNER):
        x = bx0 + j * (bw + bgap)
        rounded(ax, x, by, bw, 0.075, color, face="#f7f7f7")
        ax.text(x + bw / 2, by + 0.050, title, ha='center', fontsize=13,
                fontweight='bold', color=color, transform=ax.transAxes)
        ax.text(x + bw / 2, by + 0.022, sub, ha='center', fontsize=9.5,
                transform=ax.transAxes)
        if j < 2:
            ax.annotate('', xy=(x + bw + bgap - 0.006, by + 0.038),
                        xytext=(x + bw + 0.006, by + 0.038),
                        arrowprops=dict(arrowstyle='-|>', lw=2.4, color=color),
                        xycoords=ax.transAxes)

    fig.savefig(OUT, dpi=200)
    print("->", OUT)


if __name__ == '__main__':
    main()
