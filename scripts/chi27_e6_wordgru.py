"""E6: word-level temporal probe (meta-review: "pooling discards temporal dynamics").

Question: does word-by-word reading-time structure predict comprehension where
sentence-level pooled features do not? Deliberately simple probe: GRU over
per-word gaze features -> mean-pool -> QA logit. Gaze-only (word-aligned EEG
exists in the mats too but is out of scope for the time-boxed probe; noted in
the paper's limitations).

Per-word features (7 + valid flag):
  FFD, GD, TRT, SFD, GPT (ms), nFixations, meanPupilSize
Skipped words (empty MATLAB refs) -> zeros with valid=0.

Stages (run individually):
  python chi27_e6_wordgru.py parse             # mats -> per-subject npz cache
  python chi27_e6_wordgru.py train <cuda:N>    # LOSO GRU, results json
Output: result/chi2027/e6_wordgru/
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
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
import torch
import torch.nn as nn
from pathlib import Path
from torch.utils.data import Dataset, DataLoader

from chi27_common import RESULT_ROOT

MAT_DIR = Path(f"{DATA_ROOT}/raw/zuco_raw/NR")
ANSWER_DIR = Path(f"{DATA_ROOT}/raw/zuco_raw/answers")
CACHE_DIR = Path(f"{DATA_ROOT}/processed/word_seq_cache")
OUT = RESULT_ROOT / "e6_wordgru_corrected"  # P0 fix: old e6_wordgru/ = invalid labels
WORD_FIELDS = ['FFD', 'GD', 'TRT', 'SFD', 'GPT', 'nFixations', 'meanPupilSize']
SEED = 42


# ---------------------------------------------------------------- parse stage
def parse_subject(mat_path):
    import h5py
    subj = mat_path.stem.replace("results", "").replace("_NR", "")
    f = h5py.File(mat_path, 'r')
    sd = f['sentenceData']
    n_sent = sd['word'].shape[0]
    seqs, lengths = [], []
    for si in range(n_sent):
        try:
            w = f[sd['word'][si, 0]]
            n_words = w['FFD'].shape[0]
        except Exception:
            seqs.append(np.zeros((1, 8), dtype=np.float32))
            lengths.append(0)
            continue
        feat = np.zeros((n_words, 8), dtype=np.float32)
        for wi in range(n_words):
            ok = False
            for fi, field in enumerate(WORD_FIELDS):
                if field not in w:
                    continue
                try:
                    v = np.array(f[w[field][wi, 0]]).flatten()
                    if v.size == 1 and np.isfinite(v[0]):
                        feat[wi, fi] = float(v[0])
                        ok = True
                except Exception:
                    pass
            feat[wi, 7] = 1.0 if ok else 0.0
        seqs.append(feat)
        lengths.append(n_words)
    np.savez_compressed(CACHE_DIR / f"{subj}_wordseq.npz",
                        seqs=np.array(seqs, dtype=object),
                        lengths=np.array(lengths), allow_pickle=True)
    print(f"{subj}: {n_sent} sentences parsed", flush=True)


def parse_all():
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    for mat in sorted(MAT_DIR.glob("results*_NR.mat")):
        parse_subject(mat)


# ---------------------------------------------------------------- train stage
class WordSeqDataset(Dataset):
    """QA-labeled sentences only.

    P0 FIX (2026-08-22): labels come from load_corrected_labels() — the
    Table-1-gated corrected labels. The cached qa_correct fields and the old
    720-label runs (e6_wordgru/) are INVALID."""

    def __init__(self, subjects):
        from chi27_common import load_corrected_labels
        label_map = {k: float(v) for k, v in load_corrected_labels().items()}
        self.items = []
        for subj in subjects:
            npz = np.load(CACHE_DIR / f"{subj}_wordseq.npz", allow_pickle=True)
            seqs = npz['seqs']
            for sent_idx in range(len(seqs)):
                key = (subj, sent_idx)
                if key in label_map:
                    self.items.append((seqs[sent_idx].astype(np.float32),
                                       label_map[key], subj))

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        seq, y, subj = self.items[i]
        return torch.from_numpy(seq), torch.tensor(y), subj


def collate(batch):
    seqs, ys, subjs = zip(*batch)
    lens = [s.shape[0] for s in seqs]
    mx = max(lens)
    padded = torch.zeros(len(seqs), mx, 8)
    for i, s in enumerate(seqs):
        padded[i, :s.shape[0]] = s
    return padded, torch.tensor(lens), torch.stack(ys), subjs


class WordGRU(nn.Module):
    def __init__(self, in_dim=8, hidden=64):
        super().__init__()
        self.norm = nn.BatchNorm1d(in_dim)
        self.gru = nn.GRU(in_dim, hidden, batch_first=True)
        self.head = nn.Linear(hidden, 1)

    def forward(self, x, lens):
        b, t, d = x.shape
        x = self.norm(x.reshape(-1, d)).reshape(b, t, d)
        out, _ = self.gru(x)
        mask = (torch.arange(t, device=x.device)[None, :]
                < lens[:, None].to(x.device)).float().unsqueeze(-1)
        pooled = (out * mask).sum(1) / mask.sum(1).clamp(min=1)
        return self.head(pooled).squeeze(-1)


def train_loso(device, seed=SEED):
    from sklearn.metrics import roc_auc_score
    torch.manual_seed(seed)
    np.random.seed(seed)
    subjects = sorted(p.stem.replace("_wordseq", "")
                      for p in CACHE_DIR.glob("*_wordseq.npz"))
    dev = torch.device(device)
    fold_aucs, per_subj = [], {}
    for held_out in subjects:
        torch.manual_seed(seed)
        train_subj = [s for s in subjects if s != held_out]
        tr = WordSeqDataset(train_subj)
        te = WordSeqDataset([held_out])
        if len(te) < 3:
            fold_aucs.append(0.5); per_subj[held_out] = 0.5
            continue
        tr_loader = DataLoader(tr, batch_size=32, shuffle=True, collate_fn=collate)
        te_loader = DataLoader(te, batch_size=64, collate_fn=collate)
        model = WordGRU().to(dev)
        opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-5)
        lossf = nn.BCEWithLogitsLoss()
        for epoch in range(30):
            model.train()
            for x, lens, y, _ in tr_loader:
                opt.zero_grad()
                loss = lossf(model(x.to(dev), lens), y.to(dev))
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
        model.eval()
        logits, labels = [], []
        with torch.no_grad():
            for x, lens, y, _ in te_loader:
                logits.append(model(x.to(dev), lens).cpu())
                labels.append(y)
        logits = torch.cat(logits).numpy()
        labels = torch.cat(labels).numpy()
        auc = 0.5
        if len(set(labels.tolist())) > 1:
            auc = float(roc_auc_score(labels, logits))
        fold_aucs.append(auc); per_subj[held_out] = auc
        print(f"  fold {held_out}: n_test={len(te)} auc={auc:.3f}", flush=True)
    res = {'qa_auc_mean': float(np.mean(fold_aucs)),
           'qa_auc_std': float(np.std(fold_aucs)),
           'per_fold_qa_auc': fold_aucs, 'per_subject': per_subj,
           'n_folds': len(fold_aucs), 'model': 'WordGRU(gaze,8dim,h64)',
           'seed': seed, 'epochs': 30}
    OUT.mkdir(parents=True, exist_ok=True)
    fname = "e6_results.json" if seed == SEED else f"e6_results_seed{seed}.json"
    json.dump(res, open(OUT / fname, 'w'), indent=2)
    print(f"WordGRU LOSO: {res['qa_auc_mean']:.4f} ± {res['qa_auc_std']:.4f} "
          f"-> {OUT/'e6_results.json'}", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == 'parse':
        parse_all()
    else:
        train_loso(sys.argv[2] if len(sys.argv) > 2 else 'cuda:0',
                   int(sys.argv[3]) if len(sys.argv) > 3 else SEED)
