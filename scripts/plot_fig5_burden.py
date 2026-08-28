"""Figure 5: intervention-burden analysis — what AUC ~0.5 means for an adaptive reader.

EXACT DATA: result/chi2027/burden/burden_results.json
Panels: (a) precision at budget (with cluster-bootstrap CIs) vs failure base
rate; (b) recall at budget; annotated with participants-worse-than-baserate.
Output: result/figure/chi2027/fig5_burden.{png,pdf}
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
b = json.load(open(R / "burden/burden_results.json"))

MODELS = [('logreg_gaze', 'Gaze-only LR', "#009E73"),
          ('logreg', 'EEG+gaze LR', "#0072B2"),
          ('tempered', 'PoE-VAE (tempered)', "#999999")]
BUDGETS = [5, 10, 20]
base = b['cal']['logreg']['failure_base_rate']

print(f"failure base rate: {base:.3f}")
for key, label, _ in MODELS:
    for bud in BUDGETS:
        d = b['burden'][key][f'budget_{bud}pct']
        print(f"{label} @{bud}%: prec {d['precision_mean']:.3f} "
              f"{d['precision_ci']} recall {d['recall_mean']:.3f} "
              f"worse {d['participants_worse_than_baserate']}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.7))
x = np.arange(len(BUDGETS))
w = 0.26
for j, (key, label, color) in enumerate(MODELS):
    prec = [b['burden'][key][f'budget_{k}pct']['precision_mean'] for k in BUDGETS]
    ci = [b['burden'][key][f'budget_{k}pct']['precision_ci'] for k in BUDGETS]
    err = [[p - c[0] for p, c in zip(prec, ci)],
           [c[1] - p for p, c in zip(prec, ci)]]
    rec = [b['burden'][key][f'budget_{k}pct']['recall_mean'] for k in BUDGETS]
    ax1.bar(x + (j - 1) * w, prec, w * 0.92, yerr=err, capsize=2.5,
            label=label, color=color, edgecolor='black', linewidth=0.6,
            error_kw={'linewidth': 0.9})
    ax2.bar(x + (j - 1) * w, rec, w * 0.92, label=label, color=color,
            edgecolor='black', linewidth=0.6)
    worse = [b['burden'][key][f'budget_{k}pct']
             ['participants_worse_than_baserate'] for k in BUDGETS]
    for i, wtxt in enumerate(worse):
        ax2.text(x[i] + (j - 1) * w, rec[i] + 0.012, wtxt, ha='center',
                 fontsize=6.5, rotation=0)

ax1.axhline(base, color='black', linestyle='--', linewidth=0.9)
ax1.text(2.42, base + 0.008, f'failure base rate {base:.2f}', fontsize=8,
         ha='right')
ax1.set_xticks(x)
ax1.set_xticklabels([f'{k}%' for k in BUDGETS])
ax1.set_xlabel('Intervention budget (fraction of sentences prompted)',
               fontsize=9)
ax1.set_ylabel('Precision of triggered prompts', fontsize=10)
ax1.set_ylim(0, 1.0)
ax1.set_title('(a) Prompt precision vs. random-triggering baseline',
              fontsize=9.5)
ax1.legend(fontsize=7.5, loc='lower right', frameon=False)
ax1.spines[['top', 'right']].set_visible(False)

ax2.set_xticks(x)
ax2.set_xticklabels([f'{k}%' for k in BUDGETS])
ax2.set_xlabel('Intervention budget', fontsize=9)
ax2.set_ylabel('Fraction of failures detected (recall)', fontsize=10)
ax2.set_ylim(0, 0.42)
ax2.set_title('(b) Coverage of comprehension failures\n'
              '(labels: readers served worse than base rate)', fontsize=9.5)
ax2.spines[['top', 'right']].set_visible(False)

fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"fig5_burden.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/fig5_burden.png/pdf")
