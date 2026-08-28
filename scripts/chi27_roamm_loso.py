"""N-E7b: ROAMM page-level LOSO — the external multimodal replication.

Reads result/chi2027/roamm/roamm_page_features.csv (from chi27_roamm_assemble).
44-subject LOSO, LR + GB, feature sets:
  eeg128   per-channel theta+alpha (64x2)
  eeg3     mean_theta, mean_alpha, theta_alpha_ratio (compact)
  gaze9    the 9 gaze features
  both     eeg128 + gaze9
Positive event for AUC = page comprehension FAILURE? No — match ZuCo convention:
label = 1 if question answered correctly; AUC over 'correct'. Symmetric anyway.

Leakage companion (cross-dataset replication of RQ3):
  trivial arithmetic r between theta_alpha_ratio (input) and itself = 1 by
  construction (L0 analogue); LOSO 2-param linreg mean_theta/mean_alpha ->
  ratio target (L1 analogue). Reported alongside any learned workload-style
  probe — here we only report the trivial ceilings (no workload head exists).

Also: paired one-sample vs chance per model (Wilcoxon over 44 folds), Holm.
Output: result/chi2027/roamm/roamm_loso_results.json
RUN IN the ROAMM venv.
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
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, pearsonr
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

CSV = Path(f"{RESULTS_ROOT}/roamm/roamm_page_features.csv")
OUT = Path(f"{RESULTS_ROOT}/roamm/roamm_loso_results.json")

GAZE = ['n_fix', 'mean_fix_dur', 'mean_pupil', 'n_sacc', 'mean_sacc_amp',
        'mean_sacc_vpeak', 'n_blink', 'page_dur', 'fix_per_sec']


def loso(df, cols, make_model):
    subs = sorted(df['sub'].unique())
    fold_aucs, per_subj = [], {}
    for held in subs:
        tr, te = df[df['sub'] != held], df[df['sub'] == held]
        if te['label'].nunique() < 2 or len(te) < 3:
            continue
        sc = StandardScaler().fit(tr[cols])
        clf = make_model()
        clf.fit(sc.transform(tr[cols]), tr['label'])
        probs = clf.predict_proba(sc.transform(te[cols]))[:, 1]
        auc = float(roc_auc_score(te['label'], probs))
        fold_aucs.append(auc)
        per_subj[held] = auc
    return {'auc_mean': float(np.mean(fold_aucs)),
            'auc_std': float(np.std(fold_aucs)),
            'n_folds': len(fold_aucs),
            'per_fold': fold_aucs, 'per_subject': per_subj}


def one_sample_p(folds):
    try:
        return float(wilcoxon(np.array(folds) - 0.5)[1])
    except ValueError:
        return 1.0


def holm(pd_):
    ks = sorted(pd_, key=lambda k: pd_[k])
    m, prev, out = len(ks), 0.0, {}
    for i, k in enumerate(ks):
        adj = min(1.0, (m - i) * pd_[k])
        prev = max(prev, adj)
        out[k] = prev
    return out


def main():
    df = pd.read_csv(CSV)
    print(f"{len(df)} pages, {df['sub'].nunique()} subjects, "
          f"label mean {df['label'].mean():.3f}")
    eeg128 = [c for c in df.columns
              if c.startswith('theta_') or c.startswith('alpha_')]
    eeg3 = ['mean_theta', 'mean_alpha', 'theta_alpha_ratio']
    sets = {
        'gaze9_lr': (GAZE, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        'gaze9_gb': (GAZE, lambda: GradientBoostingClassifier(
            n_estimators=100, max_depth=3, random_state=42)),
        'eeg128_lr': (eeg128, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        'eeg3_lr': (eeg3, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        'both_lr': (eeg128 + GAZE, lambda: LogisticRegression(max_iter=1000,
                                                              C=1.0)),
        'both_gb': (eeg128 + GAZE, lambda: GradientBoostingClassifier(
            n_estimators=100, max_depth=3, random_state=42)),
    }
    res = {'n_pages': int(len(df)), 'n_subjects': int(df['sub'].nunique()),
           'label_mean': float(df['label'].mean()), 'models': {}}
    for name, (cols, mk) in sets.items():
        r = loso(df, cols, mk)
        r['p_vs_chance_raw'] = one_sample_p(r['per_fold'])
        res['models'][name] = r
        print(f"{name}: {r['auc_mean']:.4f} ± {r['auc_std']:.4f} "
              f"(n={r['n_folds']}, p_raw={r['p_vs_chance_raw']:.4f})",
              flush=True)
    hp = holm({k: v['p_vs_chance_raw'] for k, v in res['models'].items()})
    for k in res['models']:
        res['models'][k]['p_vs_chance_holm'] = hp[k]

    # leakage companion (trivial ceilings, cross-dataset RQ3 replication)
    subs = sorted(df['sub'].unique())
    lin_rs = []
    for held in subs:
        tr, te = df[df['sub'] != held], df[df['sub'] == held]
        m = LinearRegression().fit(tr[['mean_theta', 'mean_alpha']],
                                   tr['theta_alpha_ratio'])
        pred = m.predict(te[['mean_theta', 'mean_alpha']])
        if np.std(pred) > 1e-12 and np.std(te['theta_alpha_ratio']) > 1e-12:
            r = pearsonr(pred, te['theta_alpha_ratio'])[0]
            lin_rs.append(float(r) if np.isfinite(r) else 0.0)
    res['leakage_companion'] = {
        'L0_copy_r': 1.0,
        'L1_linreg2param_loso_r_mean': float(np.mean(lin_rs)),
        'note': 'trivial no-learning ceilings; replicates ZuCo RQ3 pattern '
                'cross-dataset (no workload head trained here)'}
    json.dump(res, open(OUT, 'w'), indent=2)
    print(f"-> {OUT}", flush=True)


if __name__ == "__main__":
    main()
