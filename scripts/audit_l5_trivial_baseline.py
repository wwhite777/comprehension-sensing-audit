"""L5: trivial no-learning baselines for the workload target (gt ladder).

How much "workload decoding" requires zero learned cognition? For each feature
regime, predict the target with plain arithmetic or a 2-parameter linear fit:

  L0 (315-dim input): w_hat = mean over the 105 ratio dims (direct copy)
  L1 (210-dim input): w_hat = mean_c( theta_c / alpha_c ) from theta,alpha dims
  L3 (channels 0-52): w_hat likewise from input channels only; target from
       channels 53-104 (cross-channel redundancy ceiling, no learning)

Also 2-param linear regression mean(theta),mean(alpha) -> w, fit per LOSO fold.
Zero GPU. Output: results/l5_trivial/l5_results.json
"""

# --- repository-relative paths -------------------------------------------
# Override either with an environment variable, e.g.
#   REPO_ROOT=/path/to/repo DATA_ROOT=/mnt/corpora python scripts/<this>.py
import os as _os
from pathlib import Path as _Path

REPO_ROOT = _os.environ.get("REPO_ROOT", str(_Path(__file__).resolve().parents[1]))
DATA_ROOT = _os.environ.get("DATA_ROOT", f"{REPO_ROOT}/data")
RESULTS_ROOT = _os.environ.get("RESULTS_ROOT", f"{REPO_ROOT}/results")
FIGURES_ROOT = f"{REPO_ROOT}/figures"
SCRIPTS_ROOT = f"{REPO_ROOT}/scripts"
# -------------------------------------------------------------------------

import sys
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression

from audit_common import load_sentences, RESULT_ROOT

sys.path.insert(0, f'{REPO_ROOT}/src')
from neurobelief.data.zuco_loader import _ensure_feature_vector

OUT = RESULT_ROOT / "l5_trivial"
OUT.mkdir(parents=True, exist_ok=True)
EPS = 1e-10


def per_sentence_arrays(sents):
    theta = np.stack([np.nan_to_num(_ensure_feature_vector(s.mean_theta, 105))
                      for s in sents])
    alpha = np.stack([np.nan_to_num(_ensure_feature_vector(s.mean_alpha, 105))
                      for s in sents])
    alpha_c = np.where(np.abs(alpha) < EPS, EPS, alpha)
    ratio = np.nan_to_num(theta / alpha_c, nan=0.0, posinf=0.0, neginf=0.0)
    subj = np.array([s.subject_id for s in sents])
    return theta, alpha, ratio, subj


def safe_r(a, b):
    if np.std(a) < 1e-12 or np.std(b) < 1e-12:
        return 0.0
    r = pearsonr(a, b)[0]
    return float(r) if np.isfinite(r) else 0.0


def main():
    sents = load_sentences()
    theta, alpha, ratio, subj = per_sentence_arrays(sents)
    target_all = ratio.mean(axis=1)              # L0/L1 target (all channels)
    target_l3 = ratio[:, 53:105].mean(axis=1)    # L3 target (channels 53-104)

    res = {'n_sentences': len(sents)}

    # Arithmetic (no fitting at all) — global r
    res['arith'] = {
        'L0_copy': safe_r(ratio.mean(axis=1), target_all),          # = 1 by construction
        'L1_from_theta_alpha': safe_r(
            (theta / np.where(np.abs(alpha) < EPS, EPS, alpha)).mean(axis=1),
            target_all),
        'L3_cross_channel': safe_r(ratio[:, 0:53].mean(axis=1), target_l3),
    }

    # 2-param linear regression, honest LOSO
    def loso_linreg(X, y):
        rs = []
        for held in np.unique(subj):
            tr, te = subj != held, subj == held
            m = LinearRegression().fit(X[tr], y[tr])
            rs.append(safe_r(m.predict(X[te]), y[te]))
        return {'r_mean': float(np.mean(rs)), 'r_per_fold': rs}

    res['linreg_2param'] = {
        'L1_meantheta_meanalpha_to_target': loso_linreg(
            np.stack([theta.mean(axis=1), alpha.mean(axis=1)], axis=1),
            target_all),
        'L3_inputch_to_disjoint_target': loso_linreg(
            np.stack([theta[:, 0:53].mean(axis=1),
                      alpha[:, 0:53].mean(axis=1)], axis=1), target_l3),
    }

    json.dump(res, open(OUT / "l5_results.json", 'w'), indent=2)
    print(json.dumps(res, indent=2), flush=True)
    print(f"-> {OUT/'l5_results.json'}", flush=True)


if __name__ == "__main__":
    main()
