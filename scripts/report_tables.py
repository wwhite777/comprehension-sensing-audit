"""Export numerical table cells from the scientific records as tab-separated values.

Floating-point estimates retain the precision of their source records. Empty
fields mean that the corresponding quantity was unavailable or inapplicable.
"""
import argparse
import csv
from collections import Counter
from statistics import mean
import sys

from archive_paths import read_archived_result as read_result


def record(name):
    return read_result(name + ".json")


def tabulate(number):
    if number == "cohorts":
        yield ["population", "field", "value"]
        for filename in ["release", "derived"]:
            for pop, row in record("cohorts/" + filename).items():
                if isinstance(row, dict):
                    for field, value in row.items():
                        yield [pop, field, value]
        return

    if number == "1":
        yield ["corpus", "unit", "readers", "items", "trials", "percent_correct", "validation"]
        labels = record("labels_corrected/corrected_labels")["labels"]
        runs = record("roamm/label_audit")["runs"]
        keys = record("onestop/item_keys")
        values = [v for answers in labels.values() for v in answers.values()]
        yield ["ZuCo", "sentence", len(labels), len(set.union(*(set(a) for a in labels.values()))),
               len(values), 100 * mean(values), "leave one reader out"]
        yield ["ROAMM", "page", len({r["sub"] for r in runs}), record("plots/figure_values")["counts"][1]["items"],
               sum(r["n_pages_assembled"] for r in runs), 100 * mean(r["recomputed"] for r in runs),
               "leave one reader out"]
        pop = keys["population"]
        yield ["OneStop", "paragraph version", pop["n_readers"], keys["key_audit"]["n_unique_with_level"],
               pop["n_trials"], pop["label_mean"] * 100, "ten reader groups"]
        return
    if number == "2":
        yield ["term", "meaning"]
        yield from record("protocol/glossary").items()
        return
    if number in ("S-3", "S-4"):
        yield ["result", "record", "qualification"]
        yield from record("protocol/provenance")[number]
        return

    if number in ("3", "S-1"):
        bounds = record("r4/equivalence")["zuco_upper_bounds"]
        classical = record("r1/sklearn")
        neural = record("r1/r1_neural_assembly")
        gru = record("e6_wordgru_corrected/five_seed_summary")
        reduced = {r["model"]: r for r in record("zuco/reader_sensitivity")["a_zuco_auc"]}
        exploratory = ("vanilla_kl0", "tempered_kl0", "tempered_kl01", "tempered_klanneal")
        order = [k for k in classical if k in bounds] + ["masked_mlp", "vanilla", "tempered", *exploratory, "word_gru"]
        yield ["model", "seeds", "designation", "mean_18", "ci_low", "ci_high", "upper_below_0.60",
               "chance_p_classical_Holm_or_neural_raw", "mean_16", "low_16", "high_16"]
        for k in order:
            if number == "3" and k in exploratory[:-1]:
                continue
            p = (classical[k]["p_vs_chance_holm"] if k in classical else
                 (neural.get(k, gru)["wilcoxon_p_seedavg"]))
            a = bounds[k]
            b = reduced[k]["gaze_observed_16"]
            yield [k, 1 if k in classical else 5, "exploratory" if k in exploratory else "primary",
                   a["mean"], *a["ci95"], a["ci95"][1] < .60, p, b["mean"], *b["ci95"]]
        return
    if number == "4":
        yield ["corpus", "predictor_or_contrast", "estimate", "ci_low", "ci_high", "p"]
        r = record("r2/r2_results")
        for name in ["item_difficulty_baseline", "sentence_length_baseline"]:
            a = r["zuco"][name]
            yield ["ZuCo", name, a["auc_mean"], None, None, a["p_vs_chance"]]
        gru = record("e6_wordgru_corrected/five_seed_summary")
        yield ["ZuCo", "word_gru", gru["seed_avg_reader_auc_mean"], None, None, gru["wilcoxon_p_seedavg"]]
        sensitivity = record("zuco/reader_sensitivity")
        a = next(r for r in sensitivity["a_zuco_auc"] if r["model"] == "word_gru")["gaze_observed_16"]
        yield ["ZuCo", "word_gru_observed_gaze", a["mean"], *a["ci95"], None]
        for name in ["difficulty_baseline", "gaze_lr"]:
            a = r["roamm"][name]
            yield ["ROAMM", name, a["auc_mean"], None, None, a["p_vs_chance"]]
        a = sensitivity["c_roamm_gaze_plus_difficulty"]["combined_auc"]
        yield ["ROAMM", "gaze_plus_difficulty", a["mean"], *a["ci95"], None]
        a = r["roamm"]["gaze_plus_difficulty_vs_difficulty"]
        yield ["ROAMM", "combined_minus_difficulty", a["delta_mean"], None, None, a["p_paired"]]
        stages = record("onestop/practice")["inferences"]
        for key in ["difficulty_baseline_readerCV", "gaze_readerCV", "pooled_gb", "gaze_itemgrouped",
                    "gaze_itemgrouped_without_practice", "gaze_vs_difficulty_paired"]:
            omitted = key.endswith("_without_practice")
            a = stages["unique_without_practice" if omitted else "unique_with_practice"][key.removesuffix("_without_practice")]
            yield ["OneStop", key, a["estimate"], *a["ci95"], a["p_raw"]]
        return
    if number == "5":
        a = record("zuco/variability")
        yield ["models", "seed_sd_min", "seed_sd_max", "reader_sd_min", "reader_sd_max"]
        yield ["corrected neural configurations", *a["seed_sd_range"], *a["reader_sd_range"]]
        yield ["word_gru", a["gru_seed_sd"], a["gru_seed_sd"], a["gru_reader_sd"], a["gru_reader_sd"]]
        return
    if number == "6":
        ro = record("roamm/roamm_loso_results")
        yield ["model", "mean_auc", "reader_sd", "chance_p", "adjustment"]
        for k, a in ro["models"].items():
            yield [k, a["auc_mean"], a["auc_std"], a["p_vs_chance_holm"], "Holm over six fixed models"]
        a = ro["temporal_gru"]
        yield ["temporal_gru", a["auc_mean"], a["auc_std"], a["p_vs_chance"], "unadjusted"]
        return
    if number in ("7", "S-7"):
        records = record("roamm/" + ("controls" if number == "7" else "ratio_floor"))["contrasts"]
        yield ["contrast", "ratio_definition", "delta", "ci_low", "ci_high", "p_raw", "p_holm"]
        for name, a in records.items():
            defs = [("frozen", a)] if number == "7" else [("frozen", a["frozen"]), ("unfloored", a)]
            for definition, d in defs:
                yield [name, definition, d["delta_mean"], *d["ci95"], d["wilcoxon_p_raw"], d["p_holm"]]
        return
    if number == "8":
        ro, one = record("roamm/roamm_loso_results"), record("onestop/onestop_results")
        yield ["corpus", "temporal_auc", "pooled_auc"]
        yield ["ROAMM", ro["temporal_gru"]["auc_mean"], ro["models"]["gaze9_lr"]["auc_mean"]]
        yield ["OneStop", one["temporal_gru"]["per_participant_auc_mean"], one["pooled_lr"]["per_participant_auc_mean"]]
        return
    if number == "9":
        a = record("workload/ladder")
        learned = a["learned_per_reader"]
        arithmetic = a["arithmetic_stored_pooled"]
        linear = a["linear_per_reader"]
        yield ["input", "tempered", "vanilla", "masked_mlp", "pooled_arithmetic_r", "reader_mean_fitted_r"]
        for i, (name, key, lin) in enumerate([("all", "L0_copy", None), ("components", "L1_from_theta_alpha",
                  "L1_meantheta_meanalpha_to_target"), ("disjoint", "L3_cross_channel", "L3_inputch_to_disjoint_target")]):
            yield [name, learned["tempered"][i], learned["vanilla"][i] if i < 2 else None,
                   learned["masked_mlp"][i], arithmetic[key], linear.get(lin)]
        return
    if number in ("10", "11"):
        r = record("r5/online_burden")
        matched = number == "10"
        if matched:
            yield ["corpus", "policy", "precision", "low", "high", "lift_vs_base", "coverage", "vs_material", "low", "high"]
        else:
            yield ["corpus", "policy", "achieved", "precision", "same_reader_base", "prompted", "eligible"]
        for corpus in ["roamm", "zuco"]:
            for policy, a in r[corpus]["matched" if matched else "transfer"]["budget_10"].items():
                if matched:
                    yield [corpus, policy, a["precision_mean"], *a["precision_ci"], a["lift_vs_base_mean"],
                           a["coverage_mean"], a["lift_vs_content_mean"], *a["lift_vs_content_ci"]]
                    if corpus == "zuco" and policy == "gaze":
                        rows = record("zuco/reader_sensitivity")["a_zuco_matched_policy"]
                        b = {v["metric"]: v["gaze_observed_16"] for v in rows if v["policy"] == policy}
                        yield [corpus, "gaze_observed_16", b["precision"]["mean"], *b["precision"]["ci95"],
                               b["lift_vs_base"]["mean"], b["coverage"]["mean"], b["lift_vs_content"]["mean"],
                               *b["lift_vs_content"]["ci95"]]
                else:
                    yield [corpus, policy, a["achieved_budget_mean"], a["precision_mean_prompted"],
                           a["base_rate_same_population"], a["n_prompted"], a["n_eligible"]]
        return
    if number == "S-2":
        yield ["model", "mean_reader_auc", "ci_low", "ci_high"]
        for name, d in record("roamm/controls")["models"].items():
            yield [name, d["auc_mean"], *d["ci95"]]
        return
    if number == "S-5":
        d = record("zuco/reader_sensitivity")["b_reader_eligibility"]
        yield ["corpus", "comparison", "readers", "one_class", "n_below_3", "n_below_4"]
        for a in d["columns"]:
            yield [a["corpus"], a["column"], a["n_scored"], a["n_one_class"], a["n_test_lt_3"], a["n_test_lt_4"]]
        labels = record("labels_corrected/corrected_labels")["labels"]
        vals = [v for k, v in labels.items() if k not in ["YMS", "YRH"]]
        yield ["ZuCo", "reduced reporting set", len(vals), sum(len(set(v.values())) < 2 for v in vals),
               sum(len(v) < 3 for v in vals), sum(len(v) < 4 for v in vals)]
        for a in d["threshold_transfer"]:
            yield [a["corpus"], "transfer " + a["policy"], a["n_eligible"], a["n_one_class"],
                   a["n_test_lt_3"], a["n_test_lt_4"]]
        return
    if number == "S-6":
        yield ["model", "frozen", "low", "high", "unfloored", "low", "high", "reader_delta_min", "median", "max"]
        for name, a in record("roamm/ratio_floor")["model_comparisons"].items():
            d = a["per_reader_auc_delta_summary"]
            yield [name, a["frozen"]["auc_mean"], *a["frozen"]["ci95"], a["sensitivity"]["auc_mean"],
                   *a["sensitivity"]["ci95"], d["min"], d["median"], d["max"]]
        return
    if number == "S-8":
        yield ["model", "p_raw_18", "p_raw_16", "p_holm_16"]
        for name, a in record("zuco/chance_tests")["models"].items():
            yield [name, a["p_raw_18"], a["p_raw_16"], a["p_holm_16"]]
        return
    if number in ("S-9", "S-10"):
        rows = record("onestop/item_keys")["comparisons"]
        if number == "S-9":
            yield ["key", "metric", "short_key", "low", "high", "revised", "low", "high", "paired_shift", "low", "high"]
            for a in rows:
                yield [a["variant"], a["metric"], a["frozen"]["estimate"], *a["frozen"]["ci95"],
                       a["unique"]["estimate"], *a["unique"]["ci95"], a["delta_unique_minus_frozen"], *a["delta_ci95"]]
        else:
            yield ["key", "metric", "p_short", "p_revised", "p_holm", "sign_short", "sign_revised",
                   "threshold_short", "threshold_revised", "same_raw_decision", "same_conclusion"]
            for a in rows:
                old, new = a["frozen"], a["unique"]
                yield [a["variant"], a["metric"], old["p_raw"], new["p_raw"], None, old["ci_sign"],
                       new["ci_sign"], old["threshold_class_0_60"], new["threshold_class_0_60"],
                       a["raw_decision_unchanged"], a["conclusion_unchanged"]]
        return
    if number == "S-11":
        d = record("onestop/item_keys")["key_audit"]
        yield ["key", "identities_per_old_label", "number_of_old_labels"]
        for key in ["with_level", "without_level"]:
            for a in d["distribution_" + key]:
                yield [key, a["unique_paragraphs_per_frozen_label"], a["n_frozen_labels"]]
        return
    if number == "S-12":
        d = record("onestop/item_keys")["leakage"]
        yield ["fold", "training", "held_out", "full_key_overlap", "level_pooled_overlap"]
        for a in [*d["folds"], d["totals"]]:
            yield [a.get("fold", "all"), a.get("train_trials"), a["held_out_trials"],
                   a["same_unique_key_in_training_trials"], a["same_without_level_key_in_training_trials"]]
        return
    if number == "S-13":
        d = record("onestop/practice")["inferences"]
        yield ["population", "metric", "estimate", "low", "high", "p_raw", "interval_sign", "threshold_class", "reject_raw"]
        for key in ["unique_with_practice", "unique_without_practice"]:
            for name, a in d[key].items():
                if a is None:
                    yield [key, name, None, None, None, None, None, None, None]
                else:
                    yield [key, name, a["estimate"], *a["ci95"], a["p_raw"], a["ci_sign"],
                           a["threshold_class_0_60"], a["reject_raw_0_05"]]
        return
    if number == "S-14":
        yield ["metric", "shift", "same_ci_sign", "same_threshold_class", "same_raw_decision"]
        for a in record("onestop/practice")["comparisons"]:
            if a["comparison"] == "practice_exclusion":
                yield [a["metric"], a.get("estimate_after_minus_before"), a["ci_sign_unchanged"],
                       a["threshold_class_unchanged"], a["raw_decision_unchanged"]]
        return
    raise ValueError(f"Unknown table {number}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", help="main table number, supplement identifier such as S-6, or cohorts")
    parser.add_argument('--historical', action='store_true', help='use the earlier table numbering and estimates')
    args = parser.parse_args()
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if args.historical:
        output.writerows(tabulate(args.table))
    else:
        from archive_paths import RESULTS
        number = "1" if args.table == "cohorts" else args.table
        tables = RESULTS / "tables"
        files = {path.stem: path for path in tables.glob("*.tsv")}
        if number not in files:
            parser.error("unknown table " + number)
        with files[number].open(newline="") as table:
            output.writerows(csv.reader(table, delimiter="\t"))
