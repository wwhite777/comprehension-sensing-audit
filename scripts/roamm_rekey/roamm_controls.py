"""Fit the fixed and nested page controls, or replay inference from archived reader AUCs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import time
import warnings
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from archive_paths import RESULTS, read_archived_result as read_result, write_result

GAZE = ["n_fix", "mean_fix_dur", "mean_pupil", "n_sacc", "mean_sacc_amp",
        "mean_sacc_vpeak", "n_blink", "page_dur", "fix_per_sec"]
EEG3 = ["mean_theta", "mean_alpha", "theta_alpha_ratio"]
C_GRID = [0.001, 0.01, 0.1, 1.0, 10.0]
GB_GRID = [{"max_depth": d, "n_estimators": n, "learning_rate": 0.05}
           for d in (2, 3) for n in (100, 300)]
CONTRASTS = {
    "tuned_both_lr_minus_tuned_gaze9_lr": ("tuned_both_lr", "tuned_gaze9_lr"),
    "tuned_both_gb_minus_tuned_gaze9_gb": ("tuned_both_gb", "tuned_gaze9_gb"),
    "tuned_eeg3gaze9_lr_minus_tuned_gaze9_lr": ("tuned_eeg3gaze9_lr", "tuned_gaze9_lr"),
    "eeg3gaze9_lr_minus_gaze9_lr": ("eeg3gaze9_lr", "gaze9_lr"),
    "gaze9_difficulty_lr_minus_difficulty": ("gaze9_difficulty_lr", "difficulty"),
    "demeaned_gaze9_difficulty_lr_minus_difficulty": ("demeaned_gaze9_difficulty_lr", "difficulty"),
    "tuned_demeaned_gaze9_difficulty_lr_minus_difficulty": ("tuned_demeaned_gaze9_difficulty_lr", "difficulty"),
    "demeaned_gaze9_lr_minus_chance": ("demeaned_gaze9_lr", None),
}


class Analysis:
    def __init__(self, frame):
        self.df = frame
        self.readers = sorted(frame["sub"].unique())
        self.y = self.df["label"].to_numpy(dtype=int)
        self.groups = self.df["sub"].to_numpy()
        self.items = (self.df["run"].astype(str) + "_" +
                      self.df["page"].astype(str)).to_numpy()
        # Preserve the frozen selector literally, including theta_alpha_ratio.
        self.eeg = [c for c in self.df.columns
                    if c.startswith("theta_") or c.startswith("alpha_")]
        self.features = {"gaze9": GAZE, "both": self.eeg + GAZE,
                         "eeg128": self.eeg, "eeg3gaze9": EEG3 + GAZE,
                         "demeaned_gaze9": GAZE}
        self.boot = np.random.default_rng(42).integers(
            0, len(self.readers), size=(10000, len(self.readers)))
        self.frozen = read_result("roamm/roamm_loso_results.json")
        self.r2 = read_result("r2/r2_results.json")["roamm"]
        self.res = {"models": {}, "contrasts": {}, "inner_splits": {},
                    "convergence_warnings": [], "content_reproduction": {}, "reproduction_gate": {}}

    def ci(self, values):
        a = np.asarray(values)
        return np.percentile(a[self.boot].mean(axis=1), [2.5, 97.5]).tolist()

    def values(self, model):
        return np.array([self.res["models"][model]["per_reader"][s] for s in self.readers])

    def matrices(self, tr, te, feature_set, difficulty=False):
        cols = self.features[feature_set]
        xtr = self.df.iloc[tr][cols].to_numpy(copy=True)
        xte = self.df.iloc[te][cols].to_numpy(copy=True)
        if feature_set == "demeaned_gaze9":
            item_means = pd.DataFrame(xtr, columns=cols).assign(
                item=self.items[tr]).groupby("item")[cols].mean()
            # A missing mapped mean is zero, so unseen items keep raw gaze.
            xtr -= item_means.reindex(self.items[tr]).fillna(0).to_numpy()
            xte -= item_means.reindex(self.items[te]).fillna(0).to_numpy()
        sc = StandardScaler().fit(xtr)
        xtr, xte = sc.transform(xtr), sc.transform(xte)
        if difficulty:
            dtr, dte = self.difficulty(tr, te)
            xtr, xte = np.column_stack([xtr, dtr]), np.column_stack([xte, dte])
        return xtr, xte

    def difficulty(self, tr, te):
        means = pd.Series(self.y[tr]).groupby(self.items[tr]).mean()
        fallback = float(self.y[tr].mean())
        return (means.reindex(self.items[tr]).fillna(fallback).to_numpy(),
                means.reindex(self.items[te]).fillna(fallback).to_numpy())

    def fit(self, kind, params, x, y, max_iter, context):

        if kind == "lr":
            clf = LogisticRegression(C=params["C"], penalty="l2", solver="lbfgs",
                                     max_iter=max_iter)
        else:
            clf = GradientBoostingClassifier(**params, random_state=42)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", ConvergenceWarning)
            clf.fit(x, y)
        for warning in caught:
            detail = {"context": context, "category": warning.category.__name__,
                      "message": str(warning.message)}
            if issubclass(warning.category, ConvergenceWarning):
                self.res["convergence_warnings"].append(detail)
            else:
                print(f"WARNING {detail}", flush=True)
        return clf

    def store_model(self, name, aucs, predictions, params=None, inner_scores=None, seconds=None):
        a = [aucs[s] for s in self.readers]
        self.res["models"][name] = {
            "auc_mean": float(np.mean(a)), "ci95": self.ci(a), "n_readers": len(a),
            "per_reader": aucs, "oof_probabilities_csv_row_order": predictions.tolist(),
            "elapsed_seconds": seconds,
        }
        if params is not None:
            self.res["models"][name]["chosen_hyperparameters_per_fold"] = params
            self.res["models"][name]["inner_candidate_scores_per_fold"] = inner_scores
        print(f"COMPLETE {name}: AUC={np.mean(a):.10f}, CI={self.ci(a)}, "
              f"seconds={seconds:.1f}", flush=True)


    def run_model(self, name, feature_set=None, kind="lr", tuned=False, difficulty=False):
        if name in self.res["models"]:
            print(f"REUSE complete {name}: AUC={self.res['models'][name]['auc_mean']:.10f}", flush=True)
            return
        tick = time.monotonic()
        aucs, chosen, scores = {}, {}, {}
        predictions = np.full(len(self.df), np.nan)
        grid = ([{"C": c} for c in C_GRID] if kind == "lr" else GB_GRID)
        for fold, held in enumerate(self.readers):

            tr, te = np.flatnonzero(self.groups != held), np.flatnonzero(self.groups == held)
            assert len(set(self.groups[tr])) == 43 and held not in self.groups[tr]
            if name == "difficulty":
                _, p = self.difficulty(tr, te)
            else:
                best = {"C": 1.0} if kind == "lr" else GB_GRID[0]
                if tuned:
                    inner = []
                    split_readers = []
                    for it, iv in GroupKFold(5).split(tr, self.y[tr], self.groups[tr]):
                        itr, iva = tr[it], tr[iv]
                        assert not (set(self.groups[itr]) & set(self.groups[iva]))
                        assert held not in self.groups[itr] and held not in self.groups[iva]
                        xx, xv = self.matrices(itr, iva, feature_set, difficulty)
                        inner.append((itr, iva, xx, xv))
                        split_readers.append(sorted(set(self.groups[iva])))
                    self.res["inner_splits"][held] = split_readers
                    candidate_scores, best_score = [], -np.inf
                    if kind == "gb":
                        jobs = [(params, itr, xx, xv) for params in grid
                                for itr, iva, xx, xv in inner]
                        # Iteration order is unchanged; only independent fits overlap.
                        gb_predictions = iter(self.gb_pool.map(self.gb_predict, jobs))
                    for params in grid:
                        reader_aucs, fold_means = [], []
                        for k, (itr, iva, xx, xv) in enumerate(inner):
                            if kind == "gb":
                                pp = next(gb_predictions)
                            else:
                                clf = self.fit(kind, params, xx, self.y[itr], 5000,
                                               f"{name}/{held}/inner{k}/{params}")
                                pp = clf.predict_proba(xv)[:, 1]
                            current = []
                            for reader in sorted(set(self.groups[iva])):
                                m = self.groups[iva] == reader
                                current.append(float(roc_auc_score(self.y[iva][m], pp[m])))
                            reader_aucs.extend(current)
                            fold_means.append(float(np.mean(current)))
                        assert len(reader_aucs) == 43
                        score = float(np.mean(reader_aucs))
                        candidate_scores.append({"hyperparameters": params,
                                                 "mean_reader_auc": score,
                                                 "validation_fold_mean_reader_aucs": fold_means})
                        if score > best_score:
                            best_score, best = score, params
                    chosen[held], scores[held] = best, candidate_scores
                xtr, xte = self.matrices(tr, te, feature_set, difficulty)
                clf = self.fit(kind, best, xtr, self.y[tr], 5000 if tuned else 1000,
                               f"{name}/{held}/outer")
                p = clf.predict_proba(xte)[:, 1]
            predictions[te] = p
            aucs[held] = float(roc_auc_score(self.y[te], p))
            if tuned or (fold + 1) % 11 == 0:
                print(f"{name} fold {fold + 1}/44 held={held} auc={aucs[held]:.6f} "
                      f"chosen={chosen.get(held)} elapsed={time.monotonic() - tick:.1f}s", flush=True)
        self.store_model(name, aucs, predictions, chosen if tuned else None,
                         scores if tuned else None, time.monotonic() - tick)

    def gb_predict(self, job):

        params, itr, xx, xv = job
        clf = GradientBoostingClassifier(**params, random_state=42).fit(xx, self.y[itr])
        return clf.predict_proba(xv)[:, 1]

    def reproduction_gate(self):
        for name, fs in (("gaze9_lr", "gaze9"), ("both_lr", "both")):
            self.run_model(name, fs)
            expected = self.frozen["models"][name]
            observed = self.res["models"][name]
            errors = [observed["per_reader"][s] - expected["per_subject"][s]
                      for s in self.readers]
            self.res["reproduction_gate"][name] = {
                "frozen_mean": expected["auc_mean"], "recomputed_mean": observed["auc_mean"],
                "difference": observed["auc_mean"] - expected["auc_mean"],
                "match_4dp": f'{observed["auc_mean"]:.4f}' == f'{expected["auc_mean"]:.4f}',
                "max_abs_per_reader_difference": float(np.max(np.abs(errors))),
            }
        passed = all(self.res["reproduction_gate"][n]["match_4dp"]
                     for n in ("gaze9_lr", "both_lr"))
        d = self.values("both_lr") - self.values("gaze9_lr")
        self.res["reproduction_gate"]["fixed_both_minus_gaze9"] = {
            "delta_mean": float(d.mean()), "ci95": self.ci(d),
            "purpose": "descriptive frozen-pipeline check; not an additional hypothesis test"}
        self.res["reproduction_gate"]["passed"] = passed

        print(f"REPRODUCTION GATE {'PASS' if passed else 'FAIL'}: "
              f"{self.res['reproduction_gate']}", flush=True)
        return passed

    def check_content_reproduction(self):
        diff = self.values("difficulty")
        inc = self.values("gaze9_difficulty_lr") - diff
        expected = self.r2["gaze_plus_difficulty_vs_difficulty"]
        comparisons = {
            "difficulty": (diff, np.array(self.r2["difficulty_baseline"]["per_fold"])),
            "gaze9_plus_difficulty_increment": (inc, np.array(expected["per_fold_delta"])),
        }
        for name, (a, b) in comparisons.items():
            self.res["content_reproduction"][name] = {
                "reference_mean": float(b.mean()), "recomputed_mean": float(a.mean()),
                "difference": float((a - b).mean()),
                "max_abs_per_reader_difference": float(np.max(np.abs(a - b))),
                "match_4dp": f"{a.mean():.4f}" == f"{b.mean():.4f}"}
        p = self.wilcox(inc)
        self.res["content_reproduction"]["increment_wilcoxon"] = {
            "reference_p_raw": expected["p_paired"], "recomputed_p_raw": p,
            "difference": p - expected["p_paired"]}
        self.res["content_reproduction"]["passed"] = all(
            self.res["content_reproduction"][k]["match_4dp"] for k in comparisons)
        print(f"CONTENT REPRODUCTION: {self.res['content_reproduction']}", flush=True)


    @staticmethod
    def wilcox(d):
        if np.all(np.asarray(d) == 0):
            return 1.0
        return float(wilcoxon(d, alternative="two-sided", zero_method="wilcox",
                              correction=False, method="auto").pvalue)

    def compute_contrasts(self):
        out = {}
        for name, (left, right) in CONTRASTS.items():
            if left not in self.res["models"] or (right and right not in self.res["models"]):
                out[name] = {"status": "unavailable", "family_size": len(CONTRASTS)}
                continue
            d = self.values(left) - (self.values(right) if right else 0.5)
            out[name] = {"status": "complete", "left": left, "right": right or 0.5,
                         "delta_mean": float(d.mean()), "ci95": self.ci(d),
                         "per_reader_delta": dict(zip(self.readers, d.tolist())),
                         "wilcoxon_p_raw": self.wilcox(d), "family_size": len(CONTRASTS)}
        ordered = sorted(out, key=lambda n: out[n].get("wilcoxon_p_raw", 1.0))
        prev = 0.0
        for i, name in enumerate(ordered):
            prev = max(prev, min(1.0, (len(CONTRASTS) - i) * out[name].get("wilcoxon_p_raw", 1.0)))
            if out[name]["status"] == "complete":
                out[name]["p_holm"] = prev
        self.res["contrasts"] = out


def fit_controls(analysis):
    if not analysis.reproduction_gate():
        raise ValueError("Fixed-model means differ at four decimal places in this environment")
    analysis.run_model("eeg3gaze9_lr", "eeg3gaze9")
    analysis.run_model("difficulty")
    analysis.run_model("gaze9_difficulty_lr", "gaze9", difficulty=True)
    analysis.check_content_reproduction()
    analysis.run_model("demeaned_gaze9_difficulty_lr", "demeaned_gaze9", difficulty=True)
    analysis.run_model("demeaned_gaze9_lr", "demeaned_gaze9")
    for feature, difficulty in [("gaze9", False), ("both", False), ("eeg3gaze9", False),
                                ("eeg128", False), ("demeaned_gaze9", True)]:
        name = "tuned_" + feature + ("_difficulty" if difficulty else "") + "_lr"
        analysis.run_model(name, feature, tuned=True, difficulty=difficulty)
    for feature in ("gaze9", "both"):
        analysis.run_model("tuned_" + feature + "_gb", feature, kind="gb", tuned=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true", help="repeat all outer and inner fits")
    args = parser.parse_args()
    analysis = Analysis(pd.read_csv(RESULTS / "roamm/roamm_page_features.csv"))
    with threadpool_limits(limits=1), ThreadPoolExecutor(max_workers=7) as pool:
        analysis.gb_pool = pool
        if args.refit:
            fit_controls(analysis)
        else:
            analysis.res["models"] = read_result("roamm/controls.json")["models"]
        analysis.compute_contrasts()
    write_result("roamm/controls.json", analysis.res)


if __name__ == "__main__":
    main()
