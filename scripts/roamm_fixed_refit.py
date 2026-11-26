"""Refit the fixed ROAMM models for the numerical preprocessing sensitivity."""
import csv

import numpy as np
from scipy.stats import wilcoxon
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from archive_paths import RESULTS, read_archived_result, read_result, write_result


def main():
    with (RESULTS / "roamm/roamm_page_features.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    reader = np.array([r["sub"] for r in rows])
    labels = np.array([int(r["label"]) for r in rows])
    features = read_archived_result("roamm/controls.json")["feature_sets"]
    saved = read_result("roamm/roamm_loso_results.json")["models"]
    result = {}
    with threadpool_limits(limits=1):
        for key in ["gaze9_lr", "both_lr", "gaze9_gb", "both_gb"]:
            family, kind = key.rsplit("_", 1)
            X = np.array([[float(r[col]) for col in features[family]] for r in rows])
            aucs = {}
            for subject in sorted(set(reader)):
                test = reader == subject
                train_x, test_x = X[~test], X[test]
                if kind == "lr":
                    scaler = StandardScaler().fit(train_x)
                    train_x, test_x = scaler.transform(train_x), scaler.transform(test_x)
                    model = LogisticRegression(C=1., solver="lbfgs", penalty="l2", max_iter=1000)
                else:
                    model = GradientBoostingClassifier(random_state=42)
                model.fit(train_x, labels[~test])
                aucs[subject] = float(roc_auc_score(labels[test], model.predict_proba(test_x)[:, 1]))
            delta = [v - saved[key]["per_subject"][r] for r, v in aucs.items()]
            result[key] = {"reader_auc": aucs, "mean": np.mean(list(aucs.values())),
                           "max_absolute_reader_difference": max(map(abs, delta))}
    d = np.array([v - result["gaze9_lr"]["reader_auc"][r] for r, v in result["both_lr"]["reader_auc"].items()])
    result["fusion_minus_gaze_lr"] = {"mean": d.mean(), "p_raw": wilcoxon(d).pvalue}
    write_result("roamm/fixed_refit.json", result)


if __name__ == "__main__":
    main()
