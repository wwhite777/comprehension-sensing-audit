"""E5: loss-weight sensitivity spot-check on tempered NeuroBelief.

Grid over lambda_qa x lambda_label(workload) in {0.1, 1, 10}^2, KL fixed at 1.
The (1, 1) cell is the frozen main run — not retrained.
Question: is the negative result an artifact of loss weighting? Report the AUC
surface; any cell rescuing AUC would qualify the conclusion (and be reported).

Usage: python chi27_e5_loss_weights.py <qa> <wl> <cuda:N>   # one cell per run
Output: result/chi2027/e5_loss_weights/qa<qa>_wl<wl>/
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
sys.path.insert(0, f'{REPO_ROOT}/src')
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
import torch
from torch.utils.data import DataLoader

from neurobelief.data.zuco_loader import ZuCoDataset
from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.training.trainer import TrainConfig, run_loso

from chi27_common import (load_sentences, GAZE_FEAT_DIR, RESULT_ROOT,
                          deterministic, eval_fold_unified)

EEG_DIM, GAZE_DIM = 315, 9


def main():
    lam_qa, lam_wl = float(sys.argv[1]), float(sys.argv[2])
    device = sys.argv[3] if len(sys.argv) > 3 else 'cuda:0'
    tag = f"qa{lam_qa:g}_wl{lam_wl:g}"
    out = RESULT_ROOT / "e5_loss_weights" / tag
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = ZuCoDataset(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device,
                      lambda_qa=lam_qa, lambda_label=lam_wl)
    kwargs = dict(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM, latent_dim=64)
    print(f"E5 cell {tag} on {device}", flush=True)
    run_loso(NeuroBelief, kwargs, dataset, cfg, save_dir=out)

    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    aucs = []
    for subj in subjects:
        model = NeuroBelief(**kwargs)
        model.load_state_dict(torch.load(out / f"model_{subj}.pt",
                                         map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = ZuCoDataset(sents, include_subjects=[subj], gaze_feat_dir=GAZE_FEAT_DIR)
        auc, _ = eval_fold_unified(model, DataLoader(te, batch_size=64), dev, 'both')
        aucs.append(auc)
    summary = {'lambda_qa': lam_qa, 'lambda_wl': lam_wl,
               'auc_mean': float(np.mean(aucs)), 'auc_std': float(np.std(aucs)),
               'auc_per_fold': aucs}
    json.dump(summary, open(out / "e5_unified_eval.json", 'w'), indent=2)
    print(f"{tag}: AUC {summary['auc_mean']:.4f} -> {out/'e5_unified_eval.json'}",
          flush=True)


if __name__ == "__main__":
    main()
