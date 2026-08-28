"""v4 Figure 4: matched-budget prompting — (a) precision by policy with 95%
cluster-bootstrap CIs vs failure base rates; (b) per-reader precision spread.

EXACT DATA: result/chi2027/r5/online_burden.json (v2 schema, matched block).
LEGEND RULE: legends outside the axes. Output: v4_fig4_burden.{png,pdf}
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
r5 = json.load(open(R / "r5/online_burden.json"))
C = {'difficulty': "#E69F00", 'gaze': "#009E73",
     'gaze_plus_difficulty': "#56B4E9"}
LBL = {'difficulty': 'content difficulty', 'gaze': 'gaze',
       'gaze_plus_difficulty': 'gaze + difficulty'}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.6))

corpora = [('roamm', 'ROAMM (page)'), ('zuco', 'ZuCo (sentence)')]
x = 0
ticks, tlabels = [], []
seen = set()
print("panel a (matched @10%):")
for ckey, cname in corpora:
    m = r5[ckey]['matched']['budget_10']
    # per-reader lift = precision - base, so mean base = mean prec - mean lift
    base = m['difficulty']['precision_mean'] - m['difficulty']['lift_vs_base_mean']
    xs = []
    for pol in ['difficulty', 'gaze', 'gaze_plus_difficulty']:
        d = m[pol]
        lo, hi = d['precision_ci']
        ax1.bar(x, d['precision_mean'], 0.8,
                yerr=[[d['precision_mean'] - lo], [hi - d['precision_mean']]],
                capsize=3, color=C[pol], edgecolor='black', linewidth=0.6,
                error_kw={'linewidth': 1.0},
                label=LBL[pol] if pol not in seen else None)
        seen.add(pol)
        print(f"  {cname} {pol}: {d['precision_mean']:.3f} [{lo:.3f},{hi:.3f}] "
              f"(base {base:.3f})")
        xs.append(x)
        x += 1
    ax1.hlines(base, xs[0] - 0.55, xs[-1] + 0.55, color='black',
               linestyle='--', linewidth=1.1)
    ax1.text(xs[-1] + 0.62, base, f'base\n{base:.2f}', fontsize=7.5,
             va='center')
    ticks.append(np.mean(xs))
    tlabels.append(cname)
    x += 1.6
ax1.set_xticks(ticks)
ax1.set_xticklabels(tlabels, fontsize=9.5)
ax1.set_ylabel('Prompt precision @ matched 10% budget', fontsize=10)
ax1.set_ylim(0, 0.72)
ax1.set_title('(a) Matched-budget policies: precision vs. failure base rate',
              fontsize=10)
ax1.legend(fontsize=8.2, ncol=3, loc='lower center',
           bbox_to_anchor=(0.5, 1.06), frameon=False)
ax1.spines[['top', 'right']].set_visible(False)

print("panel b: per-reader precision points")
pos = 0
yticks, ylabels = [], []
rng = np.random.default_rng(1)
for ckey, cname in corpora:
    m = r5[ckey]['matched']['budget_10']
    for pol in ['difficulty', 'gaze']:
        vals = list(m[pol]['per_reader_precision'].values())
        jitter = (rng.random(len(vals)) - 0.5) * 0.3
        ax2.scatter(vals, np.full(len(vals), pos) + jitter, s=14,
                    color=C[pol], alpha=0.75, edgecolor='black',
                    linewidth=0.3)
        ax2.scatter([np.mean(vals)], [pos], marker='D', s=42, color='white',
                    edgecolor='black', zorder=5, linewidth=1.0)
        yticks.append(pos)
        ylabels.append(f"{cname.split(' ')[0]}: {LBL[pol]}")
        pos += 1
    pos += 0.6
ax2.set_yticks(yticks)
ax2.set_yticklabels(ylabels, fontsize=8.5)
ax2.set_xlabel('Per-reader precision @ matched 10% (diamond: mean)',
               fontsize=9.5)
ax2.set_title('(b) Reader-level spread of the two lead policies',
              fontsize=10)
ax2.invert_yaxis()
ax2.spines[['top', 'right']].set_visible(False)

fig.tight_layout()
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f"v4_fig4_burden.{ext}", dpi=300, bbox_inches='tight')
print(f"-> {OUT}/v4_fig4_burden.png/pdf")
