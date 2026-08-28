"""N-CAL + N-BURD + N-POW: decision-space translation of the feasibility result.

Reads result/chi2027/predictions/predictions.csv. Produces
result/chi2027/burden/burden_results.json with three blocks:

CAL   per model: ROC-AUC, PR-AUC (positive class = comprehension FAILURE =
      label 0, the event an adaptive reader intervenes on), balanced accuracy
      at 0.5, Brier score, calibration slope/intercept (logistic recalibration
      fit), participant-cluster bootstrap 95% CIs on AUC.
BURD  intervention-budget analysis: rank sentences by predicted failure risk;
      trigger on the top {5,10,20}% per participant; report precision, recall
      (miss rate), false prompts per 100 sentences, and the number of
      participants for whom the model underperforms a base-rate coin at the
      same budget. Cluster bootstrap CIs.
POW   minimal detectable paired ΔAUC at 80% power, n=18 folds, from the
      observed per-fold SD of paired differences (analytic normal approx +
      10k-sim Wilcoxon check) — "fusion gains larger than X would have been
      detected."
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

import sys
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import csv
import json
import numpy as np
from collections import defaultdict
from sklearn.metrics import (roc_auc_score, average_precision_score,
                             balanced_accuracy_score, brier_score_loss)
from sklearn.linear_model import LogisticRegression

from chi27_common import RESULT_ROOT

PRED = RESULT_ROOT / "predictions" / "predictions.csv"
OUT = RESULT_ROOT / "burden"
OUT.mkdir(parents=True, exist_ok=True)
MODELS = ['tempered', 'vanilla', 'masked_mlp', 'logreg', 'gb', 'logreg_gaze']
BUDGETS = [0.05, 0.10, 0.20]
RNG = np.random.default_rng(42)


def load():
    by_subj = defaultdict(list)
    with open(PRED) as f:
        for row in csv.DictReader(f):
            if float(row['label']) < 0:
                continue
            by_subj[row['subject']].append(row)
    return by_subj


def cluster_boot(values_by_subj, n=10000):
    subs = list(values_by_subj)
    stats = []
    for _ in range(n):
        pick = RNG.choice(len(subs), len(subs), replace=True)
        vals = [values_by_subj[subs[i]] for i in pick]
        stats.append(np.mean(vals))
    return [float(np.percentile(stats, 2.5)), float(np.percentile(stats, 97.5))]


def main():
    by_subj = load()
    subjects = sorted(by_subj)
    res = {'n_labeled': sum(len(v) for v in by_subj.values()),
           'positive_event': 'comprehension FAILURE (label==0)',
           'cal': {}, 'burden': {}, 'power': {}}

    for m in MODELS:
        col = f'prob_{m}'
        # failure risk = 1 - P(correct)
        risk, fail, per_auc = [], [], {}
        for s in subjects:
            r = np.array([1 - float(x[col]) for x in by_subj[s] if x[col]])
            y = np.array([1 - float(x['label']) for x in by_subj[s] if x[col]])
            if len(y) < 3 or len(set(y.tolist())) < 2:
                continue
            risk.append(r); fail.append(y)
            per_auc[s] = float(roc_auc_score(y, r))
        rall, yall = np.concatenate(risk), np.concatenate(fail)
        cal = LogisticRegression().fit(
            np.log(np.clip(rall, 1e-6, 1 - 1e-6) /
                   (1 - np.clip(rall, 1e-6, 1 - 1e-6)))[:, None], yall)
        res['cal'][m] = {
            'auc_mean_folds': float(np.mean(list(per_auc.values()))),
            'auc_cluster_ci': cluster_boot(per_auc),
            'pr_auc_failure': float(average_precision_score(yall, rall)),
            'failure_base_rate': float(yall.mean()),
            'balanced_acc_at_0.5': float(
                balanced_accuracy_score(yall, (rall > 0.5).astype(int))),
            'brier': float(brier_score_loss(yall, rall)),
            'calibration_slope': float(cal.coef_[0][0]),
            'calibration_intercept': float(cal.intercept_[0]),
        }

        res['burden'][m] = {}
        for b in BUDGETS:
            precs, recs, fp100, worse = {}, {}, {}, 0
            for si, s in enumerate(subjects):
                if s not in per_auc:
                    continue
                r, y = risk[list(per_auc).index(s)], fail[list(per_auc).index(s)]
                k = max(1, int(round(b * len(r))))
                idx = np.argsort(-r)[:k]
                tp = y[idx].sum()
                precs[s] = float(tp / k)
                recs[s] = float(tp / max(1, y.sum()))
                fp100[s] = float((k - tp) / len(r) * 100)
                if precs[s] < y.mean():  # random triggering achieves base rate
                    worse += 1
            res['burden'][m][f'budget_{int(b*100)}pct'] = {
                'precision_mean': float(np.mean(list(precs.values()))),
                'precision_ci': cluster_boot(precs),
                'recall_mean': float(np.mean(list(recs.values()))),
                'false_prompts_per_100': float(np.mean(list(fp100.values()))),
                'participants_worse_than_baserate':
                    f"{worse}/{len(precs)}",
            }
        print(f"{m}: AUC(fail) {res['cal'][m]['auc_mean_folds']:.3f} "
              f"PR-AUC {res['cal'][m]['pr_auc_failure']:.3f} "
              f"(base {res['cal'][m]['failure_base_rate']:.3f}) "
              f"Brier {res['cal'][m]['brier']:.3f}", flush=True)

    # POWER: paired-design minimal detectable delta at 80% power, alpha=.05
    # observed paired-diff SDs from frozen per-fold arrays
    import itertools
    gate = json.load(open(RESULT_ROOT / "repro_gate" / "gate_report.json"))
    lr = np.array(gate['part_b']['logreg']['per_fold_qa_auc'])
    tmp = np.array(gate['part_a']['neurobelief_tempered']['both']['auc_per_fold'])
    sd_paired = float(np.std(lr - tmp, ddof=1))
    n = len(lr)
    # analytic: delta_min = (z_{1-a/2}+z_{power}) * sd / sqrt(n)
    delta_min = float((1.96 + 0.8416) * sd_paired / np.sqrt(n))
    # simulation check with Wilcoxon
    from scipy.stats import wilcoxon
    detect = []
    for delta in [delta_min * f for f in (0.5, 0.75, 1.0, 1.25, 1.5)]:
        hits = 0
        for _ in range(2000):
            d = RNG.normal(delta, sd_paired, n)
            try:
                hits += wilcoxon(d)[1] < 0.05
            except ValueError:
                pass
        detect.append({'delta': round(delta, 4), 'power_sim': hits / 2000})
    res['power'] = {'n_folds': n, 'sd_paired_diff_LR_vs_tempered': sd_paired,
                    'min_detectable_delta_80pct_analytic': round(delta_min, 4),
                    'wilcoxon_power_curve': detect}
    json.dump(res, open(OUT / "burden_results.json", 'w'), indent=2)
    print(f"power: min detectable paired dAUC ~ {delta_min:.3f} "
          f"-> {OUT/'burden_results.json'}", flush=True)


if __name__ == "__main__":
    main()
