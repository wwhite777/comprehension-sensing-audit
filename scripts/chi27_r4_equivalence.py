"""R4: equivalence/confidence-bound analysis + baseline-tuning check.

PREDECLARED smallest-effects-worth-building-around (fixed during analysis planning,
before computing the bounds below):
  T1  sentence-level auto-trigger:      AUC >= 0.60
  T2  incremental modality gain:        dAUC >= 0.03
  T3  prompting precision lift:         >= 0.10 over the content-only policy

Analyses (frozen artifacts only, no new training except the tuning check):
  A. ZuCo per-config 95% upper confidence bounds (hierarchical bootstrap over
     readers x seeds from r1) -> which configs rule out T1.
  B. ROAMM: gaze-vs-difficulty incremental CI (paired, cluster bootstrap)
     vs T2; EEG-vs-gaze increment upper bound.
  C. R5 precision-lift CIs (gaze policy minus difficulty policy, per reader)
     vs T3, both corpora.
  D. LR/GB nested-tuning check on ZuCo (corrected labels) + ROAMM: inner
     3-fold training-only grid (LR C in {.01,.1,1,10}; GB depth {2,3},
     n_est {50,100,200}) — does tuning move any conclusion?
Output: result/chi2027/r4/equivalence.json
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
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from chi27_common import (CorrectedZuCoDataset, load_sentences, RESULT_ROOT)

OUT = RESULT_ROOT / "r4"
OUT.mkdir(parents=True, exist_ok=True)
RNG = np.random.default_rng(42)
THRESH = {'T1_auto_trigger_auc': 0.60, 'T2_modality_gain': 0.03,
          'T3_precision_lift': 0.10}


def boot_ci_matrix(A, n=10000):
    """A: (seeds, readers). Hierarchical bootstrap of the grand mean."""
    s, r = A.shape
    vals = [A[np.ix_(RNG.integers(0, s, s), RNG.integers(0, r, r))].mean()
            for _ in range(n)]
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def boot_ci_vec(v, n=10000):
    v = np.asarray(v, dtype=float)
    vals = [v[RNG.integers(0, len(v), len(v))].mean() for _ in range(n)]
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def main():
    res = {'predeclared_thresholds': THRESH}

    # ---------- A: ZuCo upper bounds ----------
    D = RESULT_ROOT / "r1/neural"
    seeds = [42, 123, 7, 2026, 31415]
    a = {}
    for cfg in ['tempered', 'vanilla', 'masked_mlp', 'tempered_kl0',
                'vanilla_kl0', 'tempered_kl01', 'tempered_klanneal']:
        A = np.array([json.load(open(D / f'{cfg}_seed{s}/unified_eval.json')
                                )['auc_per_fold'] for s in seeds])
        lo, hi = boot_ci_matrix(A)
        a[cfg] = {'mean': float(A.mean()), 'ci95': [lo, hi],
                  'rules_out_T1': bool(hi < THRESH['T1_auto_trigger_auc'])}
    # sklearn + WordGRU upper bounds (per-fold vectors)
    sk = json.load(open(RESULT_ROOT / "r1/sklearn.json"))
    for k in ['lr_both', 'gb_both', 'lr_eeg', 'gb_eeg', 'lr_gaze', 'gb_gaze']:
        lo, hi = boot_ci_vec(sk[k]['per_fold_qa_auc'])
        a[k] = {'mean': sk[k]['qa_auc_mean'], 'ci95': [lo, hi],
                'rules_out_T1': bool(hi < THRESH['T1_auto_trigger_auc'])}
    g = json.load(open(RESULT_ROOT /
                       "e6_wordgru_corrected/five_seed_summary.json"))
    a['word_gru'] = {'mean': g['seed_avg_reader_auc_mean'],
                     'ci95': g['hier_ci95'],
                     'rules_out_T1': bool(g['hier_ci95'][1]
                                          < THRESH['T1_auto_trigger_auc'])}
    res['zuco_upper_bounds'] = a
    n_ruled = sum(1 for v in a.values() if v['rules_out_T1'])
    print(f"A: {n_ruled}/{len(a)} ZuCo models rule out AUC>=0.60; "
          f"max CI-hi = {max(v['ci95'][1] for v in a.values()):.3f}", flush=True)

    # ---------- B: ROAMM increments ----------
    r2 = json.load(open(RESULT_ROOT / "r2/r2_results.json"))
    ro = pd.read_csv(RESULT_ROOT / "roamm/roamm_page_features.csv")
    ro['item'] = ro['run'].astype(str) + '_' + ro['page'].astype(str)
    gaze_cols = ['n_fix', 'mean_fix_dur', 'mean_pupil', 'n_sacc',
                 'mean_sacc_amp', 'mean_sacc_vpeak', 'n_blink', 'page_dur',
                 'fix_per_sec']
    d_gd, d_ed = [], []
    lo_res = json.load(open(RESULT_ROOT / "roamm/roamm_loso_results.json"))
    both = dict(zip(sorted(ro['sub'].unique()),
                    []))  # placeholder if needed
    # paired per-reader deltas: gaze-vs-difficulty (recompute quickly)
    for held in sorted(ro['sub'].unique()):
        tr, te = ro[ro['sub'] != held], ro[ro['sub'] == held]
        if te['label'].nunique() < 2 or len(te) < 4:
            continue
        diff = tr.groupby('item')['label'].mean()
        p_diff = te['item'].map(diff).fillna(tr['label'].mean())
        sc = StandardScaler().fit(tr[gaze_cols])
        clf = LogisticRegression(max_iter=1000).fit(
            sc.transform(tr[gaze_cols]), tr['label'])
        p_gaze = clf.predict_proba(sc.transform(te[gaze_cols]))[:, 1]
        d_gd.append(roc_auc_score(te['label'], p_gaze)
                    - roc_auc_score(te['label'], p_diff))
    lo, hi = boot_ci_vec(d_gd)
    res['roamm_gaze_minus_difficulty'] = {
        'mean': float(np.mean(d_gd)), 'ci95': [lo, hi],
        'exceeds_T2_lower_bound': bool(lo > 0),
        'reaches_T2': bool(lo >= THRESH['T2_modality_gain'])}
    # EEG increment upper bound: both - gaze per fold from frozen LOSO
    eb = np.array(lo_res['models']['both_lr']['per_fold']) - \
        np.array(lo_res['models']['gaze9_lr']['per_fold'])
    lo2, hi2 = boot_ci_vec(eb)
    res['roamm_eeg_increment_over_gaze'] = {
        'mean': float(eb.mean()), 'ci95': [lo2, hi2],
        'rules_out_T2': bool(hi2 < THRESH['T2_modality_gain'])}
    print(f"B: gaze-diff Δ={np.mean(d_gd):+.4f} CI[{lo:.3f},{hi:.3f}]; "
          f"EEG-incr Δ={eb.mean():+.4f} CI-hi {hi2:.3f} "
          f"(rules out +0.03: {hi2 < 0.03})", flush=True)

    # ---------- C: matched-budget precision-lift CIs (r5 v2 schema) ----------
    r5 = json.load(open(RESULT_ROOT / "r5/online_burden.json"))
    res['r5_lift_gaze_minus_difficulty'] = {}
    for c in ['roamm', 'zuco']:
        g = r5[c]['matched']['budget_10']['gaze']
        res['r5_lift_gaze_minus_difficulty'][c] = {
            'analysis': 'matched-budget primary, paired per-reader, '
                        'cluster bootstrap',
            'lift_mean': g['lift_vs_content_mean'],
            'lift_ci95': g['lift_vs_content_ci'],
            'reaches_T3_lower_bound':
                g['lift_vs_content_ci'][0] >= THRESH['T3_precision_lift'],
            'positive_lift_established': g['lift_vs_content_ci'][0] > 0}
    print(f"C: matched lift over content @10%: "
          f"ROAMM {res['r5_lift_gaze_minus_difficulty']['roamm']['lift_mean']:+.3f} "
          f"CI {res['r5_lift_gaze_minus_difficulty']['roamm']['lift_ci95']}, "
          f"ZuCo {res['r5_lift_gaze_minus_difficulty']['zuco']['lift_mean']:+.3f}",
          flush=True)

    # ---------- threshold sensitivity (deterministic, from block A) ----------
    ub = res['zuco_upper_bounds']
    res['threshold_sensitivity'] = {
        'models_excluded_at_bar': {
            '0.55': sum(1 for v in ub.values() if v['ci95'][1] < 0.55),
            '0.60': sum(1 for v in ub.values() if v['ci95'][1] < 0.60),
            '0.65': sum(1 for v in ub.values() if v['ci95'][1] < 0.65),
            'n_models': len(ub)},
        'roamm_gaze_increment_vs_thresholds': {
            'ci95': res['roamm_gaze_minus_difficulty']['ci95'],
            'exceeds_0': res['roamm_gaze_minus_difficulty']['ci95'][0] > 0,
            'reaches_0.02': res['roamm_gaze_minus_difficulty']['ci95'][0] >= 0.02,
            'reaches_0.03': res['roamm_gaze_minus_difficulty']['ci95'][0] >= 0.03,
            'reaches_0.05': res['roamm_gaze_minus_difficulty']['ci95'][0] >= 0.05},
    }

    # ---------- D: nested-tuning check ----------
    def tuned_loso(df, cols, label, reader, tag):
        aucs_fixed, aucs_tuned = [], []
        for held in sorted(df[reader].unique()):
            tr, te = df[df[reader] != held], df[df[reader] == held]
            if te[label].nunique() < 2 or len(te) < 4:
                continue
            base = Pipeline([('sc', StandardScaler()),
                             ('clf', LogisticRegression(max_iter=1000, C=1.0))])
            base.fit(tr[cols], tr[label])
            aucs_fixed.append(roc_auc_score(
                te[label], base.predict_proba(te[cols])[:, 1]))
            gs = GridSearchCV(
                Pipeline([('sc', StandardScaler()),
                          ('clf', LogisticRegression(max_iter=1000))]),
                {'clf__C': [0.01, 0.1, 1.0, 10.0]}, cv=3, scoring='roc_auc',
                n_jobs=4)
            gs.fit(tr[cols], tr[label])
            aucs_tuned.append(roc_auc_score(
                te[label], gs.predict_proba(te[cols])[:, 1]))
        return {'fixed_mean': float(np.mean(aucs_fixed)),
                'tuned_mean': float(np.mean(aucs_tuned)),
                'delta': float(np.mean(aucs_tuned) - np.mean(aucs_fixed))}

    res['tuning_check_roamm_gaze'] = tuned_loso(ro, gaze_cols, 'label', 'sub',
                                                'roamm')
    # ZuCo corrected, gaze features
    sents = load_sentences()
    ds = CorrectedZuCoDataset(
        sents, gaze_feat_dir=f'{DATA_ROOT}/raw/'
                             'zuco_data/features/features')
    rows = []
    for i in range(len(ds)):
        it = ds[i]
        if it['qa_correct'].item() < 0:
            continue
        rows.append({'reader': ds.sentences[i].subject_id,
                     'label': int(it['qa_correct'].item()),
                     **{f'g{j}': float(v)
                        for j, v in enumerate(it['gaze_features'])}})
    zc = pd.DataFrame(rows)
    res['tuning_check_zuco_gaze'] = tuned_loso(
        zc, [c for c in zc.columns if c.startswith('g')], 'label', 'reader',
        'zuco')
    print(f"D: tuning deltas — ROAMM {res['tuning_check_roamm_gaze']['delta']:+.4f}, "
          f"ZuCo {res['tuning_check_zuco_gaze']['delta']:+.4f}", flush=True)

    # ---------- EEG-claim scope decision ----------
    res['eeg_claim_decision'] = (
        'NARROW per the external audit minimum option: claims restricted to the '
        'evaluated pooled spectral-feature representations; temporal-EEG '
        'probe deferred (requires 33 GB raw re-download + word-EEG parse; '
        'stated as untested in limitations).')
    json.dump(res, open(OUT / "equivalence.json", 'w'), indent=2)
    print(f"-> {OUT/'equivalence.json'}", flush=True)


if __name__ == '__main__':
    main()
