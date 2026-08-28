"""L3: channel-disjoint leakage test (gt ladder; cl-v2 factor B).

Input = theta/alpha/ratio of channels 0-52 (159-dim); workload target = mean
theta/alpha ratio over channels 53-104 ONLY. Zero feature overlap with the
target's channels: removes direct AND functional leakage. The resulting
EEG-only workload r is the honest "physiological generalization" number.

Usage: python chi27_l3_channel_disjoint.py <tempered|masked_mlp> <cuda:N>
Output: result/chi2027/l3_channel_disjoint/<model>/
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

from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline
from neurobelief.training.trainer import TrainConfig, run_loso

from chi27_common import (load_sentences, ChannelDisjointDataset, L3_DIM,
                          GAZE_FEAT_DIR, RESULT_ROOT, deterministic,
                          eval_fold_unified)

GAZE_DIM = 9
MODELS = {'tempered': NeuroBelief, 'masked_mlp': MaskedMLPBaseline}


def main():
    name = sys.argv[1]
    device = sys.argv[2] if len(sys.argv) > 2 else 'cuda:0'
    cls = MODELS[name]
    out = RESULT_ROOT / "l3_channel_disjoint" / name
    out.mkdir(parents=True, exist_ok=True)

    sents = load_sentences()
    dataset = ChannelDisjointDataset(sents, gaze_feat_dir=GAZE_FEAT_DIR)
    assert dataset[0]['eeg_features'].shape[0] == L3_DIM
    tr0, _, _ = next(iter(dataset.get_loso_splits()))
    assert tr0[0]['eeg_features'].shape[0] == L3_DIM, "split reverted!"

    cfg = TrainConfig(epochs=50, batch_size=32, patience=10, warmup_steps=100,
                      lr=3e-4, modality_dropout=0.3, device=device)
    kwargs = dict(eeg_input_dim=L3_DIM, gaze_input_dim=GAZE_DIM, latent_dim=64)
    print(f"L3 training {name} (159-dim input, disjoint target) on {device}",
          flush=True)
    run_loso(cls, kwargs, dataset, cfg, save_dir=out)

    dev = torch.device(device)
    subjects = sorted(set(s.subject_id for s in sents))
    unified = {c: {'auc': [], 'wl_r': []} for c in ['both', 'eeg_only']}
    for subj in subjects:
        model = cls(**kwargs)
        model.load_state_dict(torch.load(out / f"model_{subj}.pt",
                                         map_location=dev, weights_only=True))
        model = deterministic(model.to(dev).eval())
        te = ChannelDisjointDataset(sents, include_subjects=[subj],
                                    gaze_feat_dir=GAZE_FEAT_DIR)
        loader = DataLoader(te, batch_size=64, num_workers=0)
        for c in unified:
            auc, r = eval_fold_unified(model, loader, dev, c)
            unified[c]['auc'].append(auc)
            unified[c]['wl_r'].append(r)
    summary = {c: {'auc_mean': float(np.mean(v['auc'])),
                   'wl_r_mean': float(np.mean(v['wl_r'])),
                   'auc_per_fold': v['auc'], 'wl_r_per_fold': v['wl_r']}
               for c, v in unified.items()}
    summary['design'] = {'input_channels': '0-52', 'target_channels': '53-104',
                         'input_dim': L3_DIM}
    json.dump(summary, open(out / "l3_unified_eval.json", 'w'), indent=2)
    for c in unified:
        print(f"  {c}: AUC {summary[c]['auc_mean']:.4f} "
              f"wl_r {summary[c]['wl_r_mean']:.4f}", flush=True)
    print(f"-> {out/'l3_unified_eval.json'}", flush=True)


if __name__ == "__main__":
    main()
