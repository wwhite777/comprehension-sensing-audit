"""E1: circularity strong test (ratio-dimension removal ablation).

Retrain one neural model with the 105 theta/alpha-ratio dims REMOVED from the
input (210-dim EEG). The workload target (mean theta/alpha ratio) is unchanged.
Then run the unified deterministic eval (both / eeg_only / gaze_only).

Prediction under the circularity hypothesis: EEG-only workload r (0.81–0.95 with
315-dim input) collapses when the input no longer contains the target-defining
feature. We report whatever the data shows.

Usage: python chi27_e1_circularity_strong.py <tempered|vanilla|masked_mlp> <cuda:N>
One model per invocation (per-item runs).
Output: result/chi2027/e1_noratio/<model>/ (checkpoints, folds, unified eval)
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
from pathlib import Path
from torch.utils.data import DataLoader

from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline
from neurobelief.training.trainer import TrainConfig, run_loso

from chi27_common import (load_sentences, NoRatioDataset, GAZE_FEAT_DIR,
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
    name = sys.argv[1]
    device = sys.argv[2] if len(sys.argv) > 2 else 'cuda:0'
    cls, extra = MODELS[name]
    out = RESULT_ROOT / "e1_noratio" / name
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = NoRatioDataset(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    assert dataset[0]['eeg_features'].shape[0] == NO_RATIO_DIM
    # verify the subclass survives splitting (the historical bug class)
    tr0, te0, _ = next(iter(dataset.get_loso_splits()))
    assert tr0[0]['eeg_features'].shape[0] == NO_RATIO_DIM, "split reverted to 315!"

    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device)
    kwargs = dict(eeg_input_dim=NO_RATIO_DIM, gaze_input_dim=GAZE_DIM,
                  latent_dim=64, **extra)
    print(f"E1 training {name} (210-dim EEG) on {device}", flush=True)
    run_loso(cls, kwargs, dataset, cfg, save_dir=out)

    # unified deterministic eval on the fresh checkpoints
    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    unified = {c: {'auc': [], 'wl_r': []} for c in ['both', 'eeg_only', 'gaze_only']}
    for subj in subjects:
        ckpt = out / f"model_{subj}.pt"
        model = cls(**kwargs)
        model.load_state_dict(torch.load(ckpt, map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = NoRatioDataset(sents, include_subjects=[subj],
                            gaze_feat_dir=GAZE_FEAT_DIR)
        loader = DataLoader(te, batch_size=64, num_workers=0)
        for c in unified:
            auc, r = eval_fold_unified(model, loader, dev, c)
            unified[c]['auc'].append(auc)
            unified[c]['wl_r'].append(r)
    summary = {c: {'auc_mean': float(np.mean(v['auc'])),
                   'auc_std': float(np.std(v['auc'])),
                   'wl_r_mean': float(np.mean(v['wl_r'])),
                   'auc_per_fold': v['auc'], 'wl_r_per_fold': v['wl_r']}
               for c, v in unified.items()}
    # frozen 315-dim references for the paper table
    ref = json.load(open(f"{RESULTS_ROOT}/v5_corrected/unified_eval.json"))
    refname = {'tempered': 'neurobelief_tempered', 'vanilla': 'neurobelief_vanilla',
               'masked_mlp': 'masked_mlp'}[name]
    summary['reference_315dim'] = {c: {'auc_mean': ref[refname][c]['mean'],
                                       'wl_r_mean': ref[refname][c]['wl_mean']}
                                   for c in ['both', 'eeg_only', 'gaze_only']}
    json.dump(summary, open(out / "e1_unified_eval.json", 'w'), indent=2)
    for c in ['both', 'eeg_only', 'gaze_only']:
        print(f"  {c}: AUC {summary[c]['auc_mean']:.4f} "
              f"wl_r {summary[c]['wl_r_mean']:.4f} "
              f"(315-dim ref: AUC {summary['reference_315dim'][c]['auc_mean']:.4f} "
              f"wl_r {summary['reference_315dim'][c]['wl_r_mean']:.4f})", flush=True)
    print(f"-> {out/'e1_unified_eval.json'}", flush=True)


if __name__ == "__main__":
    main()
