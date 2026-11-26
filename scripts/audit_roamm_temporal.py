"""S2: ROAMM fixation-sequence temporal probe (cross-dataset temporal claim).

Per page: fixation-ordered sequence of [duration, pupil, x-advance, y-advance,
inter-fixation gap] -> 1-layer GRU -> page comprehension label (is_correct
from the validated metadata mapping). 44-subject LOSO, CPU.

Stages (RUN IN the ROAMM venv for extract; train uses main venv):
  python audit_roamm_temporal.py extract     # pickles -> per-subject npz
  python audit_roamm_temporal.py train       # LOSO GRU -> results json
Extraction is resumable per subject; skips subjects with missing pickles.
Output: results/roamm/roamm_fixseq_cache/*.npz, roamm_temporal_results.json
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

import ast
import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROAMM = Path(f"{DATA_ROOT}/raw/roamm")
SYNCED = ROAMM / "synced"
META = ROAMM / "reading_metadata.csv"
OUT = Path(f"{RESULTS_ROOT}/roamm")
CACHE = OUT / "roamm_fixseq_cache"
SEED = 42
F = 5  # features per fixation


def load_labels():
    import csv
    labels = {}
    for row in csv.DictReader(open(META)):
        s = row['is_correct'].strip()
        try:
            v = ast.literal_eval(s.replace(' ', ','))
        except (ValueError, SyntaxError):
            v = [int(float(x)) for x in s.strip('[]').split()]
        labels[(row['sub_id'], int(row['run']))] = [int(x) for x in np.atleast_1d(v)]
    return labels


def fix_events(df):
    """Deduplicated fixation events with (tStart, dur, pupil, x, y)."""
    import pandas as pd
    evs = []
    for eye in ['L', 'R']:
        ts = f'fix_{eye}_tStart'
        if ts not in df.columns:
            continue
        cols = [ts, f'fix_{eye}_duration', f'fix_{eye}_pupilAvg',
                f'fix_{eye}_xAvg', f'fix_{eye}_yAvg']
        cols = [c for c in cols if c in df.columns]
        sub = df[df['is_fix'] == True][cols].dropna(subset=[ts])  # noqa: E712
        sub = sub.drop_duplicates(subset=[ts])
        for _, r in sub.iterrows():
            evs.append((float(r[ts]),
                        float(r.get(f'fix_{eye}_duration', 0) or 0),
                        float(r.get(f'fix_{eye}_pupilAvg', 0) or 0),
                        float(r.get(f'fix_{eye}_xAvg', 0) or 0),
                        float(r.get(f'fix_{eye}_yAvg', 0) or 0)))
    evs.sort(key=lambda e: e[0])
    return evs


def extract():
    CACHE.mkdir(parents=True, exist_ok=True)
    labels = load_labels()
    for subdir in sorted(SYNCED.iterdir()):
        if not subdir.is_dir():
            continue
        sub = 's' + subdir.name.split('-')[1]
        dest = CACHE / f"{sub}.npz"
        if dest.exists():
            continue
        pkls = sorted(subdir.glob('*.pkl'))
        if len(pkls) < 5:
            print(f"{sub}: only {len(pkls)} pickles — skip for now", flush=True)
            continue
        seqs, labs, pages = [], [], []
        ok = True
        for pklf in pkls:
            run = int(pklf.stem.split('run-')[1].split('_')[0])
            key = (sub, run)
            if key not in labels:
                continue
            try:
                with open(pklf, 'rb') as f:
                    df = pickle.load(f)
            except Exception as e:
                print(f"  LOAD FAIL {pklf.name}: {e}", flush=True)
                ok = False
                break
            corr = labels[key]
            for p in sorted(df['page_num'].dropna().unique()):
                p = int(p)
                if p >= len(corr):
                    continue
                evs = fix_events(df[df['page_num'] == p])
                if len(evs) < 5:
                    continue
                arr = np.zeros((len(evs), F), dtype=np.float32)
                prev_t = evs[0][0]
                prev_x, prev_y = evs[0][3], evs[0][4]
                for i, (t, dur, pup, x, y) in enumerate(evs):
                    arr[i] = [dur, pup, x - prev_x, y - prev_y,
                              max(0.0, t - prev_t)]
                    prev_t, prev_x, prev_y = t, x, y
                seqs.append(arr)
                labs.append(float(corr[p]))
                pages.append(f"r{run}p{p}")
        if ok and seqs:
            np.savez_compressed(dest, seqs=np.array(seqs, dtype=object),
                                labels=np.array(labs),
                                pages=np.array(pages), allow_pickle=True)
            print(f"{sub}: {len(seqs)} pages cached", flush=True)
    print("EXTRACT DONE", flush=True)


def train():
    import torch
    import torch.nn as nn
    from scipy.stats import wilcoxon
    from sklearn.metrics import roc_auc_score

    files = sorted(CACHE.glob('s*.npz'))
    data = {}
    for f in files:
        d = np.load(f, allow_pickle=True)
        data[f.stem] = (d['seqs'], d['labels'])
    subs = sorted(data)
    print(f"{len(subs)} subjects, "
          f"{sum(len(v[1]) for v in data.values())} pages", flush=True)
    torch.manual_seed(SEED)
    np.random.seed(SEED)

    class GRU(nn.Module):
        def __init__(self):
            super().__init__()
            self.gru = nn.GRU(F, 64, batch_first=True)
            self.head = nn.Linear(64, 1)

        def forward(self, x, lens):
            out, _ = self.gru(x)
            t = x.shape[1]
            mask = (torch.arange(t)[None, :] < lens[:, None]).float().unsqueeze(-1)
            return self.head((out * mask).sum(1) / mask.sum(1).clamp(min=1)
                             ).squeeze(-1)

    def batches(items, bs=32, shuffle=True):
        idx = list(range(len(items)))
        if shuffle:
            np.random.shuffle(idx)
        for i in range(0, len(idx), bs):
            ch = [items[j] for j in idx[i:i + bs]]
            lens = [c[0].shape[0] for c in ch]
            mx = min(max(lens), 800)
            x = torch.zeros(len(ch), mx, F)
            for k, (s, _) in enumerate(ch):
                s = s[:mx]
                x[k, :s.shape[0]] = torch.from_numpy(s)
            yield x, torch.tensor([min(l, mx) for l in lens]), \
                torch.tensor([c[1] for c in ch], dtype=torch.float32)

    fold_aucs, per_subj = [], {}
    for held in subs:
        torch.manual_seed(SEED)
        tr = [(s, y) for k in subs if k != held
              for s, y in zip(*data[k])]
        te = list(zip(*data[held]))
        te_labels = data[held][1]
        if len(set(te_labels.tolist())) < 2 or len(te) < 4:
            continue
        cat = np.concatenate([s for s, _ in tr[:3000]])
        mu = torch.from_numpy(cat.mean(0))
        sd = torch.from_numpy(cat.std(0) + 1e-6)
        model = GRU()
        opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-5)
        lossf = nn.BCEWithLogitsLoss()
        for epoch in range(6):
            model.train()
            for x, lens, y in batches(tr):
                x = (x - mu) / sd
                opt.zero_grad()
                loss = lossf(model(x, lens), y)
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
        model.eval()
        probs, ys = [], []
        with torch.no_grad():
            for x, lens, y in batches(te, shuffle=False):
                x = (x - mu) / sd
                probs.append(torch.sigmoid(model(x, lens)))
                ys.append(y)
        auc = float(roc_auc_score(torch.cat(ys).numpy(),
                                  torch.cat(probs).numpy()))
        fold_aucs.append(auc)
        per_subj[held] = auc
        print(f"  {held}: auc={auc:.3f}", flush=True)

    aucs = np.array(fold_aucs)
    res = json.load(open(OUT / "roamm_loso_results.json"))
    res['temporal_gru'] = {
        'auc_mean': float(aucs.mean()), 'auc_std': float(aucs.std()),
        'n_folds': int(len(aucs)),
        'frac_above_chance': float((aucs > 0.5).mean()),
        'p_vs_chance': float(wilcoxon(aucs - 0.5)[1]),
        'per_subject': per_subj, 'epochs': 6, 'seed': SEED,
        'features': 'fix duration, pupil, dx, dy, inter-fixation gap',
    }
    json.dump(res, open(OUT / "roamm_loso_results.json", 'w'), indent=2)
    print(f"ROAMM temporal GRU: {aucs.mean():.4f} ± {aucs.std():.4f} "
          f"(p={res['temporal_gru']['p_vs_chance']:.2e})", flush=True)


if __name__ == '__main__':
    {'extract': extract, 'train': train}[sys.argv[1]]()
