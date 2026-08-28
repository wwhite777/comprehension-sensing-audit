"""Figure 4: mechanism — (a) complexity ladder + KL-weight curve; (b) temper x KL 2x2.

EXACT DATA:
  tables/t1_main.json (LR, Masked MLP, vanilla, tempered means)
  r1_qaonly/r1_results.json (QA-only MLP)
  e4_kl_ladder/{kl0,kl01,klanneal,vanilla_kl0}/e4_unified_eval.json
Output: result/figure/chi2027/fig4_mechanism.{png,pdf}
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
import numpy as np

R = Path(f"{RESULTS_ROOT}")
OUT = Path(f"{FIGURES_ROOT}")

t1 = json.load(open(R / "tables/t1_main.json"))
r1 = json.load(open(R / "r1_qaonly/r1_results.json"))
e4 = {v: json.load(open(R / f"e4_kl_ladder/{v}/e4_unified_eval.json"))
      for v in ["kl0", "kl01", "klanneal", "vanilla_kl0"]}

LR = t1['logreg']['auc_mean']
ladder = [
    ('Logistic\nRegr.', LR, "#0072B2"),
    ('QA-only\nMLP', r1['qa_auc_mean'], "#56B4E9"),
    ('+multi-\ntask', t1['masked_mlp']['auc_mean'], "#999999"),
    ('+VAE\n(KL=1)', t1['neurobelief_tempered']['auc_mean'],
     "#CC79A7"),
]
kl_curve = [
    ('λ=1', t1['neurobelief_tempered']['auc_mean']),
    ('λ=.1', e4['kl01']['both']['auc_mean']),
    ('λ=0', e4['kl0']['both']['auc_mean']),
    ('anneal', e4['klanneal']['both']['auc_mean']),
]
grid = {
    ('vanilla', 'KL on'): t1['neurobelief_vanilla']['auc_mean'],
    ('vanilla', 'KL off'): e4['vanilla_kl0']['both']['auc_mean'],
    ('tempered', 'KL on'): t1['neurobelief_tempered']['auc_mean'],
    ('tempered', 'KL off'): e4['kl0']['both']['auc_mean'],
}
print("ladder:", [(l, round(v, 4)) for l, v, _ in ladder])
print("kl curve:", [(l.replace(chr(10), ' '), round(v, 4)) for l, v in kl_curve])
print("2x2:", {f"{a}/{b}": round(v, 4) for (a, b), v in grid.items()})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8),
                               gridspec_kw={'width_ratios': [1.35, 1]})
# (a) ladder bars + KL curve appended
xs = np.arange(len(ladder))
ax1.bar(xs, [v for _, v, _ in ladder], 0.6,
        color=[c for _, _, c in ladder], edgecolor='black', linewidth=0.6)
kx = np.arange(len(kl_curve)) * 0.72 + len(ladder) + 0.5
ax1.plot(kx, [v for _, v in kl_curve], marker='o', color="#D55E00",
         linewidth=1.8, markersize=5, label='tempered VAE,\nKL weight varied')
ax1.axhline(LR, color="#0072B2", linestyle=':', linewidth=1.2)
ax1.text(kx[-1] + 0.35, LR, 'LR', color="#0072B2", fontsize=9, va='center')
ax1.axhline(0.5, color='black', linestyle='--', linewidth=0.8)
ax1.set_xticks(list(xs) + list(kx))
ax1.set_xticklabels([l for l, _, _ in ladder] + [l for l, _ in kl_curve],
                    fontsize=8)
ax1.set_ylabel('Comprehension AUC (LOSO)', fontsize=10)
ax1.set_ylim(0.42, 0.58)
ax1.set_xlim(-0.6, kx[-1] + 0.9)
ax1.set_title('(a) Each modeling layer costs; tuning the KL weight recovers—\n'
              'but never exceeds—the simple baseline', fontsize=9.5)
ax1.legend(fontsize=8, loc='upper left', frameon=False)
ax1.spines[['top', 'right']].set_visible(False)

# (b) 2x2
w = 0.32
for j, kl in enumerate(['KL on', 'KL off']):
    vals = [grid[('vanilla', kl)], grid[('tempered', kl)]]
    ax2.bar(np.arange(2) + (j - 0.5) * w * 1.05, vals, w,
            label=kl, color=["#009E73", "#E69F00"][j],
            edgecolor='black', linewidth=0.6)
    for i, v in enumerate(vals):
        ax2.text(i + (j - 0.5) * w * 1.05, v + 0.002, f'{v:.3f}',
                 ha='center', fontsize=8)
ax2.axhline(0.5, color='black', linestyle='--', linewidth=0.8)
ax2.set_xticks([0, 1])
ax2.set_xticklabels(['vanilla PoE\n(β=1)', 'tempered PoE\n(β≈0.8, untrained)'],
                    fontsize=9)
ax2.set_ylim(0.42, 0.56)
ax2.set_title('(b) Temper × KL factorial: both factors cost;\n'
              'β never moved from initialization', fontsize=9.5)
ax2.legend(fontsize=8.5, frameon=False, loc='lower left')
ax2.spines[['top', 'right']].set_visible(False)

fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"fig4_mechanism.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/fig4_mechanism.png/pdf")
