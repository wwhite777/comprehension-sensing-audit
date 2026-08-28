"""Mechanism ladder R1: QA-only deterministic MLP (no multitask, no VAE).

Isolates "neural net + sparse labels" from everything else. Encoder matches the
Masked MLP trunk (326 -> 128 -> 128 -> 64, GELU, dropout 0.1) + QA head; BCE on
the 720 QA-labeled sentences ONLY. Ladder position: LR (0.525) vs R1 vs
Masked MLP multitask (0.472).
  R1 ~= LR      -> nets fine; multitask objective competition is the next drop.
  R1 << LR      -> sparse-label neural optimization is itself the problem.

Usage: python chi27_r1_qaonly_mlp.py <cuda:N>
Output: result/chi2027/r1_qaonly/r1_results.json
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
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.metrics import roc_auc_score

from chi27_common import load_sentences, GAZE_FEAT_DIR, RESULT_ROOT
from neurobelief.data.zuco_loader import ZuCoDataset

OUT = RESULT_ROOT / "r1_qaonly"
SEED = 42


class QAOnlyMLP(nn.Module):
    def __init__(self, in_dim=326):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, 128), nn.GELU(), nn.Dropout(0.1),
            nn.Linear(128, 128), nn.GELU(), nn.Dropout(0.1),
            nn.Linear(128, 64), nn.GELU(),
            nn.Linear(64, 1))

    def forward(self, x):
        return self.net(x).squeeze(-1)


def fold_tensors(ds):
    X, y = [], []
    for i in range(len(ds)):
        it = ds[i]
        q = it['qa_correct'].item()
        if q < 0:
            continue
        X.append(torch.cat([it['eeg_features'], it['gaze_features'],
                            it['eeg_mask'].float().view(-1)
                            if 'eeg_mask' in it else torch.ones(1),
                            it['gaze_available'].float().view(-1)]))
        y.append(q)
    return torch.stack(X), torch.tensor(y)


def main():
    device = sys.argv[1] if len(sys.argv) > 1 else 'cuda:0'
    dev = torch.device(device)
    OUT.mkdir(parents=True, exist_ok=True)
    sents = load_sentences()
    subjects = sorted(set(s.subject_id for s in sents))
    fold_aucs, per_subj = [], {}
    for held in subjects:
        torch.manual_seed(SEED)
        np.random.seed(SEED)
        tr_ds = ZuCoDataset(sents, exclude_subjects=[held],
                            gaze_feat_dir=GAZE_FEAT_DIR)
        te_ds = ZuCoDataset(sents, include_subjects=[held],
                            gaze_feat_dir=GAZE_FEAT_DIR)
        Xtr, ytr = fold_tensors(tr_ds)
        Xte, yte = fold_tensors(te_ds)
        if len(yte) < 3 or len(set(yte.tolist())) < 2:
            fold_aucs.append(0.5); per_subj[held] = 0.5
            continue
        mu, sd = Xtr.mean(0, keepdim=True), Xtr.std(0, keepdim=True).clamp(min=1e-6)
        Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
        model = QAOnlyMLP(Xtr.shape[1]).to(dev)
        opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-5)
        lossf = nn.BCEWithLogitsLoss()
        loader = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True)
        for epoch in range(50):
            model.train()
            for xb, yb in loader:
                opt.zero_grad()
                loss = lossf(model(xb.to(dev)), yb.to(dev))
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
        model.eval()
        with torch.no_grad():
            probs = torch.sigmoid(model(Xte.to(dev))).cpu().numpy()
        auc = float(roc_auc_score(yte.numpy(), probs))
        fold_aucs.append(auc); per_subj[held] = auc
        print(f"  fold {held}: n={len(yte)} auc={auc:.3f}", flush=True)
    res = {'qa_auc_mean': float(np.mean(fold_aucs)),
           'qa_auc_std': float(np.std(fold_aucs)),
           'per_fold_qa_auc': fold_aucs, 'per_subject': per_subj,
           'model': 'QAOnlyMLP(326->128->128->64, BCE only)',
           'trained_on': 'QA-labeled sentences only', 'epochs': 50,
           'seed': SEED}
    json.dump(res, open(OUT / "r1_results.json", 'w'), indent=2)
    print(f"R1 QA-only MLP: {res['qa_auc_mean']:.4f} ± {res['qa_auc_std']:.4f} "
          f"-> {OUT/'r1_results.json'}", flush=True)


if __name__ == "__main__":
    main()
