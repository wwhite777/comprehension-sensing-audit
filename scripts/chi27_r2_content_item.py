"""R2: content/item-difficulty baselines + unseen-item contracts.

The audit question: is apparent "sensing" just item-difficulty
ranking? With ZuCo now fully negative, this matters most for the surviving
positives (ROAMM, OneStop), where items are shared across readers.

Analyses (all CPU):
  ZUCO   item inventory (46 questions × 18 readers, corrected labels);
         baseline: training-readers' per-item error rate → held-out reader
         (LOSO); plus sentence-length baseline.
  ROAMM  per-page difficulty baseline (other readers' page error rate),
         44-fold LOSO; paired comparison gaze-model vs difficulty baseline
         (does gaze add anything beyond item difficulty?).
  ONESTOP paragraph-difficulty baseline under reader-grouped CV; AND the
         gaze LR under ITEM-GROUPED (unseen-paragraph) CV — the strongest
         generalization contract for the one solid signal.
Output: result/chi2027/r2/r2_results.json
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
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

from chi27_common import load_corrected_labels, load_sentences, RESULT_ROOT

OUT = RESULT_ROOT / "r2"
OUT.mkdir(parents=True, exist_ok=True)
GAZE = ['n_words', 'mean_ffd', 'mean_gd', 'mean_trt', 'mean_gopast',
        'skip_rate', 'reg_out_rate', 'fix_per_word', 'mean_pupil',
        'words_per_sec']


def wilcox_p(folds, mu=0.5):
    try:
        return float(wilcoxon(np.array(folds) - mu)[1])
    except ValueError:
        return 1.0


def zuco():
    labels = load_corrected_labels()
    sents = {(s.subject_id, s.sentence_idx): s for s in load_sentences()}
    df = pd.DataFrame([
        {'reader': subj, 'item': gi, 'y': v,
         'n_words': sents[(subj, gi)].n_words if (subj, gi) in sents else 0}
        for (subj, gi), v in labels.items()])
    inv = df.groupby('item')['y'].agg(['mean', 'count'])
    res = {'n_items': int(df['item'].nunique()),
           'n_readers': int(df['reader'].nunique()),
           'item_difficulty_spread': {
               'min': float(inv['mean'].min()), 'max': float(inv['mean'].max()),
               'sd': float(inv['mean'].std())}}
    # item-difficulty baseline, reader-LOSO
    aucs_diff, aucs_len = [], []
    for held in sorted(df['reader'].unique()):
        tr, te = df[df['reader'] != held], df[df['reader'] == held]
        if te['y'].nunique() < 2:
            continue
        diff = tr.groupby('item')['y'].mean()
        p = te['item'].map(diff).fillna(tr['y'].mean())
        aucs_diff.append(float(roc_auc_score(te['y'], p)))
        aucs_len.append(float(roc_auc_score(te['y'], -te['n_words'])))
    res['item_difficulty_baseline'] = {
        'auc_mean': float(np.mean(aucs_diff)), 'auc_sd': float(np.std(aucs_diff)),
        'p_vs_chance': wilcox_p(aucs_diff), 'per_fold': aucs_diff}
    res['sentence_length_baseline'] = {
        'auc_mean': float(np.mean(aucs_len)), 'p_vs_chance': wilcox_p(aucs_len),
        'per_fold': aucs_len}
    print(f"ZUCO items={res['n_items']} diff-baseline "
          f"{res['item_difficulty_baseline']['auc_mean']:.4f} "
          f"(p={res['item_difficulty_baseline']['p_vs_chance']:.4f}) "
          f"len {res['sentence_length_baseline']['auc_mean']:.4f}", flush=True)
    return res


def roamm():
    df = pd.read_csv(RESULT_ROOT / "roamm/roamm_page_features.csv")
    df['item'] = df['run'].astype(str) + '_' + df['page'].astype(str)
    gaze_cols = ['n_fix', 'mean_fix_dur', 'mean_pupil', 'n_sacc',
                 'mean_sacc_amp', 'mean_sacc_vpeak', 'n_blink', 'page_dur',
                 'fix_per_sec']
    aucs_diff, aucs_gaze, aucs_comb = [], [], []
    for held in sorted(df['sub'].unique()):
        tr, te = df[df['sub'] != held], df[df['sub'] == held]
        if te['label'].nunique() < 2 or len(te) < 4:
            continue
        diff = tr.groupby('item')['label'].mean()
        p_diff = te['item'].map(diff).fillna(tr['label'].mean())
        aucs_diff.append(float(roc_auc_score(te['label'], p_diff)))
        sc = StandardScaler().fit(tr[gaze_cols])
        clf = LogisticRegression(max_iter=1000).fit(
            sc.transform(tr[gaze_cols]), tr['label'])
        p_gaze = clf.predict_proba(sc.transform(te[gaze_cols]))[:, 1]
        aucs_gaze.append(float(roc_auc_score(te['label'], p_gaze)))
        Xtr = np.column_stack([sc.transform(tr[gaze_cols]),
                               tr['item'].map(diff).fillna(tr['label'].mean())])
        Xte = np.column_stack([sc.transform(te[gaze_cols]), p_diff])
        clf2 = LogisticRegression(max_iter=1000).fit(Xtr, tr['label'])
        aucs_comb.append(float(roc_auc_score(
            te['label'], clf2.predict_proba(Xte)[:, 1])))
    d = np.array(aucs_gaze) - np.array(aucs_diff)
    inc = np.array(aucs_comb) - np.array(aucs_diff)
    res = {
        'difficulty_baseline': {'auc_mean': float(np.mean(aucs_diff)),
                                'p_vs_chance': wilcox_p(aucs_diff),
                                'per_fold': aucs_diff},
        'gaze_lr': {'auc_mean': float(np.mean(aucs_gaze)),
                    'p_vs_chance': wilcox_p(aucs_gaze),
                    'per_fold': aucs_gaze},
        'gaze_vs_difficulty': {'delta_mean': float(d.mean()),
                               'p_paired': wilcox_p(aucs_gaze
                                                    if False else d + 0.5)},
        'gaze_plus_difficulty_vs_difficulty': {
            'delta_mean': float(inc.mean()),
            'p_paired': wilcox_p(inc + 0.5),
            'per_fold_delta': inc.tolist()},
        'gaze_minus_difficulty_per_fold': d.tolist(),
        'n_folds': len(aucs_diff)}
    print(f"ROAMM diff {res['difficulty_baseline']['auc_mean']:.4f} "
          f"(p={res['difficulty_baseline']['p_vs_chance']:.2e}) | gaze "
          f"{res['gaze_lr']['auc_mean']:.4f} | gaze-diff Δ={d.mean():+.4f} "
          f"(p={res['gaze_vs_difficulty']['p_paired']:.4f}) | "
          f"incremental Δ={inc.mean():+.4f} "
          f"(p={res['gaze_plus_difficulty_vs_difficulty']['p_paired']:.4f})",
          flush=True)
    return res


def onestop():
    tr_df = pd.read_parquet(RESULT_ROOT / "onestop/onestop_trials.parquet")
    # rebuild item id from the raw IA report is expensive; TRIAL_INDEX is not
    # an item id. Use (article/paragraph) via the ia report's usecols quickly:
    ia = pd.read_csv(
        f'{DATA_ROOT}/raw/onestop/ia_Paragraph_ordinary.csv',
        usecols=['participant_id', 'TRIAL_INDEX', 'article_id', 'paragraph_id'],
        low_memory=False).drop_duplicates()
    ia['item'] = ia['article_id'].astype(str) + '_' + ia['paragraph_id'].astype(str)
    df = tr_df.merge(ia, left_on=['participant_id', 'TRIAL_INDEX'],
                     right_on=['participant_id', 'TRIAL_INDEX'], how='left')
    print(f"ONESTOP items: {df['item'].nunique()} unique paragraphs, "
          f"{len(df)} trials", flush=True)

    res = {'n_items': int(df['item'].nunique())}
    # (a) difficulty baseline under reader-grouped 10-fold
    gkf = GroupKFold(n_splits=10)
    X = df[GAZE].to_numpy()
    y = df['label'].to_numpy().astype(int)
    readers = df['participant_id'].to_numpy()
    items = df['item'].to_numpy()
    p_diff = np.zeros(len(df))
    p_gaze = np.zeros(len(df))
    for tr_i, te_i in gkf.split(X, y, readers):
        trd = pd.DataFrame({'item': items[tr_i], 'y': y[tr_i]})
        diff = trd.groupby('item')['y'].mean()
        p_diff[te_i] = pd.Series(items[te_i]).map(diff).fillna(y[tr_i].mean())
        sc = StandardScaler().fit(X[tr_i])
        clf = LogisticRegression(max_iter=1000).fit(sc.transform(X[tr_i]), y[tr_i])
        p_gaze[te_i] = clf.predict_proba(sc.transform(X[te_i]))[:, 1]
    def per_reader_auc(probs):
        out = []
        for r in np.unique(readers):
            m = readers == r
            if len(set(y[m])) < 2 or m.sum() < 4:
                continue
            out.append(float(roc_auc_score(y[m], probs[m])))
        return np.array(out)
    a_diff, a_gaze = per_reader_auc(p_diff), per_reader_auc(p_gaze)
    res['difficulty_baseline_readerCV'] = {
        'auc_mean': float(a_diff.mean()), 'p_vs_chance': wilcox_p(a_diff),
        'per_reader': a_diff.tolist()}
    res['gaze_readerCV'] = {
        'auc_mean': float(a_gaze.mean()), 'p_vs_chance': wilcox_p(a_gaze),
        'per_reader': a_gaze.tolist()}
    d = a_gaze - a_diff
    res['gaze_vs_difficulty_paired'] = {'delta_mean': float(d.mean()),
                                        'p': wilcox_p(d + 0.5),
                                        'per_reader_delta': d.tolist()}
    # (b) ITEM-GROUPED (unseen paragraphs) for the gaze LR
    p_item = np.zeros(len(df))
    for tr_i, te_i in GroupKFold(n_splits=10).split(X, y, items):
        sc = StandardScaler().fit(X[tr_i])
        clf = LogisticRegression(max_iter=1000).fit(sc.transform(X[tr_i]), y[tr_i])
        p_item[te_i] = clf.predict_proba(sc.transform(X[te_i]))[:, 1]
    a_item = per_reader_auc(p_item)
    res['gaze_itemgrouped'] = {'auc_mean': float(a_item.mean()),
                               'p_vs_chance': wilcox_p(a_item),
                               'per_reader': a_item.tolist()}
    print(f"ONESTOP diff-baseline {a_diff.mean():.4f} "
          f"(p={res['difficulty_baseline_readerCV']['p_vs_chance']:.2e}) | "
          f"gaze readerCV {a_gaze.mean():.4f} | gaze-diff Δ={d.mean():+.4f} "
          f"(p={res['gaze_vs_difficulty_paired']['p']:.4f}) | "
          f"gaze UNSEEN-ITEM {a_item.mean():.4f} "
          f"(p={res['gaze_itemgrouped']['p_vs_chance']:.2e})", flush=True)
    return res


def main():
    res = {'zuco': zuco(), 'roamm': roamm(), 'onestop': onestop()}
    json.dump(res, open(OUT / "r2_results.json", 'w'), indent=2)
    print(f"-> {OUT/'r2_results.json'}", flush=True)


if __name__ == '__main__':
    main()
