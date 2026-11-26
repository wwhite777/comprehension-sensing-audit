"""R1b: neural configs on CORRECTED labels, one config+seed per invocation.

Configs: tempered | vanilla | masked_mlp | tempered_kl0 | vanilla_kl0 |
         tempered_kl01 | tempered_klanneal
Usage: python audit_r1_neural.py <config> <seed> <device>
Training protocol identical to the frozen runs (epochs 50, batch 32, patience
10, warmup 100, lr 3e-4, modality dropout .3); only labels + seed differ.
Deterministic unified eval ('both'). Output:
results/r1/neural/<config>_seed<seed>/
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

import copy
import json
import sys
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader

sys.path.insert(0, f'{REPO_ROOT}/src')
sys.path.insert(0, f'{SCRIPTS_ROOT}')

from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline
from neurobelief.training.trainer import Trainer, TrainConfig

from audit_common import (CorrectedZuCoDataset, load_sentences, GAZE_FEAT_DIR,
                          RESULT_ROOT, deterministic, eval_fold_unified)
from audit_e4_kl_ladder import KLAnnealTrainer, VanillaPoENeuroBelief

EEG_DIM, GAZE_DIM = 315, 9

CONFIGS = {
    'tempered':          (NeuroBelief, Trainer, 1.0),
    'vanilla':           (VanillaPoENeuroBelief, Trainer, 1.0),
    'masked_mlp':        (MaskedMLPBaseline, Trainer, 1.0),
    'tempered_kl0':      (NeuroBelief, Trainer, 0.0),
    'vanilla_kl0':       (VanillaPoENeuroBelief, Trainer, 0.0),
    'tempered_kl01':     (NeuroBelief, Trainer, 0.1),
    'tempered_klanneal': (NeuroBelief, KLAnnealTrainer, 0.0),
}


def main():
    config, seed = sys.argv[1], int(sys.argv[2])
    device = sys.argv[3] if len(sys.argv) > 3 else 'cuda:0'
    cls, trainer_cls, lam = CONFIGS[config]
    out = RESULT_ROOT / "r1" / "neural" / f"{config}_seed{seed}"
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = CorrectedZuCoDataset(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device,
                      lambda_kl=lam, seed=seed)
    kwargs = dict(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM, latent_dim=64)
    print(f"R1 {config} seed {seed} on {device}", flush=True)

    for train_ds, test_ds, held_out in dataset.get_loso_splits():
        if (out / f"model_{held_out}.pt").exists():
            continue
        n_train = int(len(train_ds) * 0.9)
        train_sub, val_sub = torch.utils.data.random_split(
            train_ds, [n_train, len(train_ds) - n_train],
            generator=torch.Generator().manual_seed(seed))
        model = cls(**kwargs)
        trainer = trainer_cls(model, copy.deepcopy(cfg))
        trainer.train(DataLoader(train_sub, batch_size=32, shuffle=True),
                      DataLoader(val_sub, batch_size=32))
        m = trainer.evaluate(DataLoader(test_ds, batch_size=32))
        m['subject'] = held_out
        json.dump(m, open(out / f"fold_{held_out}.json", 'w'), indent=2)
        torch.save(model.state_dict(), out / f"model_{held_out}.pt")
        print(f"  fold {held_out}: qa_auc={m['qa_auc']:.3f}", flush=True)

    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    aucs = []
    for subj in subjects:
        model = cls(**kwargs)
        model.load_state_dict(torch.load(out / f"model_{subj}.pt",
                                         map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = CorrectedZuCoDataset(sents, include_subjects=[subj],
                                  gaze_feat_dir=GAZE_FEAT_DIR)
        auc, _ = eval_fold_unified(model, DataLoader(te, batch_size=64), dev,
                                   'both')
        aucs.append(auc)
    summary = {'config': config, 'seed': seed,
               'auc_mean': float(np.mean(aucs)), 'auc_std': float(np.std(aucs)),
               'auc_per_fold': aucs}
    json.dump(summary, open(out / "unified_eval.json", 'w'), indent=2)
    print(f"{config} seed {seed}: {summary['auc_mean']:.4f} "
          f"-> {out/'unified_eval.json'}", flush=True)


if __name__ == '__main__':
    main()
