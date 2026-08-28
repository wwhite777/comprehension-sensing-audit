"""E2: gaze-only LR/GB baselines (9-dim input) — completes the modality matrix.

Practitioner question: does the cheap, webcam-deployable modality alone match
EEG+gaze fusion? Output: result/chi2027/e2_gaze_only/e2_results.json
(also re-lists the frozen EEG-only / EEG+gaze reference numbers for the table).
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
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier

from chi27_common import (load_sentences, sklearn_loso, feat_gaze,
                          paired_wilcoxon_holm, RESULT_ROOT)

OUT = RESULT_ROOT / "e2_gaze_only"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    sents = load_sentences()
    res = {}
    res['logreg_gaze_only'] = sklearn_loso(
        sents, lambda: LogisticRegression(max_iter=1000, C=1.0), feat_gaze)
    print(f"LR gaze-only:  {res['logreg_gaze_only']['qa_auc_mean']:.4f} "
          f"± {res['logreg_gaze_only']['qa_auc_std']:.4f}", flush=True)
    res['gb_gaze_only'] = sklearn_loso(
        sents, lambda: GradientBoostingClassifier(n_estimators=100, max_depth=3,
                                                  random_state=42), feat_gaze)
    print(f"GB gaze-only:  {res['gb_gaze_only']['qa_auc_mean']:.4f} "
          f"± {res['gb_gaze_only']['qa_auc_std']:.4f}", flush=True)

    # paired tests vs the frozen full-feature runs (same folds, same order)
    v5 = json.load(open(f"{RESULTS_ROOT}/v5_corrected/v5_corrected_results.json"))
    folds = {
        'logreg_eeg_gaze': v5['logreg']['per_fold_qa_auc'],
        'logreg_eeg_only': v5['logreg_eeg_only']['per_fold_qa_auc'],
        'logreg_gaze_only': res['logreg_gaze_only']['per_fold_qa_auc'],
    }
    res['tests_vs_logreg_eeg_gaze'] = paired_wilcoxon_holm(folds, 'logreg_eeg_gaze')
    json.dump(res, open(OUT / "e2_results.json", 'w'), indent=2)
    print(f"-> {OUT/'e2_results.json'}", flush=True)


if __name__ == "__main__":
    main()
