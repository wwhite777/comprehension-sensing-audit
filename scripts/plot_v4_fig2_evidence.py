"""v4 Figure 2: (a) within-dataset AUCs with CIs; (b) incremental effects.

EXACT DATA from frozen artifacts (corrected labels throughout):
  r2/r2_results.json, r1/sklearn.json, r4/equivalence.json,
  e6_wordgru_corrected/five_seed_summary.json, roamm/roamm_loso_results.json
LEGEND RULE: legends live OUTSIDE the axes (above), never over bars.
Caption must state values are not comparable across datasets.
Output: result/figure/chi2027/v4_fig2_evidence.{png,pdf}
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
C = {'content': "#E69F00", 'gaze': "#009E73", 'eeg': "#CC79A7",
     'both': "#56B4E9", 'temporal': "#D55E00", 'neural': "#999999"}

r2 = json.load(open(R / "r2/r2_results.json"))
sk = json.load(open(R / "r1/sklearn.json"))
r4 = json.load(open(R / "r4/equivalence.json"))
gru = json.load(open(R / "e6_wordgru_corrected/five_seed_summary.json"))
lo = json.load(open(R / "roamm/roamm_loso_results.json"))
rng = np.random.default_rng(42)


def ci(folds):
    v = np.asarray(folds, dtype=float)
    b = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(10000)]
    return float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


# ---------------- panel (a) data ----------------
groups = []
z = r2['zuco']
groups.append(('ZuCo\n(sentence)', [
    ('item difficulty', z['item_difficulty_baseline']['auc_mean'],
     ci(z['item_difficulty_baseline']['per_fold']), 'content'),
    ('best pooled sensing', sk['gb_both']['qa_auc_mean'],
     ci(sk['gb_both']['per_fold_qa_auc']), 'neural'),
    ('gaze GRU (5 seeds)', gru['seed_avg_reader_auc_mean'],
     tuple(gru['hier_ci95']), 'temporal')]))
ro = r2['roamm']
groups.append(('ROAMM\n(page)', [
    ('item difficulty', ro['difficulty_baseline']['auc_mean'],
     ci(ro['difficulty_baseline']['per_fold']), 'content'),
    ('gaze', ro['gaze_lr']['auc_mean'], ci(ro['gaze_lr']['per_fold']), 'gaze'),
    ('EEG', lo['models']['eeg128_lr']['auc_mean'],
     ci(lo['models']['eeg128_lr']['per_fold']), 'eeg'),
    ('EEG+gaze', lo['models']['both_lr']['auc_mean'],
     ci(lo['models']['both_lr']['per_fold']), 'both')]))
os_ = r2['onestop']
groups.append(('OneStop\n(paragraph)', [
    ('item difficulty', os_['difficulty_baseline_readerCV']['auc_mean'],
     ci(os_['difficulty_baseline_readerCV']['per_reader']), 'content'),
    ('gaze', os_['gaze_readerCV']['auc_mean'],
     ci(os_['gaze_readerCV']['per_reader']), 'gaze'),
    ('gaze, unseen items', os_['gaze_itemgrouped']['auc_mean'],
     ci(os_['gaze_itemgrouped']['per_reader']), 'gaze')]))

# ---------------- panel (b) data ----------------
inc = [
    ('ROAMM:\ngaze $-$ difficulty',
     r4['roamm_gaze_minus_difficulty']['mean'],
     tuple(r4['roamm_gaze_minus_difficulty']['ci95']), 'gaze'),
    ('ROAMM:\nEEG increment\nover gaze',
     r4['roamm_eeg_increment_over_gaze']['mean'],
     tuple(r4['roamm_eeg_increment_over_gaze']['ci95']), 'eeg'),
    ('OneStop:\ngaze $-$ difficulty',
     np.mean(os_['gaze_vs_difficulty_paired']['per_reader_delta']),
     ci(os_['gaze_vs_difficulty_paired']['per_reader_delta']), 'gaze'),
    ('ZuCo:\nbest sensing $-$\ndifficulty',
     np.mean(np.array(sk['gb_both']['per_fold_qa_auc'])
             - np.array(z['item_difficulty_baseline']['per_fold'])),
     ci(np.array(sk['gb_both']['per_fold_qa_auc'])
        - np.array(z['item_difficulty_baseline']['per_fold'])), 'neural'),
]

print("panel a:")
for gname, bars in groups:
    for label, m, (lo_, hi_), _ in bars:
        print(f"  {gname.split(chr(10))[0]} {label}: {m:.4f} [{lo_:.3f},{hi_:.3f}]")
print("panel b:")
for label, m, (lo_, hi_), _ in inc:
    print(f"  {label.replace(chr(10),' ')}: {m:+.4f} [{lo_:+.3f},{hi_:+.3f}]")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.2),
                               gridspec_kw={'width_ratios': [1.7, 1]})
# (a)
x = 0
ticks, ticklabels = [], []
seen = set()
for gname, bars in groups:
    xs = []
    for label, m, (lo_, hi_), theme in bars:
        leg = {'content': 'content baseline (no sensors)', 'gaze': 'gaze',
               'eeg': 'EEG', 'both': 'EEG+gaze', 'temporal': 'temporal gaze',
               'neural': 'pooled sensing (best)'}[theme]
        ax1.bar(x, m, 0.8, yerr=[[m - lo_], [hi_ - m]], capsize=3,
                color=C[theme], edgecolor='black', linewidth=0.6,
                error_kw={'linewidth': 1.0},
                label=leg if leg not in seen else None)
        seen.add(leg)
        xs.append(x)
        x += 1
    ticks.append(np.mean(xs))
    ticklabels.append(gname)
    x += 1.2
ax1.axhline(0.5, color='black', linestyle='--', linewidth=0.9)
ax1.set_xticks(ticks)
ax1.set_xticklabels(ticklabels, fontsize=9.5)
ax1.set_ylabel('Per-reader AUC (subject-independent)', fontsize=10)
ax1.set_ylim(0.40, 0.78)
ax1.set_title('(a) Within-corpus prediction (whiskers: 95 % CIs)',
              fontsize=10)
ax1.legend(fontsize=7.8, ncol=3, loc='lower center',
           bbox_to_anchor=(0.5, 1.06), frameon=False)
ax1.spines[['top', 'right']].set_visible(False)

# (b)
for i, (label, m, (lo_, hi_), theme) in enumerate(inc):
    ax2.errorbar([m], [i], xerr=[[m - lo_], [hi_ - m]], fmt='o',
                 color=C[theme], markersize=7, capsize=4, linewidth=1.6,
                 markeredgecolor='black', markeredgewidth=0.6)
ax2.axvline(0, color='black', linestyle='--', linewidth=0.9)
ax2.axvline(0.03, color='gray', linestyle=':', linewidth=1.0)
ax2.text(0.033, -0.42, 'pre-specified +0.03', fontsize=7.5, color='gray',
         ha='left', va='top')
ax2.set_yticks(range(len(inc)))
ax2.set_yticklabels([l for l, *_ in inc], fontsize=8.5)
ax2.set_xlabel('ΔAUC (paired, 95% CI)', fontsize=10)
ax2.set_title('(b) Incremental value of sensing', fontsize=10)
ax2.invert_yaxis()
ax2.spines[['top', 'right']].set_visible(False)

fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"v4_fig2_evidence.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/v4_fig2_evidence.png/pdf")
