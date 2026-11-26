"""Compare reader and item folds for the original, full and level-pooled OneStop keys."""
import argparse
import numpy as np
import pandas as pd
import scipy
import sklearn
from scipy.stats import wilcoxon
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

from archive_paths import DATA, read_result, write_result
FEATS = ['n_words', 'mean_ffd', 'mean_gd', 'mean_trt', 'mean_gopast',
         'skip_rate', 'reg_out_rate', 'fix_per_word', 'mean_pupil',
         'words_per_sec']
NUM = ['IA_FIRST_FIXATION_DURATION', 'IA_FIRST_RUN_DWELL_TIME',
       'IA_DWELL_TIME', 'IA_REGRESSION_PATH_DURATION',
       'IA_AVERAGE_FIX_PUPIL_SIZE']
KEY_COLS = ['article_batch', 'article_id', 'paragraph_id', 'difficulty_level']
USECOLS = ['participant_id', 'TRIAL_INDEX', 'article_id', 'paragraph_id',
           'difficulty_level', 'IA_ID', 'IA_FIRST_FIXATION_DURATION',
           'IA_FIRST_RUN_DWELL_TIME', 'IA_DWELL_TIME',
           'IA_REGRESSION_PATH_DURATION', 'IA_REGRESSION_OUT', 'IA_SKIP',
           'IA_FIXATION_COUNT', 'IA_AVERAGE_FIX_PUPIL_SIZE',
           'PARAGRAPH_RT', 'is_correct', 'article_batch']
METRICS = ['difficulty_baseline_readerCV', 'gaze_readerCV',
           'gaze_vs_difficulty_paired', 'gaze_itemgrouped']
TOL = 1e-6
BOOT_SEED = 42
BOOT_DRAWS = 10000
def assemble(csv):
    df = pd.read_csv(csv, usecols=USECOLS, low_memory=False)
    print(f'Loaded {len(df)} word rows, {df.participant_id.nunique()} readers')
    for c in NUM + ['IA_REGRESSION_OUT', 'IA_SKIP', 'IA_FIXATION_COUNT',
                    'PARAGRAPH_RT', 'IA_ID']:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    df['is_correct'] = df['is_correct'].astype(str).str.lower().isin(['true', '1', '1.0'])
    g = df.groupby(['participant_id', 'TRIAL_INDEX'], sort=False)
    trials = g.agg(
        label=('is_correct', 'first'), n_words=('IA_ID', 'count'),
        mean_ffd=('IA_FIRST_FIXATION_DURATION', 'mean'),
        mean_gd=('IA_FIRST_RUN_DWELL_TIME', 'mean'),
        mean_trt=('IA_DWELL_TIME', 'mean'),
        mean_gopast=('IA_REGRESSION_PATH_DURATION', 'mean'),
        skip_rate=('IA_SKIP', 'mean'), reg_out_rate=('IA_REGRESSION_OUT', 'mean'),
        fix_per_word=('IA_FIXATION_COUNT', 'mean'),
        mean_pupil=('IA_AVERAGE_FIX_PUPIL_SIZE', 'mean'),
        paragraph_rt=('PARAGRAPH_RT', 'first')).reset_index()
    trials['words_per_sec'] = trials['n_words'] / (trials['paragraph_rt'].clip(lower=1) / 1000.0)
    trials = trials.fillna(0.0)
    # Metadata must be constant within the original aggregation unit. This also
    # proves the frozen raw-metadata merge cannot multiply trial rows.
    constant = g[KEY_COLS + ['is_correct']].nunique(dropna=False)
    assert constant.eq(1).all().all(), 'Nonconstant key or label within a trial.'
    assert not df[KEY_COLS].isna().any().any(), 'Missing item-key component.'
    meta = g[KEY_COLS].first().reset_index()
    trials = trials.merge(meta, on=['participant_id', 'TRIAL_INDEX'], how='left',
                          sort=False, validate='one_to_one')
    trials['item_frozen'] = trials.article_id.astype(str) + '_' + trials.paragraph_id.astype(str)
    trials['item_unique'] = trials[KEY_COLS].astype(str).agg('_'.join, axis=1)
    trials['item_without_level'] = trials[KEY_COLS[:-1]].astype(str).agg('_'.join, axis=1)
    assert np.isfinite(trials[FEATS].to_numpy()).all()
    return trials, len(df)


def wilcox_p(folds, mu=0.5):
    # Exact frozen helper, including its subtraction and ValueError behavior.
    try:
        return float(wilcoxon(np.array(folds) - mu)[1])
    except ValueError:
        return 1.0


def aucs_by_reader(df, probs):
    y, readers = df.label.to_numpy().astype(int), df.participant_id.to_numpy()
    values, names = [], []
    for reader in np.unique(readers):
        m = readers == reader
        if len(set(y[m])) < 2 or m.sum() < 4:
            continue
        values.append(float(roc_auc_score(y[m], probs[m])))
        names.append(str(reader))
    return np.array(values), names


