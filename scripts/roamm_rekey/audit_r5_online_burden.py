"""Intervention-burden analysis: matched-budget primary + threshold-transfer
secondary (audit-protocol revision, 2026-08-26).

PRIMARY — matched budget. For each held-out reader, every policy prompts on
exactly k = max(1, round(b * n_reader)) top-risk trials (deterministic seeded
tie-breaking), so all policies operate at identical achieved budgets and
every reader receives prompts (no denominator divergence). Reported per
policy: per-reader precision and coverage; PAIRED per-reader lifts
(policy minus content-only and policy minus reader base rate) with
reader-cluster bootstrap 95% CIs; coverage CIs; net benefit at cost ratios
1:1 / 3:1 / 10:1.

SECONDARY — threshold transfer. Thresholds are training-reader score
quantiles applied to the held-out reader; the achieved budget is an OUTCOME
(reported), not a controlled setting. Precision and its baseline are both
computed on the same population (readers with >=1 prompt), and eligibility
accounting is explicit: n_eligible, n_excluded_single_class,
n_excluded_few_labels, n_prompted.

Corpora: ROAMM (page) and ZuCo corrected (sentence). Failure = label 0.
Policies: content difficulty | gaze | gaze+difficulty.
Output: results/r5/online_burden.json (v2 schema:
{corpus: {matched: {...}, transfer: {...}}}).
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

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from audit_common import (CorrectedZuCoDataset, load_sentences, RESULT_ROOT)

OUT = RESULT_ROOT / "r5"
OUT.mkdir(parents=True, exist_ok=True)
BUDGETS = [0.05, 0.10, 0.20]
COSTS = ['1', '3', '10']
RNG = np.random.default_rng(42)
BOOT = np.random.default_rng(7)


def boot_ci(vals, n=10000):
    v = np.asarray(vals, dtype=float)
    if len(v) == 0:
        return [None, None]
    draws = [v[BOOT.integers(0, len(v), len(v))].mean() for _ in range(n)]
    return [float(np.percentile(draws, 2.5)), float(np.percentile(draws, 97.5))]


def policy_scores(df, gaze_cols, label_col, reader_col, item_col):
    """Held-out risk scores per policy + per-fold training-score pools."""
    readers = sorted(df[reader_col].unique())
    scores = {p: np.zeros(len(df)) for p in
              ['difficulty', 'gaze', 'gaze_plus_difficulty']}
    train_pools = {p: {} for p in scores}
    for held in readers:
        tr_m = (df[reader_col] != held).to_numpy()
        te_m = ~tr_m
        trd = df[tr_m]
        diff = trd.groupby(item_col)[label_col].mean()
        d_tr = trd[item_col].map(diff).to_numpy()
        d_te = df[te_m][item_col].map(diff).fillna(
            trd[label_col].mean()).to_numpy()
        sc = StandardScaler().fit(trd[gaze_cols])
        Xtr, Xte = sc.transform(trd[gaze_cols]), sc.transform(df[te_m][gaze_cols])
        y = trd[label_col].astype(int)
        for pol in scores:
            if pol == 'difficulty':
                s_tr, s_te = 1 - d_tr, 1 - d_te
            else:
                A_tr, A_te = (np.column_stack([Xtr, d_tr]),
                              np.column_stack([Xte, d_te])) \
                    if pol == 'gaze_plus_difficulty' else (Xtr, Xte)
                clf = LogisticRegression(max_iter=1000).fit(A_tr, y)
                s_tr = 1 - clf.predict_proba(A_tr)[:, 1]
                s_te = 1 - clf.predict_proba(A_te)[:, 1]
            scores[pol][te_m] = s_te
            train_pools[pol][held] = s_tr
    return readers, scores, train_pools


def matched_analysis(df, readers, scores, label_col, reader_col):
    fail = 1 - df[label_col].to_numpy().astype(int)
    rvec = df[reader_col].to_numpy()
    out = {}
    for b in BUDGETS:
        per = {p: {'prec': {}, 'cov': {}, 'base': {}} for p in scores}
        for held in readers:
            m = rvec == held
            f = fail[m]
            if len(set(f.tolist())) < 2 or len(f) < 4:
                continue
            k = max(1, int(round(b * len(f))))
            jitter = RNG.random(len(f)) * 1e-9  # deterministic tie-break
            for pol, s in scores.items():
                idx = np.argsort(-(s[m] + jitter))[:k]
                tp = int(f[idx].sum())
                per[pol]['prec'][held] = tp / k
                per[pol]['cov'][held] = tp / max(1, int(f.sum()))
                per[pol]['base'][held] = float(f.mean())
        blk = {}
        common = sorted(per['difficulty']['prec'])
        n_by_reader = {held: int((rvec == held).sum()) for held in common}
        for pol in scores:
            prec = np.array([per[pol]['prec'][r] for r in common])
            cov = np.array([per[pol]['cov'][r] for r in common])
            base = np.array([per[pol]['base'][r] for r in common])
            dvsb = prec - base
            dvsc = prec - np.array([per['difficulty']['prec'][r]
                                    for r in common])
            # net benefit per reader: tp - fp/cost at the matched k
            nb = {}
            for c in COSTS:
                vals = []
                for r in common:
                    k = max(1, int(round(b * n_by_reader[r])))
                    tp = per[pol]['prec'][r] * k
                    vals.append(tp - (k - tp) / float(c))
                nb[c] = {'mean': float(np.mean(vals)), 'ci': boot_ci(vals)}
            blk[pol] = {
                'n_readers': len(common),
                'precision_mean': float(prec.mean()),
                'precision_ci': boot_ci(prec),
                'coverage_mean': float(cov.mean()),
                'coverage_ci': boot_ci(cov),
                'lift_vs_base_mean': float(dvsb.mean()),
                'lift_vs_base_ci': boot_ci(dvsb),
                'lift_vs_content_mean': float(dvsc.mean()),
                'lift_vs_content_ci': boot_ci(dvsc),
                'net_benefit': nb,
                'per_reader_precision': {str(r): float(per[pol]['prec'][r])
                                         for r in common},
            }
        out[f'budget_{int(b*100)}'] = blk
    return out


def transfer_analysis(df, readers, scores, train_pools, label_col, reader_col):
    fail = 1 - df[label_col].to_numpy().astype(int)
    rvec = df[reader_col].to_numpy()
    out = {}
    for b in BUDGETS:
        blk = {}
        for pol, s in scores.items():
            rows, n_single, n_few = [], 0, 0
            for held in readers:
                m = rvec == held
                f = fail[m]
                if len(f) < 4:
                    n_few += 1
                    continue
                if len(set(f.tolist())) < 2:
                    n_single += 1
                    continue
                thr = np.quantile(train_pools[pol][held], 1 - b)
                prompt = s[m] > thr
                n_p = int(prompt.sum())
                tp = int((prompt & (f == 1)).sum())
                rows.append({'reader': held, 'n_p': n_p, 'tp': tp,
                             'n': len(f), 'base': float(f.mean())})
            prompted = [r for r in rows if r['n_p'] > 0]
            prec = np.array([r['tp'] / r['n_p'] for r in prompted])
            base_same = np.array([r['base'] for r in prompted])
            blk[pol] = {
                'n_eligible': len(rows) + n_single + n_few,
                'n_excluded_single_class': n_single,
                'n_excluded_few_labels': n_few,
                'n_prompted': len(prompted),
                'achieved_budget_mean': float(np.mean(
                    [r['n_p'] / r['n'] for r in rows])) if rows else None,
                'precision_mean_prompted': float(prec.mean())
                if len(prompted) else None,
                'precision_ci': boot_ci(prec) if len(prompted) else None,
                'base_rate_same_population': float(base_same.mean())
                if len(prompted) else None,
                'lift_vs_base_same_pop_mean': float((prec - base_same).mean())
                if len(prompted) else None,
                'lift_vs_base_same_pop_ci': boot_ci(prec - base_same)
                if len(prompted) else None,
            }
        out[f'budget_{int(b*100)}'] = blk
    return out


def run_corpus(df, gaze_cols, label_col, reader_col, item_col, tag):
    readers, scores, pools = policy_scores(df, gaze_cols, label_col,
                                           reader_col, item_col)
    matched = matched_analysis(df, readers, scores, label_col, reader_col)
    transfer = transfer_analysis(df, readers, scores, pools, label_col,
                                 reader_col)
    m10 = matched['budget_10']
    print(f"{tag} MATCHED @10%: "
          + " | ".join(f"{p} prec {m10[p]['precision_mean']:.3f} "
                       f"liftC {m10[p]['lift_vs_content_mean']:+.3f} "
                       f"CI{[round(x,3) for x in m10[p]['lift_vs_content_ci']]}"
                       for p in ['difficulty', 'gaze', 'gaze_plus_difficulty']),
          flush=True)
    return {'matched': matched, 'transfer': transfer}


def main():
    res = {'protocol': 'v2: matched-budget primary (per-reader top-k, seeded '
                       'ties) + threshold-transfer secondary (achieved budget '
                       'as outcome; same-population baselines)'}
    ro = pd.read_csv(RESULT_ROOT / "roamm/roamm_page_features.csv")
    ro['item'] = ro['run'].astype(str) + '_' + ro['page'].astype(str)
    gaze_cols = ['n_fix', 'mean_fix_dur', 'mean_pupil', 'n_sacc',
                 'mean_sacc_amp', 'mean_sacc_vpeak', 'n_blink', 'page_dur',
                 'fix_per_sec']
    res['roamm'] = run_corpus(ro, gaze_cols, 'label', 'sub', 'item', 'ROAMM')

    sents = load_sentences()
    ds = CorrectedZuCoDataset(
        sents, gaze_feat_dir=f'{DATA_ROOT}/raw/'
                             'zuco_data/features/features')
    rows = []
    for i in range(len(ds)):
        it = ds[i]
        if it['qa_correct'].item() < 0:
            continue
        s = ds.sentences[i]
        rows.append({'reader': s.subject_id, 'item': s.sentence_idx,
                     'label': int(it['qa_correct'].item()),
                     **{f'g{j}': float(v)
                        for j, v in enumerate(it['gaze_features'])}})
    zc = pd.DataFrame(rows)
    res['zuco'] = run_corpus(zc, [c for c in zc.columns if c.startswith('g')],
                             'label', 'reader', 'item', 'ZUCO')
    json.dump(res, open(OUT / "online_burden.json", 'w'), indent=1)
    print(f"-> {OUT/'online_burden.json'}", flush=True)


if __name__ == '__main__':
    main()
