"""Fit the ZuCo workload probes with full EEG inputs or with the ratios removed.

Both fits use the original workload target and the original joint-training
answer extraction. Evaluation uses held-out, EEG-only within-reader correlation.

Usage: python audit_e1_circularity_strong.py tempered cpu [--full]"""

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

import argparse
import sys
sys.path.insert(0, f'{REPO_ROOT}/src')
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
import torch
from torch.utils.data import DataLoader

from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline
from neurobelief.training.trainer import TrainConfig, run_loso

from neurobelief.data.zuco_loader import ZuCoDataset
from audit_common import (load_sentences, NoRatioDataset, GAZE_FEAT_DIR,
                          RESULT_ROOT, NO_RATIO_DIM, deterministic,
                          eval_fold_unified)

GAZE_DIM = 9


class VanillaPoENeuroBelief(NeuroBelief):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with torch.no_grad():
            self.poe.beta_logits.fill_(10.0)
        self.poe.beta_logits.requires_grad = False


MODELS = {
    'tempered': (NeuroBelief, {}),
    'vanilla': (VanillaPoENeuroBelief, {}),
    'masked_mlp': (MaskedMLPBaseline, {}),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=MODELS)
    parser.add_argument("device", nargs="?", default="cpu")
    parser.add_argument("--full", action="store_true", help="include the original ratio features")
    args = parser.parse_args()
    name, device = args.model, args.device
    cls, extra = MODELS[name]
    dataset_class = ZuCoDataset if args.full else NoRatioDataset
    n_features = 315 if args.full else NO_RATIO_DIM
    out = RESULT_ROOT / ("full_workload" if args.full else "e1_noratio") / name
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = dataset_class(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    assert dataset[0]['eeg_features'].shape[0] == n_features
    # verify the subclass survives splitting (the historical bug class)
    tr0, te0, _ = next(iter(dataset.get_loso_splits()))
    assert tr0[0]['eeg_features'].shape[0] == n_features, "unexpected EEG feature dimension after splitting"

    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device)
    kwargs = dict(eeg_input_dim=n_features, gaze_input_dim=GAZE_DIM,
                  latent_dim=64, **extra)
    print(f"Training {name} ({n_features}-dim EEG) on {device}", flush=True)
    run_loso(cls, kwargs, dataset, cfg, save_dir=out)

    # unified deterministic eval on the fresh checkpoints
    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    correlations = []
    for subj in subjects:
        model = cls(**kwargs)
        model.load_state_dict(torch.load(out / f"model_{subj}.pt", map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = dataset_class(sents, include_subjects=[subj], gaze_feat_dir=GAZE_FEAT_DIR)
        loader = DataLoader(te, batch_size=64, num_workers=0)
        _, r = eval_fold_unified(model, loader, dev, "eeg_only")
        correlations.append(r)
    result = {"wl_r_mean": float(np.mean(correlations)), "wl_r_per_fold": correlations}
    (out / "workload.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
