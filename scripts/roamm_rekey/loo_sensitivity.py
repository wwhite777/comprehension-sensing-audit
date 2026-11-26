#!/usr/bin/env python3
"""Replay the ROAMM page controls, then exclude the training reader from page difficulty.

Run from comprehension-sensing-audit, or supply --repo. The input file is read
in place. results.json and per_reader.csv are written in the working directory.
"""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


TABLE_HASH = "acaff395af37ae5a83b4a93d13e9b2406d3c143e69a75a7f626118bc11863dd0"
DIFF = "difficulty"
GAZE = "gaze9_lr"
COMBINED = "gaze9_difficulty_lr"
RESIDUAL = "demeaned_gaze9_difficulty_lr"
NESTED = "tuned_demeaned_gaze9_difficulty_lr"
POLICIES = {"difficulty": DIFF, "gaze": GAZE, "gaze_plus_difficulty": COMBINED}
FITTED = (DIFF, GAZE, COMBINED, RESIDUAL, NESTED)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def selection_module(path):
    # The full driver imports unrelated corpus loaders and creates an output
    # directory. Execute the original ROAMM functions and RNG initializers only.
    tree = ast.parse(path.read_text(), filename=str(path))
    names = {"RNG", "BOOT", "COSTS", "BUDGETS"}
    functions = {"boot_ci", "matched_analysis", "policy_scores"}
    tree.body = [
        node for node in tree.body
        if (isinstance(node, ast.FunctionDef) and node.name in functions)
        or (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id in names)
    ]
    ns = dict(np=np, LogisticRegression=LogisticRegression, StandardScaler=StandardScaler)
    exec(compile(tree, str(path), "exec"), ns)
    # Consume the preceding 5% budget in the published order for both RNGs.
    ns["BUDGETS"] = ns["BUDGETS"][:2]
    assert ns["BUDGETS"] == [0.05, 0.10]
    return ns


def selection(analysis, r5_path, check_original=False):
    ns = selection_module(r5_path)
    scores = {policy: 1 - np.asarray(analysis.res["models"][name]["oof_probabilities_csv_row_order"])
              for policy, name in POLICIES.items()}
    if check_original:
        frame = analysis.df.assign(item=analysis.items)
        readers, direct, _ = ns["policy_scores"](frame, analysis.features["gaze9"],
                                                "label", "sub", "item")
        assert readers == analysis.readers
        for key in scores:
            np.testing.assert_allclose(scores[key], direct[key], atol=1e-12, rtol=0)
        scores = direct
    selected = ns["matched_analysis"](analysis.df, analysis.readers, scores, "label", "sub")
    keys = ("precision_mean", "precision_ci", "lift_vs_content_mean",
            "lift_vs_content_ci", "per_reader_precision")
    return {name: {k: block[k] for k in keys} for name, block in selected["budget_10"].items()}


