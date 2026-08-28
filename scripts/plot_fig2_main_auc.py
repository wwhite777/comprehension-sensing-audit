"""Figure 2: main feasibility results — ZuCo LOSO (left) + ROAMM replication (right).

EXACT DATA from frozen artifacts (research-figures rules; no hand-typed values):
  left:  result/chi2027/tables/t1_main.json  (means + bootstrap CIs)
         result/chi2027/e6_wordgru/e6_results{,_seed123,_seed7}.json
  right: result/chi2027/roamm/roamm_loso_results.json
Output: result/figure/chi2027/fig2_main_auc.{png,pdf}
Run: main venv python, individually.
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
OUT.mkdir(parents=True, exist_ok=True)

# Okabe–Ito colorblind-safe
C_SIMPLE, C_NEURAL, C_TEMPORAL, C_GAZE, C_EEG, C_BOTH = (
    "#0072B2", "#999999", "#D55E00", "#009E73", "#CC79A7", "#56B4E9")

t1 = json.load(open(R / "tables/t1_main.json"))
e6 = [json.load(open(R / f"e6_wordgru/{f}"))
      for f in ["e6_results.json", "e6_results_seed123.json",
                "e6_results_seed7.json"]]
ro = json.load(open(R / "roamm/roamm_loso_results.json"))["models"]

# ---- console table (exact numbers encoded) ----
print("ZuCo panel:")
for k, v in t1.items():
    print(f"  {v['label']}: {v['auc_mean']:.4f} CI {v['ci']}")
for d in e6:
    print(f"  WordGRU seed {d['seed']}: {d['qa_auc_mean']:.4f}")
print("ROAMM panel:")
for k, v in ro.items():
    print(f"  {k}: {v['auc_mean']:.4f} ± {v['auc_std']:.4f} "
          f"p_holm {v['p_vs_chance_holm']:.4f}")

onestop = json.load(open(R / "onestop/onestop_results.json"))
print("OneStop panel:")
for k in ['pooled_lr', 'pooled_gb', 'temporal_gru']:
    v = onestop[k]
    print(f"  {k}: {v['per_participant_auc_mean']:.4f} "
          f"CI {v['ci95_cluster']} p {v['p_vs_chance']:.2e}")

fig, (ax1, ax2, ax3) = plt.subplots(
    1, 3, figsize=(13.2, 4.0), gridspec_kw={'width_ratios': [1.25, 0.95, 0.7]})

# ---------- left: ZuCo ----------
order = ['logreg', 'gradient_boosting', 'masked_mlp', 'neurobelief_vanilla',
         'neurobelief_tempered']
labels = ['Logistic\nRegression', 'Gradient\nBoosting', 'Masked\nMLP',
          'PoE-VAE\n(vanilla)', 'PoE-VAE\n(tempered)']
colors = [C_SIMPLE, C_SIMPLE, C_NEURAL, C_NEURAL, C_NEURAL]
x = np.arange(len(order))
means = [t1[k]['auc_mean'] for k in order]
lo = [t1[k]['auc_mean'] - t1[k]['ci'][0] for k in order]
hi = [t1[k]['ci'][1] - t1[k]['auc_mean'] for k in order]
ax1.bar(x, means, 0.62, yerr=[lo, hi], capsize=3, color=colors,
        edgecolor='black', linewidth=0.6, error_kw={'linewidth': 1.0})

# WordGRU: mean bar + 3 seed dots
gx = len(order) + 0.35
g_means = [d['qa_auc_mean'] for d in e6]
ax1.bar([gx], [np.mean(g_means)], 0.62, color=C_TEMPORAL,
        edgecolor='black', linewidth=0.6)
ax1.scatter([gx - 0.12, gx, gx + 0.12], sorted(g_means), s=18, zorder=5,
            facecolor='white', edgecolor='black', linewidth=0.8,
            label='individual seeds')
ax1.axhline(0.5, color='black', linestyle='--', linewidth=0.9)
ax1.text(-0.45, 0.503, 'chance', fontsize=8, va='bottom')
ax1.set_xticks(list(x) + [gx])
ax1.set_xticklabels(labels + ['Word-level\ngaze GRU'], fontsize=8.5)
ax1.set_ylabel('Comprehension AUC (LOSO)', fontsize=10)
ax1.set_ylim(0.40, 0.70)
ax1.set_title('ZuCo 2.0 — 18 readers, sentence level\n'
              '(bars: mean; whiskers: 95% bootstrap CI; dots: seeds)',
              fontsize=9.5)
ax1.legend(fontsize=8, loc='upper left', frameon=False)
ax1.spines[['top', 'right']].set_visible(False)

# ---------- right: ROAMM ----------
r_order = ['gaze9_lr', 'gaze9_gb', 'eeg128_lr', 'eeg3_lr', 'both_lr', 'both_gb']
r_labels = ['Gaze\nLR', 'Gaze\nGB', 'EEG-128\nLR', 'EEG-3\nLR',
            'Both\nLR', 'Both\nGB']
r_colors = [C_GAZE, C_GAZE, C_EEG, C_EEG, C_BOTH, C_BOTH]
rx = np.arange(len(r_order))
r_means = [ro[k]['auc_mean'] for k in r_order]
r_sem = [ro[k]['auc_std'] / np.sqrt(ro[k]['n_folds']) for k in r_order]
ax2.bar(rx, r_means, 0.62, yerr=np.array(r_sem) * 1.96, capsize=3,
        color=r_colors, edgecolor='black', linewidth=0.6,
        error_kw={'linewidth': 1.0})
for i, k in enumerate(r_order):
    if ro[k]['p_vs_chance_holm'] < 0.05:
        ax2.text(rx[i], r_means[i] + 1.96 * r_sem[i] + 0.008, '†',
                 ha='center', fontsize=10)
ax2.axhline(0.5, color='black', linestyle='--', linewidth=0.9)
ax2.set_xticks(rx)
ax2.set_xticklabels(r_labels, fontsize=8.5)
ax2.set_ylim(0.40, 0.70)
ax2.set_title('ROAMM — 44 readers, page level\n'
              '(† = differs from chance, Holm-corrected Wilcoxon)',
              fontsize=9.5)
ax2.spines[['top', 'right']].set_visible(False)

# ---------- right: OneStop (180 readers, paragraph level) ----------
o_order = [('pooled_lr', 'Gaze\npooled LR', C_GAZE),
           ('pooled_gb', 'Gaze\npooled GB', C_GAZE),
           ('temporal_gru', 'Gaze\ntemporal GRU', C_TEMPORAL)]
ox = np.arange(len(o_order))
o_means = [onestop[k]['per_participant_auc_mean'] for k, _, _ in o_order]
o_err = [[onestop[k]['per_participant_auc_mean'] - onestop[k]['ci95_cluster'][0]
          for k, _, _ in o_order],
         [onestop[k]['ci95_cluster'][1] - onestop[k]['per_participant_auc_mean']
          for k, _, _ in o_order]]
ax3.bar(ox, o_means, 0.6, yerr=o_err, capsize=3,
        color=[c for _, _, c in o_order], edgecolor='black', linewidth=0.6,
        error_kw={'linewidth': 1.0})
for i, (k, _, _) in enumerate(o_order):
    if onestop[k]['p_vs_chance'] < 0.05:
        ax3.text(ox[i], o_means[i] + o_err[1][i] + 0.008, '†', ha='center',
                 fontsize=10)
ax3.axhline(0.5, color='black', linestyle='--', linewidth=0.9)
ax3.set_xticks(ox)
ax3.set_xticklabels([l for _, l, _ in o_order], fontsize=8.5)
ax3.set_ylim(0.40, 0.70)
ax3.set_title('OneStop — 180 readers,\nparagraph level (gaze only)',
              fontsize=9.5)
ax3.spines[['top', 'right']].set_visible(False)

fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"fig2_main_auc.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/fig2_main_auc.png/pdf")