def gaze_predict(X, y, train, test):
    scaler = StandardScaler().fit(X[train])
    model = LogisticRegression(max_iter=1000).fit(scaler.transform(X[train]), y[train])
    return model.predict_proba(scaler.transform(X[test]))[:, 1]


def fit_analysis(df, key, reader_gaze=None):
    X = df[FEATS].to_numpy()
    y = df.label.to_numpy().astype(int)
    readers, items = df.participant_id.to_numpy(), df[key].to_numpy()
    p_diff, p_item = np.zeros(len(df)), np.zeros(len(df))
    p_gaze = np.zeros(len(df)) if reader_gaze is None else reader_gaze.copy()
    reader_folds, item_folds, leakage = [], [], []
    for fold, (train, test) in enumerate(GroupKFold(n_splits=10).split(X, y, readers), 1):
        trd = pd.DataFrame({'item': items[train], 'y': y[train]})
        difficulty = trd.groupby('item')['y'].mean()
        mapped = pd.Series(items[test]).map(difficulty)
        p_diff[test] = mapped.fillna(y[train].mean())
        if reader_gaze is None:
            p_gaze[test] = gaze_predict(X, y, train, test)
        reader_folds.append({'fold': fold, 'train_trials': len(train), 'test_trials': len(test),
                             'test_readers': sorted(np.unique(readers[test]).tolist()),
                             'unseen_item_trials_using_training_global_mean': int(mapped.isna().sum())})
        print(f'{key}: reader fold {fold}/10; unseen-item fallback={mapped.isna().sum()}')
    for fold, (train, test) in enumerate(GroupKFold(n_splits=10).split(X, y, items), 1):
        p_item[test] = gaze_predict(X, y, train, test)
        item_folds.append({'fold': fold, 'train_trials': len(train), 'test_trials': len(test),
                           'train_items': int(len(np.unique(items[train]))),
                           'test_items': sorted(np.unique(items[test]).tolist()),
                           'item_overlap': int(len(np.intersect1d(items[train], items[test])))})
        if key == 'item_frozen':
            unique = df.item_unique.to_numpy()
            without = df.item_without_level.to_numpy()
            leakage.append({'fold': fold, 'train_trials': len(train), 'held_out_trials': len(test),
                            'same_unique_key_in_training_trials': int(np.isin(unique[test], unique[train]).sum()),
                            'same_without_level_key_in_training_trials': int(np.isin(without[test], without[train]).sum())})
        print(f'{key}: item fold {fold}/10')
    a_diff, names = aucs_by_reader(df, p_diff)
    a_gaze, gaze_names = aucs_by_reader(df, p_gaze)
    a_item, item_names = aucs_by_reader(df, p_item)
    assert names == gaze_names == item_names
    delta = a_gaze - a_diff
    r2 = {
        'n_items': int(df[key].nunique()),
        'difficulty_baseline_readerCV': {'auc_mean': float(a_diff.mean()),
            'p_vs_chance': wilcox_p(a_diff), 'per_reader': a_diff.tolist()},
        'gaze_readerCV': {'auc_mean': float(a_gaze.mean()),
            'p_vs_chance': wilcox_p(a_gaze), 'per_reader': a_gaze.tolist()},
        'gaze_vs_difficulty_paired': {'delta_mean': float(delta.mean()),
            'p': wilcox_p(delta + 0.5), 'per_reader_delta': delta.tolist()},
        'gaze_itemgrouped': {'auc_mean': float(a_item.mean()),
            'p_vs_chance': wilcox_p(a_item), 'per_reader': a_item.tolist()},
    }
    return r2, p_gaze, names, {'reader_folds': reader_folds, 'item_folds': item_folds}, leakage


def bootstrap_ci(values):
    values = np.asarray(values)
    rng = np.random.default_rng(BOOT_SEED)
    draws = rng.integers(0, len(values), size=(BOOT_DRAWS, len(values)))
    means = values[draws].mean(axis=1)
    return np.percentile(means, [2.5, 97.5]).tolist()


def pooled_stats(df, probabilities):
    aucs, _ = aucs_by_reader(df, probabilities)
    return {'overall_auc': float(roc_auc_score(df.label.astype(int), probabilities)),
            'per_participant_auc_mean': float(aucs.mean()),
            'per_participant_auc_std': float(aucs.std()),
            'n_participants_scored': len(aucs),
            'frac_participants_above_chance': float((aucs > 0.5).mean()),
            'ci95_cluster': bootstrap_ci(aucs), 'p_vs_chance': wilcox_p(aucs)}


