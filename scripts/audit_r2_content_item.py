"""Estimate shared-item difficulty from training readers for ZuCo and ROAMM.

Compare the held-out reader's AUC for sentence length or gaze with the
corresponding item baseline. OneStop key variants are in onestop_item_keys.py."""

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
from scipy.stats import wilcoxon
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

from audit_common import load_corrected_labels, load_sentences, RESULT_ROOT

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


if __name__ == "__main__":
    result = {"zuco": zuco(), "roamm": roamm()}
    (OUT / "r2_results.json").write_text(json.dumps(result, indent=2))
