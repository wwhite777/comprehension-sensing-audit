"""S1: OneStop 360-participant gaze replication (pooled + temporal).

Data: OneStop Ordinary Reading IA report (lacclab, OSF 2prdq/zn9sq, v1.0.3;
CC-checked at download; 1.1M word rows). One comprehension question per
paragraph trial; label = is_correct (constant within trial).

Protocol (subject-independent, mirrors the paper's disciplines):
  - participant-grouped 10-fold CV (360-fold LOSO adds nothing but cost);
  - per-PARTICIPANT AUC computed from held-out predictions -> 360 paired
    units for one-sample inference + cluster bootstrap;
  - pooled features per trial (9 gaze aggregates, no linguistic features);
  - temporal probe: word-ordered sequence (7 dims) -> 1-layer GRU (CPU).

Stages:  python chi27_onestop.py assemble
         python chi27_onestop.py pooled
         python chi27_onestop.py temporal
Outputs: result/chi2027/onestop/{onestop_trials.parquet, onestop_seqs.npz,
         onestop_results.json}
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
import sys
from pathlib import Path

import numpy as np
import pandas as pd

RAW = Path(f"{DATA_ROOT}/raw/onestop/ia_Paragraph_ordinary.csv")
OUT = Path(f"{RESULTS_ROOT}/onestop")
OUT.mkdir(parents=True, exist_ok=True)
SEED = 42

USECOLS = ['participant_id', 'TRIAL_INDEX', 'article_id', 'paragraph_id',
           'difficulty_level', 'IA_ID', 'IA_FIRST_FIXATION_DURATION',
           'IA_FIRST_RUN_DWELL_TIME', 'IA_DWELL_TIME',
           'IA_REGRESSION_PATH_DURATION', 'IA_REGRESSION_OUT',
           'IA_SKIP', 'IA_FIXATION_COUNT', 'IA_AVERAGE_FIX_PUPIL_SIZE',
           'PARAGRAPH_RT', 'is_correct']
NUM = ['IA_FIRST_FIXATION_DURATION', 'IA_FIRST_RUN_DWELL_TIME',
       'IA_DWELL_TIME', 'IA_REGRESSION_PATH_DURATION',
       'IA_AVERAGE_FIX_PUPIL_SIZE']


def assemble():
    df = pd.read_csv(RAW, usecols=USECOLS, low_memory=False)
    print(f"{len(df)} word rows, {df['participant_id'].nunique()} participants",
          flush=True)
    for c in NUM + ['IA_REGRESSION_OUT', 'IA_SKIP', 'IA_FIXATION_COUNT',
                    'PARAGRAPH_RT', 'IA_ID']:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    df['is_correct'] = df['is_correct'].astype(str).str.lower().isin(
        ['true', '1', '1.0'])

    g = df.groupby(['participant_id', 'TRIAL_INDEX'], sort=False)
    trials = g.agg(
        label=('is_correct', 'first'),
        n_words=('IA_ID', 'count'),
        mean_ffd=('IA_FIRST_FIXATION_DURATION', 'mean'),
        mean_gd=('IA_FIRST_RUN_DWELL_TIME', 'mean'),
        mean_trt=('IA_DWELL_TIME', 'mean'),
        mean_gopast=('IA_REGRESSION_PATH_DURATION', 'mean'),
        skip_rate=('IA_SKIP', 'mean'),
        reg_out_rate=('IA_REGRESSION_OUT', 'mean'),
        fix_per_word=('IA_FIXATION_COUNT', 'mean'),
        mean_pupil=('IA_AVERAGE_FIX_PUPIL_SIZE', 'mean'),
        paragraph_rt=('PARAGRAPH_RT', 'first'),
    ).reset_index()
    trials['words_per_sec'] = trials['n_words'] / (
        trials['paragraph_rt'].clip(lower=1) / 1000.0)
    trials = trials.fillna(0.0)
    trials.to_parquet(OUT / "onestop_trials.parquet")
    print(f"{len(trials)} trials, label mean {trials['label'].mean():.3f} "
          f"-> onestop_trials.parquet", flush=True)

    # word-ordered sequences for the temporal probe
    seq_cols = ['IA_FIRST_FIXATION_DURATION', 'IA_FIRST_RUN_DWELL_TIME',
                'IA_DWELL_TIME', 'IA_REGRESSION_PATH_DURATION', 'IA_SKIP',
                'IA_REGRESSION_OUT', 'IA_AVERAGE_FIX_PUPIL_SIZE']
    df = df.sort_values(['participant_id', 'TRIAL_INDEX', 'IA_ID'])
    seqs, labels, parts = [], [], []
    for (pid, tid), grp in df.groupby(['participant_id', 'TRIAL_INDEX'],
                                      sort=False):
        arr = grp[seq_cols].to_numpy(dtype=np.float32)
        arr = np.nan_to_num(arr, nan=0.0)
        seqs.append(arr)
        labels.append(float(grp['is_correct'].iloc[0]))
        parts.append(pid)
    np.savez_compressed(OUT / "onestop_seqs.npz",
                        seqs=np.array(seqs, dtype=object),
                        labels=np.array(labels),
                        participants=np.array(parts), allow_pickle=True)
    print(f"{len(seqs)} sequences -> onestop_seqs.npz", flush=True)


FEATS = ['n_words', 'mean_ffd', 'mean_gd', 'mean_trt', 'mean_gopast',
         'skip_rate', 'reg_out_rate', 'fix_per_word', 'mean_pupil',
         'words_per_sec']


def grouped_predictions(trials, make_model):
    """10-fold grouped CV; returns held-out probabilities aligned to trials."""
    from sklearn.model_selection import GroupKFold
    from sklearn.preprocessing import StandardScaler
    probs = np.zeros(len(trials))
    gkf = GroupKFold(n_splits=10)
    X = trials[FEATS].to_numpy()
    y = trials['label'].to_numpy().astype(int)
    groups = trials['participant_id'].to_numpy()
    for tr_idx, te_idx in gkf.split(X, y, groups):
        sc = StandardScaler().fit(X[tr_idx])
        clf = make_model()
        clf.fit(sc.transform(X[tr_idx]), y[tr_idx])
        probs[te_idx] = clf.predict_proba(sc.transform(X[te_idx]))[:, 1]
    return probs


def per_participant_stats(trials, probs):
    from sklearn.metrics import roc_auc_score
    from scipy.stats import wilcoxon
    aucs = []
    for pid, grp in trials.assign(p=probs).groupby('participant_id'):
        if grp['label'].nunique() < 2 or len(grp) < 4:
            continue
        aucs.append(float(roc_auc_score(grp['label'].astype(int), grp['p'])))
    aucs = np.array(aucs)
    rng = np.random.default_rng(SEED)
    boots = [aucs[rng.integers(0, len(aucs), len(aucs))].mean()
             for _ in range(10000)]
    return {
        'overall_auc': float(__import__('sklearn.metrics', fromlist=['m'])
                             .roc_auc_score(trials['label'].astype(int), probs)),
        'per_participant_auc_mean': float(aucs.mean()),
        'per_participant_auc_std': float(aucs.std()),
        'n_participants_scored': int(len(aucs)),
        'frac_participants_above_chance': float((aucs > 0.5).mean()),
        'ci95_cluster': [float(np.percentile(boots, 2.5)),
                         float(np.percentile(boots, 97.5))],
        'p_vs_chance': float(wilcoxon(aucs - 0.5)[1]),
    }


def pooled():
    from sklearn.ensemble import GradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    trials = pd.read_parquet(OUT / "onestop_trials.parquet")
    res = json.load(open(OUT / "onestop_results.json")) \
        if (OUT / "onestop_results.json").exists() else {}
    res['n_trials'] = int(len(trials))
    res['n_participants'] = int(trials['participant_id'].nunique())
    res['label_mean'] = float(trials['label'].mean())
    for name, mk in [
            ('pooled_lr', lambda: LogisticRegression(max_iter=1000, C=1.0)),
            ('pooled_gb', lambda: GradientBoostingClassifier(
                n_estimators=100, max_depth=3, random_state=SEED))]:
        probs = grouped_predictions(trials, mk)
        res[name] = per_participant_stats(trials, probs)
        print(name, json.dumps(res[name], indent=1), flush=True)
    json.dump(res, open(OUT / "onestop_results.json", 'w'), indent=2)


def temporal():
    import torch
    import torch.nn as nn
    from sklearn.metrics import roc_auc_score
    from scipy.stats import wilcoxon
    n_epochs = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    d = np.load(OUT / "onestop_seqs.npz", allow_pickle=True)
    seqs, labels, parts = d['seqs'], d['labels'], d['participants']
    # z-normalize features globally on TRAIN folds only (per fold below)
    uniq = np.array(sorted(set(parts)))
    rng = np.random.default_rng(SEED)
    rng.shuffle(uniq)
    folds = np.array_split(uniq, 10)
    torch.manual_seed(SEED)

    class GRU(nn.Module):
        def __init__(self, in_dim=7, hidden=64):
            super().__init__()
            self.gru = nn.GRU(in_dim, hidden, batch_first=True)
            self.head = nn.Linear(hidden, 1)

        def forward(self, x, lens):
            out, _ = self.gru(x)
            t = x.shape[1]
            mask = (torch.arange(t)[None, :] < lens[:, None]).float().unsqueeze(-1)
            pooled = (out * mask).sum(1) / mask.sum(1).clamp(min=1)
            return self.head(pooled).squeeze(-1)

    def make_batches(idx, bs=64, shuffle=True):
        idx = list(idx)
        if shuffle:
            rng.shuffle(idx)
        for i in range(0, len(idx), bs):
            chunk = idx[i:i + bs]
            lens = [seqs[j].shape[0] for j in chunk]
            mx = max(lens)
            x = torch.zeros(len(chunk), mx, 7)
            for k, j in enumerate(chunk):
                x[k, :seqs[j].shape[0]] = torch.from_numpy(seqs[j])
            yield x, torch.tensor(lens), torch.tensor(
                labels[chunk], dtype=torch.float32), chunk

    all_probs = np.zeros(len(labels))
    for fi, test_parts in enumerate(folds):
        te_mask = np.isin(parts, test_parts)
        tr_idx = np.where(~te_mask)[0]
        te_idx = np.where(te_mask)[0]
        # per-fold feature scaling from train only
        cat = np.concatenate([seqs[j] for j in tr_idx[:2000]])
        mu, sd = cat.mean(0), cat.std(0) + 1e-6
        sseqs = seqs  # scaled on the fly below
        model = GRU()
        opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-5)
        lossf = nn.BCEWithLogitsLoss()
        for epoch in range(n_epochs):
            model.train()
            for x, lens, y, _ in make_batches(tr_idx):
                x = (x - torch.from_numpy(mu)) / torch.from_numpy(sd)
                opt.zero_grad()
                loss = lossf(model(x, lens), y)
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
        model.eval()
        with torch.no_grad():
            for x, lens, y, chunk in make_batches(te_idx, shuffle=False):
                x = (x - torch.from_numpy(mu)) / torch.from_numpy(sd)
                all_probs[chunk] = torch.sigmoid(model(x, lens)).numpy()
        print(f"fold {fi + 1}/10 done", flush=True)

    aucs, per_pid = [], {}
    for pid in sorted(set(parts)):
        m = parts == pid
        if len(set(labels[m])) < 2 or m.sum() < 4:
            continue
        a = float(roc_auc_score(labels[m], all_probs[m]))
        aucs.append(a)
        per_pid[str(pid)] = a
    aucs = np.array(aucs)
    brng = np.random.default_rng(SEED)  # ONE rng — a per-draw rng makes
    boots = [aucs[brng.integers(0, len(aucs), len(aucs))].mean()  # all draws
             for _ in range(10000)]                               # identical
    res = json.load(open(OUT / "onestop_results.json"))
    res['temporal_gru'] = {
        'overall_auc': float(roc_auc_score(labels, all_probs)),
        'per_participant_auc_mean': float(aucs.mean()),
        'per_participant_auc_std': float(aucs.std()),
        'n_participants_scored': int(len(aucs)),
        'frac_participants_above_chance': float((aucs > 0.5).mean()),
        'ci95_cluster': [float(np.percentile(boots, 2.5)),
                         float(np.percentile(boots, 97.5))],
        'p_vs_chance': float(wilcoxon(aucs - 0.5)[1]),
        'epochs': n_epochs, 'seed': SEED, 'per_participant': per_pid,
    }
    json.dump(res, open(OUT / "onestop_results.json", 'w'), indent=2)
    print(json.dumps(res['temporal_gru'], indent=1), flush=True)


if __name__ == '__main__':
    {'assemble': assemble, 'pooled': pooled, 'temporal': temporal}[sys.argv[1]]()
