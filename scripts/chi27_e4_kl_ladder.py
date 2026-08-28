"""E4: KL isolation ladder on tempered NeuroBelief (one-factor KL-weight study).

One factor at a time: identical architecture/data/config, only the KL weight
changes. Variants:
  kl0      lambda_kl = 0.0   ("removing KL")
  kl01     lambda_kl = 0.1   ("varying the KL weight")
  klanneal lambda_kl ramped 0 -> 1 over the first 10 epochs
The lambda_kl = 1.0 reference is the frozen main run (result/v5_corrected).

Early-stopping note for the annealed variant: validation loss is computed at
FIXED lambda_kl = 1.0 so epoch-to-epoch comparisons use one objective; only the
training gradient uses the ramp.

Usage: python chi27_e4_kl_ladder.py <kl0|kl01|klanneal> <cuda:N>
Output: result/chi2027/e4_kl_ladder/<variant>/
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

import copy
import json
import numpy as np
import torch
from pathlib import Path
from torch.utils.data import DataLoader

from neurobelief.data.zuco_loader import ZuCoDataset
from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.training.trainer import Trainer, TrainConfig

from chi27_common import (load_sentences, GAZE_FEAT_DIR, RESULT_ROOT,
                          deterministic, eval_fold_unified)

EEG_DIM, GAZE_DIM = 315, 9
ANNEAL_EPOCHS = 10


class KLAnnealTrainer(Trainer):
    """lambda_kl = min(1, epoch/ANNEAL_EPOCHS) for training; eval at 1.0."""

    def train_epoch(self, loader):
        e = getattr(self, '_epoch_counter', 0)
        self.cfg.lambda_kl = min(1.0, e / ANNEAL_EPOCHS)
        self._epoch_counter = e + 1
        return super().train_epoch(loader)

    def evaluate(self, loader):
        saved = self.cfg.lambda_kl
        self.cfg.lambda_kl = 1.0
        try:
            return super().evaluate(loader)
        finally:
            self.cfg.lambda_kl = saved


class VanillaPoENeuroBelief(NeuroBelief):
    """Fixed unit expert weights (beta -> 1.0), matching the frozen vanilla runs."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with torch.no_grad():
            self.poe.beta_logits.fill_(10.0)
        self.poe.beta_logits.requires_grad = False


VARIANTS = {
    'kl0': (Trainer, 0.0, NeuroBelief),
    'kl01': (Trainer, 0.1, NeuroBelief),
    'klanneal': (KLAnnealTrainer, 0.0, NeuroBelief),  # start of the ramp
    # R3v: completes the temper x KL 2x2 (vanilla+KL=.482, tempered+KL=.462,
    # tempered+noKL=.484 already exist)
    'vanilla_kl0': (Trainer, 0.0, VanillaPoENeuroBelief),
}


def run_loso_with_trainer(trainer_cls, model_kwargs, dataset, cfg, save_dir,
                          model_cls=NeuroBelief):
    """run_loso clone with pluggable Trainer/model classes (upstream hard-codes them)."""
    save_dir = Path(save_dir)
    save_dir.mkdir(parents=True, exist_ok=True)
    all_results = []
    for train_ds, test_ds, held_out in dataset.get_loso_splits():
        n_train = int(len(train_ds) * 0.9)
        n_val = len(train_ds) - n_train
        train_sub, val_sub = torch.utils.data.random_split(
            train_ds, [n_train, n_val],
            generator=torch.Generator().manual_seed(cfg.seed))
        train_loader = DataLoader(train_sub, batch_size=cfg.batch_size,
                                  shuffle=True, num_workers=0)
        val_loader = DataLoader(val_sub, batch_size=cfg.batch_size, num_workers=0)
        test_loader = DataLoader(test_ds, batch_size=cfg.batch_size, num_workers=0)
        model = model_cls(**model_kwargs)
        trainer = trainer_cls(model, copy.deepcopy(cfg))
        trainer.train(train_loader, val_loader)
        m = trainer.evaluate(test_loader)
        m['subject'] = held_out
        all_results.append(m)
        print(f"  fold {held_out}: qa_auc={m['qa_auc']:.3f}", flush=True)
        json.dump(m, open(save_dir / f"fold_{held_out}.json", 'w'), indent=2)
        torch.save(model.state_dict(), save_dir / f"model_{held_out}.pt")
    agg = {f"{k}_mean": float(np.mean([r[k] for r in all_results]))
           for k in ['qa_auc', 'qa_acc', 'workload_corr']}
    agg['n_folds'] = len(all_results)
    json.dump(agg, open(save_dir / "loso_summary.json", 'w'), indent=2)
    return agg


def main():
    variant = sys.argv[1]
    device = sys.argv[2] if len(sys.argv) > 2 else 'cuda:0'
    trainer_cls, lam, model_cls = VARIANTS[variant]
    out = RESULT_ROOT / "e4_kl_ladder" / variant
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = ZuCoDataset(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device,
                      lambda_kl=lam)
    kwargs = dict(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM, latent_dim=64)
    print(f"E4 variant={variant} trainer={trainer_cls.__name__} "
          f"model={model_cls.__name__} lambda_kl={lam} on {device}", flush=True)
    run_loso_with_trainer(trainer_cls, kwargs, dataset, cfg, out,
                          model_cls=model_cls)

    # unified deterministic eval
    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    unified = {c: {'auc': [], 'wl_r': []} for c in ['both', 'eeg_only', 'gaze_only']}
    for subj in subjects:
        model = model_cls(**kwargs)
        model.load_state_dict(torch.load(out / f"model_{subj}.pt",
                                         map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = ZuCoDataset(sents, include_subjects=[subj], gaze_feat_dir=GAZE_FEAT_DIR)
        loader = DataLoader(te, batch_size=64, num_workers=0)
        for c in unified:
            auc, r = eval_fold_unified(model, loader, dev, c)
            unified[c]['auc'].append(auc)
            unified[c]['wl_r'].append(r)
    summary = {c: {'auc_mean': float(np.mean(v['auc'])),
                   'auc_std': float(np.std(v['auc'])),
                   'wl_r_mean': float(np.mean(v['wl_r'])),
                   'auc_per_fold': v['auc']} for c, v in unified.items()}
    ref = json.load(open(f"{RESULTS_ROOT}/v5_corrected/unified_eval.json"))
    summary['reference_kl1'] = {c: ref['neurobelief_tempered'][c]['mean']
                                for c in ['both', 'eeg_only', 'gaze_only']}
    json.dump(summary, open(out / "e4_unified_eval.json", 'w'), indent=2)
    print(f"{variant}: both AUC {summary['both']['auc_mean']:.4f} "
          f"(kl=1 ref {summary['reference_kl1']['both']:.4f}) "
          f"-> {out/'e4_unified_eval.json'}", flush=True)


if __name__ == "__main__":
    main()