def key_audit(df):
    rows = []
    for label, group in df.groupby('item_frozen', sort=True):
        identities = group[KEY_COLS].drop_duplicates().sort_values(KEY_COLS)
        rows.append({'frozen_label': label, 'n_trials': len(group),
                     'unique_with_level': int(group.item_unique.nunique()),
                     'unique_without_level': int(group.item_without_level.nunique()),
                     'unique_keys': identities.to_dict('records')})
    def distribution(field):
        counts = pd.Series([r[field] for r in rows]).value_counts().sort_index()
        return [{'unique_paragraphs_per_frozen_label': int(k), 'n_frozen_labels': int(v)}
                for k, v in counts.items()]
    practice = df[df.article_id.eq(0)]
    return {'n_frozen_labels': int(df.item_frozen.nunique()),
            'n_unique_with_level': int(df.item_unique.nunique()),
            'n_unique_without_level': int(df.item_without_level.nunique()),
            'frozen_labels_merging_at_least_two_with_level': sum(r['unique_with_level'] >= 2 for r in rows),
            'frozen_labels_merging_at_least_two_without_level': sum(r['unique_without_level'] >= 2 for r in rows),
            'distribution_with_level': distribution('unique_with_level'),
            'distribution_without_level': distribution('unique_without_level'),
            'article_batches': sorted(df.article_batch.unique().tolist()),
            'difficulty_levels': sorted(df.difficulty_level.unique().tolist()),
            'practice_inventory': {'definition': 'article_id == 0; retained in the frozen analysed population',
                                   'n_trials': len(practice),
                                   'n_unique_with_level': int(practice.item_unique.nunique()),
                                   'n_unique_without_level': int(practice.item_without_level.nunique()),
                                   'n_nonpractice_with_level': int(df.loc[~df.article_id.eq(0), 'item_unique'].nunique()),
                                   'n_nonpractice_without_level': int(df.loc[~df.article_id.eq(0), 'item_without_level'].nunique())},
            'by_frozen_label': rows}


def sign_of_ci(ci):
    return 'positive' if ci[0] > 0 else ('negative' if ci[1] < 0 else 'includes_zero')


def inference(result):
    out = {}
    for metric in METRICS:
        paired = metric == 'gaze_vs_difficulty_paired'
        r = result[metric]
        values = np.asarray(r['per_reader_delta' if paired else 'per_reader'])
        null = 0.0 if paired else 0.5
        ci = bootstrap_ci(values)
        effect_ci = [v - null for v in ci]
        p = wilcox_p(values + 0.5) if paired else wilcox_p(values)
        out[metric] = {'estimate': float(values.mean()), 'ci95': ci,
                       'null': null, 'effect_ci95': effect_ci, 'ci_sign': sign_of_ci(effect_ci),
                       'threshold_class_0_60': None if paired else ('at_or_above_0.60' if values.mean() >= 0.6 else 'below_0.60'),
                       'p_raw': p, 'reject_raw_0_05': p < 0.05,
                       'p_holm': None, 'holm_decision': 'not_applicable_frozen_block_has_no_adjustment'}
    return out


def sensitivity_comparisons(analyses, inferences):
    rows = []
    for variant in ['unique_with_level', 'unique_without_level']:
        for metric in METRICS:
            before, after = inferences['frozen_key'][metric], inferences[variant][metric]
            field = 'per_reader_delta' if metric == 'gaze_vs_difficulty_paired' else 'per_reader'
            shifts = np.asarray(analyses[variant][metric][field]) - np.asarray(analyses['frozen_key'][metric][field])
            ci_same = before['ci_sign'] == after['ci_sign']
            threshold_same = before['threshold_class_0_60'] == after['threshold_class_0_60']
            raw_same = before['reject_raw_0_05'] == after['reject_raw_0_05']
            rows.append({'variant': variant, 'metric': metric, 'frozen': before, 'unique': after,
                         'delta_unique_minus_frozen': float(shifts.mean()),
                         'delta_ci95': bootstrap_ci(shifts),
                         'ci_sign_unchanged': ci_same, 'threshold_class_unchanged': threshold_same,
                         'holm_decision_unchanged': None, 'raw_decision_unchanged': raw_same,
                         'conclusion_unchanged': ci_same and threshold_same and raw_same})
    return rows



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", default=DATA / "raw/onestop/ia_Paragraph_ordinary.csv",
                        help="ordinary-reading report (CSV or single-member ZIP)")
    trials, _ = assemble(parser.parse_args().csv)
    result = {"analyses": {}, "folds": {}, "key_audit": key_audit(trials)}
    p_gaze = None
    for label, field in [("frozen_key", "item_frozen"), ("unique_with_level", "item_unique"),
                         ("unique_without_level", "item_without_level")]:
        analysis, p_gaze, readers, folds, overlap = fit_analysis(trials, field, reader_gaze=p_gaze)
        if label == "frozen_key":
            reference = read_result("superseded/onestop_short_key.json")
            for metric in METRICS:
                field = "per_reader_delta" if metric == "gaze_vs_difficulty_paired" else "per_reader"
                np.testing.assert_allclose(analysis[metric][field], reference[metric][field],
                                           rtol=0, atol=1e-10, err_msg=metric)
        result["analyses"][label] = analysis
        result["folds"][label] = folds
        result["reader_order"] = readers
        if overlap:
            result["leakage"] = overlap
    result["inferences"] = {k: inference(v) for k, v in result["analyses"].items()}
    result["comparisons"] = sensitivity_comparisons(result["analyses"], result["inferences"])
    write_result("onestop/item_keys.json", result)


if __name__ == "__main__":
    main()
