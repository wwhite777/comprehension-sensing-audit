"""Replay the ratio-floor comparison. Use --refit to refit the six affected models."""
import argparse
import copy
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr
from threadpoolctl import threadpool_limits

from archive_paths import RESULTS, OUTPUT, read_archived_result as read_result, write_result
from roamm_controls import Analysis

ORIGINAL = RESULTS / "roamm/roamm_page_features.csv"
CORRECTED = OUTPUT / "roamm/roamm_page_features_ratio_unfloored.csv"
RATIO = 'theta_alpha_ratio'
PLAN = [
    ('eeg3gaze9_lr', 'eeg3gaze9', 'lr', False),
    ('tuned_eeg3gaze9_lr', 'eeg3gaze9', 'lr', True),
    ('both_lr', 'both', 'lr', False),
    ('tuned_both_lr', 'both', 'lr', True),
    ('tuned_eeg128_lr', 'eeg128', 'lr', True),
    ('tuned_both_gb', 'both', 'gb', True),
]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def corrected_csv():
    frame = pd.read_csv(ORIGINAL)
    alpha = frame['mean_alpha'].to_numpy()
    assert np.isfinite(alpha).all() and np.all(alpha != 0)
    unfloored = frame['mean_theta'].to_numpy() / alpha
    assert np.isfinite(unfloored).all()
    with ORIGINAL.open(newline='') as handle:
        rows = list(csv.reader(handle))
    header = rows[0]
    index = header.index(RATIO)
    assert len(rows) - 1 == len(frame)
    for row, value in zip(rows[1:], unfloored):
        row[index] = repr(float(value))
    with CORRECTED.open('w', newline='') as handle:
        writer = csv.writer(handle, lineterminator='\n')
        writer.writerows(rows)
    actual = pd.read_csv(CORRECTED)
    assert list(actual) == list(frame)
    assert np.allclose(actual[RATIO], unfloored, rtol=1e-14, atol=0)
    with ORIGINAL.open(newline='') as handle:
        old_rows = list(csv.reader(handle))
    with CORRECTED.open(newline='') as handle:
        new_rows = list(csv.reader(handle))
    assert old_rows[0] == new_rows[0]
    diff = {}
    for j, col in enumerate(header):
        old = [r[j] for r in old_rows[1:]]
        new = [r[j] for r in new_rows[1:]]
        text_changed = sum(x != y for x, y in zip(old, new))
        numeric_changed = int((frame[col] != actual[col]).sum())
        if col != RATIO:
            assert text_changed == 0 and numeric_changed == 0, col
        diff[col] = {'raw_field_changes': text_changed,
                     'parsed_value_changes': numeric_changed,
                     'original_fields_sha256': hashlib.sha256(json.dumps(old).encode()).hexdigest(),
                     'corrected_fields_sha256': hashlib.sha256(json.dumps(new).encode()).hexdigest()}
    old_rank, new_rank = rankdata(frame[RATIO]), rankdata(actual[RATIO])
    changed = old_rank != new_rank
    rho = spearmanr(frame[RATIO], actual[RATIO])
    return {
        'formula': 'ratio_unfloored = mean_theta / mean_alpha; stored under existing theta_alpha_ratio header',
        'n_pages': len(frame), 'n_columns': len(frame.columns),
        'mean_alpha_min': float(alpha.min()), 'mean_alpha_max': float(alpha.max()),
        'n_zero_mean_alpha': int((alpha == 0).sum()),
        'n_mean_alpha_below_1e_minus_12': int((alpha < 1e-12).sum()),
        'assert_all_mean_alpha_nonzero': True, 'assert_other_143_columns_identical': True,
        'columnwise_diff': diff,
        'max_relative_csv_roundtrip_error': float(np.max(np.abs(actual[RATIO] / unfloored - 1))),
        'spearman_rho': float(rho.statistic), 'spearman_p': float(rho.pvalue),
        'rank_method': 'scipy.stats.rankdata(method=average), across all 2200 pages',
        'n_pages_rank_changed': int(changed.sum()), 'fraction_pages_rank_changed': float(changed.mean()),
        'per_page_original_rank': old_rank.tolist(), 'per_page_unfloored_rank': new_rank.tolist(),
        'original_csv_sha256': sha(ORIGINAL), 'corrected_csv_sha256': sha(CORRECTED),
    }


def conclusion(c):
    low, high = c['ci95']
    return {'ci_sign': 'positive' if low > 0 else 'negative' if high < 0 else 'includes_zero',
            'holm_reject_at_0_05': c['p_holm'] < 0.05}


def report(results, fitted, frozen):
    readers = fitted.readers
    results['model_comparisons'] = {}
    for name, feature, kind, tuned in PLAN:
        if name not in fitted.res['models']:
            continue
        a, b = frozen['models'][name], fitted.res['models'][name]
        delta = np.array([b['per_reader'][r] - a['per_reader'][r] for r in readers])
        results['model_comparisons'][name] = {
            'feature_set': feature, 'frozen': copy.deepcopy(a), 'sensitivity': copy.deepcopy(b),
            'mean_auc_delta': float(delta.mean()),
            'per_reader_auc_delta': dict(zip(readers, delta.tolist())),
            'per_reader_auc_delta_summary': {'min': float(delta.min()), 'median': float(np.median(delta)),
                                           'max': float(delta.max())}}
    fitted.compute_contrasts()
    results['contrasts'] = copy.deepcopy(fitted.res['contrasts'])
    for name, c in results['contrasts'].items():
        c['frozen'] = copy.deepcopy(frozen['contrasts'][name])
        if c['status'] == 'complete':
            c['frozen_conclusion'] = conclusion(c['frozen'])
            c['sensitivity_conclusion'] = conclusion(c)
            c['conclusion_unchanged'] = c['frozen_conclusion'] == c['sensitivity_conclusion']
    results['changed_conclusions'] = [n for n, c in results['contrasts'].items()
                                      if c.get('conclusion_unchanged') is False]
    results['conclusions_available'] = all(c['status'] == 'complete' for c in results['contrasts'].values())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true")
    args = parser.parse_args()
    frozen = read_result("roamm/controls.json")
    if args.refit:
        CORRECTED.parent.mkdir(parents=True, exist_ok=True)
        result = {"diagnostic": corrected_csv()}
        fitted = Analysis(pd.read_csv(CORRECTED))
    else:
        result = {}
        fitted = Analysis(pd.read_csv(ORIGINAL))
    fitted.res["models"] = dict(frozen["models"])
    if args.refit:
        with threadpool_limits(limits=1), ThreadPoolExecutor(max_workers=7) as pool:
            fitted.gb_pool = pool
            for name, feature, kind, tuned in PLAN:
                del fitted.res["models"][name]
                fitted.run_model(name, feature, kind=kind, tuned=tuned)
    else:
        saved = read_result("roamm/ratio_floor.json")
        for name, pair in saved["model_comparisons"].items():
            fitted.res["models"][name] = pair["sensitivity"]
    report(result, fitted, frozen)
    write_result("roamm/ratio_comparison.json", result)


if __name__ == "__main__":
    main()