def comparisons(analysis, matched, family_archive, matched_archive, standalone_ref, standalone_ci):
    checks = {}

    def check(name, observed, reference):
        if isinstance(reference, dict):
            assert set(observed) == set(reference)
            observed, reference = ([a[r] for r in sorted(reference)] for a in (observed, reference))
        diff = np.asarray(observed) - np.asarray(reference)
        error = float(np.max(abs(diff)))
        checks[name] = {"status": "exact" if error == 0 else
                        ("to rounding" if error <= 1e-12 else "not reproduced"),
                        "max_abs_difference": error}
        if diff.ndim <= 1 and diff.size <= 2:
            checks[name].update(observed=observed, reference=reference, difference=diff.tolist())

    for name in FITTED:
        actual, archive = analysis.res["models"][name], family_archive["models"][name]
        for key in ("per_reader", "auc_mean", "ci95"):
            check(f"{name}/{key}", actual[key], archive[key])
    check("gaze/LOSO reader AUC", analysis.res["models"][GAZE]["per_reader"],
          analysis.frozen["models"][GAZE]["per_subject"])
    check("difficulty/R2 reader AUC", analysis.values(DIFF).tolist(),
          analysis.r2["difficulty_baseline"]["per_fold"])
    check("fixed increment/R2 reader difference", (analysis.values(COMBINED)-analysis.values(DIFF)).tolist(),
          analysis.r2["gaze_plus_difficulty_vs_difficulty"]["per_fold_delta"])
    check("fixed increment/R2 signed-rank p",
          analysis.res["contrasts"][COMBINED + "_minus_difficulty"]["wilcoxon_p_raw"],
          analysis.r2["gaze_plus_difficulty_vs_difficulty"]["p_paired"])
    for name, block in analysis.res["contrasts"].items():
        for key in ("per_reader_delta", "delta_mean", "ci95", "wilcoxon_p_raw", "p_holm"):
            check(f"{name}/{key}", block[key], family_archive["contrasts"][name][key])
    for name, block in matched.items():
        for key in block:
            check(f"selection/{name}/{key}", block[key], matched_archive[name][key])
    check("combined/Main Table 4 CI seed 0", standalone_ci, standalone_ref["ci95"])
    for model, name in [(DIFF, "difficulty_baseline"), (GAZE, "gaze_lr")]:
        check(f"{model}/R2 chance p", analysis.wilcox(analysis.values(model) - .5),
              analysis.r2[name]["p_vs_chance"])
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feature_table", type=Path)
    parser.add_argument("--repo", type=Path, default=Path(os.environ.get("REPO_ROOT", ".")),
                        help="comprehension-sensing-audit checkout, default REPO_ROOT or cwd")
    args = parser.parse_args()
    repo = args.repo.resolve()
    os.environ["REPO_ROOT"] = str(repo)
    sys.path.insert(0, str(repo / "scripts"))
    from archive_paths import read_archived_result as read_result
    from audit_roamm_loso import GAZE as LOSO_GAZE, loso
    from roamm_controls import Analysis
    from reader_sensitivity import interval

    path = args.feature_table.resolve()
    if digest(path) != TABLE_HASH:
        raise ValueError("Feature table differs from the T005 frozen SHA-256")
    frame = pd.read_csv(path)
    counts = frame.groupby(["run", "page", "sub"]).size()
    assert counts.eq(1).all() and len(counts) == 44 * 50
    assert frame.groupby("sub").size().eq(50).all()
    assert frame.groupby(["run", "page"]).size().eq(44).all()
    assert set(frame["label"]) == {0, 1} and frame.groupby("sub")["label"].nunique().eq(2).all()
    archive = read_result("roamm/controls.json")
    matched_ref = read_result("r5/online_burden.json")["roamm"]["matched"]["budget_10"]
    standalone_ref = read_result("zuco/reader_sensitivity.json")["c_roamm_gaze_plus_difficulty"]["combined_auc"]
    r5 = repo / "scripts/audit_r5_online_burden.py"

    class OtherReaders(Analysis):
        def difficulty(self, tr, te):
            # There is exactly one observation per reader per page. Removing
            # this row therefore removes this reader's entire contribution.
            _, test_mean = super().difficulty(tr, te)
            y = pd.Series(self.y[tr])
            page = y.groupby(self.items[tr])
            peers = page.transform("count").to_numpy() - 1
            assert (peers > 0).all()
            other_mean = (page.transform("sum").to_numpy() - y.to_numpy()) / peers
            return other_mean, test_mean

    result = {"feature_sha256": TABLE_HASH, "n_readers": 44, "pages_per_reader": 50,
              "flags_per_reader": 5, "bootstrap_draws": 10000,
              "seeds": {"control_AUC_and_paired_contrasts": 42, "standalone_combined_AUC": 0,
                        "selection_ties": 42, "selection_shared_bootstrap": 7},
              "nested_seconds": {}}
    per_reader = pd.DataFrame(index=sorted(frame["sub"].unique()))
    per_reader.index.name = "reader"
    for stage, cls in (("original", Analysis), ("other_readers", OtherReaders)):
        print(f"BEGIN {stage}", flush=True)
        a = cls(frame)
        # Five family contrasts do not use difficulty. Keep their archived
        # reader vectors. Replace every affected model before inference.
        a.res["models"].update(archive["models"])
        models = list(FITTED)
        if stage == "other_readers":
            models.remove(GAZE)
            a.res["models"][GAZE] = reproduced_gaze
        for model in models:
            del a.res["models"][model]
        a.run_model(DIFF)
        if stage == "original":
            a.run_model(GAZE, "gaze9")
            reproduced_gaze = a.res["models"][GAZE]
            independent = loso(frame, LOSO_GAZE, lambda: LogisticRegression(C=1., max_iter=1000))
            assert independent["per_subject"] == reproduced_gaze["per_reader"]
        a.run_model(COMBINED, "gaze9", difficulty=True)
        a.run_model(RESIDUAL, "demeaned_gaze9", difficulty=True)
        start = time.monotonic()
        a.run_model(NESTED, "demeaned_gaze9", tuned=True, difficulty=True)
        result["nested_seconds"][stage] = time.monotonic() - start
        assert sum(result["nested_seconds"].values()) < 1200
        if stage == "original":
            assert a.res["inner_splits"] == archive["inner_splits"]
            assert (a.res["models"][NESTED]["chosen_hyperparameters_per_fold"] ==
                    archive["models"][NESTED]["chosen_hyperparameters_per_fold"])
        else:
            assert a.res["inner_splits"] == archive["inner_splits"]
            np.testing.assert_array_equal(a.res["models"][DIFF]["oof_probabilities_csv_row_order"],
                                          original_difficulty)
        a.compute_contrasts()
        matched = selection(a, r5, check_original=(stage == "original"))
        standalone_ci = interval(a.values(COMBINED), np.random.default_rng(0))
        result[stage] = {
            "models": {name: {key: a.res["models"][name][key]
                              for key in ("auc_mean", "ci95", "per_reader")} for name in FITTED},
            "combined_standalone_ci95_seed0": standalone_ci,
            "contrasts": a.res["contrasts"], "selection": matched,
            "baseline_chance_p": {name: a.wilcox(a.values(name)-.5) for name in (DIFF, GAZE)},
            "chosen_nested_C": a.res["models"][NESTED]["chosen_hyperparameters_per_fold"],
            "convergence_warnings": a.res["convergence_warnings"],
        }
        for name in FITTED:
            per_reader[f"auc_{name}_{stage}"] = a.values(name)
        for name in (COMBINED, RESIDUAL, NESTED):
            per_reader[f"increment_{name}_{stage}"] = a.values(name) - a.values(DIFF)
        for name, block in matched.items():
            prec = pd.Series(block["per_reader_precision"])
            per_reader[f"precision_{name}_{stage}"] = prec
            if name != DIFF:
                material = pd.Series(matched[DIFF]["per_reader_precision"])
                per_reader[f"precision_minus_material_{name}_{stage}"] = prec - material
        if stage == "original":
            original_difficulty = a.res["models"][DIFF]["oof_probabilities_csv_row_order"]
            checks = comparisons(a, matched, archive, matched_ref, standalone_ref, standalone_ci)
            result["reproduction_checks"] = checks
            failures = [key for key, val in checks.items() if val["status"] == "not reproduced"]
            print(f"Reproduction comparisons = {len(checks)}, failures = {failures}", flush=True)
        # Save the baseline and its diagnostics even if the gate stops this run.
        Path("results.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
        ordered = sorted(per_reader, key=lambda c: (c.rsplit("_original",1)[0].rsplit("_other_readers",1)[0],
                                                   c.endswith("_other_readers")))
        per_reader[ordered].to_csv("per_reader.csv", float_format="%.17g")
        if stage == "original" and failures:
            raise RuntimeError(f"Reproduction gate failed: {failures}")
        print(f"END {stage}", flush=True)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
