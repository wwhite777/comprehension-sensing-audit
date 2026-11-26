"""Refit the OneStop reader and paragraph-version models after excluding practice trials."""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

from archive_paths import DATA, read_result, write_result
import onestop_item_keys as h

def reader_predictions(df, model_name):
    X, y = df[h.FEATS].to_numpy(), df.label.to_numpy().astype(int)
    readers = df.participant_id.to_numpy()
    probabilities = np.zeros(len(df))
    fold_ids = np.zeros(len(df), dtype=int)
    folds = []
    for fold, (train, test) in enumerate(GroupKFold(n_splits=10).split(X, y, readers), 1):
        if model_name == 'pooled_lr':
            probabilities[test] = h.gaze_predict(X, y, train, test)
        else:
            scaler = StandardScaler().fit(X[train])
            model = GradientBoostingClassifier(n_estimators=100, max_depth=3, random_state=42)
            model.fit(scaler.transform(X[train]), y[train])
            probabilities[test] = model.predict_proba(scaler.transform(X[test]))[:, 1]
        fold_ids[test] = fold
        folds.append({'fold': fold, 'train_trials': len(train), 'test_trials': len(test),
                      'test_readers': sorted(np.unique(readers[test]).tolist()),
                      'reader_overlap': int(len(np.intersect1d(readers[train], readers[test])))})
        print(f'{model_name}: reader fold {fold}/10')
    assert np.all(fold_ids > 0) and np.isfinite(probabilities).all()
    return probabilities, fold_ids, folds


def pooled_block(df, name):
    probabilities, fold_ids, folds = reader_predictions(df, name)
    stats = h.pooled_stats(df, probabilities)
    aucs, readers = h.aucs_by_reader(df, probabilities)
    return {'statistics': stats, 'per_reader': aucs.tolist(), 'reader_order': readers,
            'probabilities': probabilities.tolist(), 'fold_id_by_trial': fold_ids.tolist(),
            'folds': folds}


def population(df):
    eligibility, eligible = [], []
    for reader, grp in df.groupby('participant_id', sort=True):
        row = {'reader': str(reader), 'n_trials': len(grp), 'positive_labels': int(grp.label.sum()),
               'negative_labels': int((~grp.label).sum()),
               'eligible': bool(len(grp) >= 4 and grp.label.nunique() >= 2)}
        eligibility.append(row)
        if row['eligible']:
            eligible.append(str(reader))
    return {'n_trials': len(df), 'n_readers': int(df.participant_id.nunique()),
            'n_positive': int(df.label.sum()), 'n_negative': int((~df.label).sum()),
            'label_mean': float(df.label.mean()), 'n_readers_eligible': len(eligible),
            'eligible_readers': eligible, 'per_reader': eligibility,
            'n_unique_full_keys': int(df.item_unique.nunique()),
            'n_frozen_key_labels_present': int(df.item_frozen.nunique())}


def inference_from_pooled(stats):
    ci = stats['ci95_cluster']
    estimate = stats['per_participant_auc_mean']
    return {'estimate': estimate, 'ci95': ci, 'null': 0.5,
            'effect_ci95': [v - 0.5 for v in ci],
            'ci_sign': h.sign_of_ci([v - 0.5 for v in ci]),
            'threshold_class_0_60': 'at_or_above_0.60' if estimate >= 0.6 else 'below_0.60',
            'p_raw': stats['p_vs_chance'], 'reject_raw_0_05': stats['p_vs_chance'] < 0.05,
            'p_holm': None}


def comparison(before, after, label, metric):
    if before is None or after is None:
        return {'comparison': label, 'metric': metric, 'available': False,
                'ci_sign_unchanged': None, 'threshold_class_unchanged': None,
                'raw_decision_unchanged': None, 'decision_unchanged': None}
    same_ci = before['ci_sign'] == after['ci_sign']
    same_class = before['threshold_class_0_60'] == after['threshold_class_0_60']
    same_p = before['reject_raw_0_05'] == after['reject_raw_0_05']
    return {'comparison': label, 'metric': metric, 'available': True,
            'estimate_after_minus_before': after['estimate'] - before['estimate'],
            'ci_sign_unchanged': same_ci, 'threshold_class_unchanged': same_class,
            'raw_decision_unchanged': same_p, 'decision_unchanged': same_ci and same_class and same_p}



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", default=DATA / "raw/onestop/ia_Paragraph_ordinary.csv")
    trials, _ = h.assemble(parser.parse_args().csv)
    keep = trials[trials.article_id.ne(0)].reset_index(drop=True)
    saved_keys = read_result("onestop/item_keys.json")
    pooled = read_result("onestop/onestop_results.json")
    prior = dict(saved_keys["inferences"]["unique_with_level"])
    for model in ["pooled_lr", "pooled_gb", "temporal_gru"]:
        prior[model] = inference_from_pooled(pooled[model])
    full, pp, *_ = h.fit_analysis(keep, "item_unique")
    short, *_ = h.fit_analysis(keep, "item_frozen", reader_gaze=pp)
    current = h.inference(full)
    for model in ["pooled_lr", "pooled_gb"]:
        current[model] = inference_from_pooled(pooled_block(keep, model)["statistics"])
    current["temporal_gru"] = None
    write_result("onestop/practice.json", {
        "populations": {"with_practice": population(trials), "without_practice": population(keep)},
        "inferences": {"unique_with_practice": prior, "unique_without_practice": current,
                       "frozen_key_without_practice": h.inference(short)},
        "comparisons": [comparison(prior[k], current[k], "practice_exclusion", k) for k in current]})


if __name__ == "__main__":
    main()
