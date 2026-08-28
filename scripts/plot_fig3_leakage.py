"""Figure 3: target-leakage ladder — learned models never exceed no-learning
arithmetic at any rung.

EXACT DATA:
  L0 model r:  result/chi2027/e1_noratio/*/e1_unified_eval.json (reference_315dim.eeg_only)
  L1 model r:  same files (eeg_only wl_r, 210-dim retrain)
  L3 model r:  result/chi2027/l3_channel_disjoint/*/l3_unified_eval.json (eeg_only)
  trivial:     result/chi2027/l5_trivial/l5_results.json (arith L0=1.0, L1, L3)
Output: result/figure/chi2027/fig3_leakage_ladder.{png,pdf}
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

e1 = {m: json.load(open(R / f"e1_noratio/{m}/e1_unified_eval.json"))
      for m in ["masked_mlp", "vanilla", "tempered"]}
l3 = {m: json.load(open(R / f"l3_channel_disjoint/{m}/l3_unified_eval.json"))
      for m in ["masked_mlp", "tempered"]}
l5 = json.load(open(R / "l5_trivial/l5_results.json"))

rungs = ["Ratio included\n(direct leakage)",
         "Ratio removed;\ncomponents retained",
         "Target channels\nexcluded"]
trivial = [l5['arith']['L0_copy'], l5['arith']['L1_from_theta_alpha'],
           l5['arith']['L3_cross_channel']]
model_vals = {
    'Masked MLP': [e1['masked_mlp']['reference_315dim']['eeg_only']['wl_r_mean'],
                   e1['masked_mlp']['eeg_only']['wl_r_mean'],
                   l3['masked_mlp']['eeg_only']['wl_r_mean']],
    'PoE-VAE (vanilla)': [e1['vanilla']['reference_315dim']['eeg_only']['wl_r_mean'],
                          e1['vanilla']['eeg_only']['wl_r_mean'], None],
    'PoE-VAE (tempered)': [e1['tempered']['reference_315dim']['eeg_only']['wl_r_mean'],
                           e1['tempered']['eeg_only']['wl_r_mean'],
                           l3['tempered']['eeg_only']['wl_r_mean']],
}
print("rung | trivial |", " | ".join(model_vals))
for i, rg in enumerate(['L0', 'L1', 'L3']):
    print(rg, f"{trivial[i]:.3f}",
          [None if v[i] is None else round(v[i], 3) for v in model_vals.values()])

fig, ax = plt.subplots(figsize=(7.2, 4.0))
x = np.arange(len(rungs))
w = 0.2
colors = {'Masked MLP': "#999999", 'PoE-VAE (vanilla)': "#56B4E9",
          'PoE-VAE (tempered)': "#0072B2"}
for j, (name, vals) in enumerate(model_vals.items()):
    xs = [x[i] + (j - 1) * w for i in range(len(rungs)) if vals[i] is not None]
    ys = [v for v in vals if v is not None]
    ax.bar(xs, ys, w * 0.92, label=name, color=colors[name],
           edgecolor='black', linewidth=0.6)
# trivial ceilings as thick horizontal caps per rung
for i, tv in enumerate(trivial):
    ax.hlines(tv, x[i] - 1.7 * w, x[i] + 1.7 * w, color="#D55E00",
              linewidth=2.6, zorder=5)
    ax.text(x[i] + 1.72 * w, tv, f'{tv:.3f}', color="#D55E00", fontsize=8.5,
            va='center', ha='left')
ax.hlines([], [], [], color="#D55E00", linewidth=2.6,
          label='no-learning target-reconstruction baseline')
ax.set_xticks(x)
ax.set_xticklabels(rungs, fontsize=9)
ax.set_ylabel('EEG-only workload correlation $r$', fontsize=10)
ax.set_ylim(0, 1.09)
ax.set_title('Learned models never exceed no-learning reconstruction of the '
             'theta/alpha target', fontsize=10, pad=44)
# legend OUTSIDE the axes (standing rule: never overlap bars)
ax.legend(fontsize=8.5, ncol=2, loc='lower center',
          bbox_to_anchor=(0.5, 1.005), frameon=False)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"fig3_leakage_ladder.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/fig3_leakage_ladder.png/pdf")
