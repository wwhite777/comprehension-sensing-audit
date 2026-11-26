#!/usr/bin/python3
"""Verify published summaries from derived labels, reader scores and held-out item folds."""
import csv
import math
from collections import Counter, defaultdict
from statistics import mean

from archive_paths import RESULTS, read_result, read_archived_result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(actual, expected, name):
    require(math.isclose(actual, expected, abs_tol=1e-12, rel_tol=0), name)


def check_labels():
    record = read_result("labels_corrected/corrected_labels.json")
    reference = record["audit"]
    labels = record["labels"]
    require(set(labels) == set(reference), "ZuCo reader identifiers")
    exact = 0
    for reader, answers in labels.items():
        accuracy = 100 * mean(answers.values())
        require(len(answers) == reference[reader]["n"], f"{reader} label count")
        require(abs(accuracy - reference[reader]["published"]) <= 0.5, f"{reader} accuracy gate")
        exact += round(accuracy, 2) == reference[reader]["published"]
    correct = sum(sum(answers.values()) for answers in labels.values())
    n = sum(map(len, labels.values()))
    require((len(labels), n, n - correct, exact) == (18, 828, 113, 17), "ZuCo label census")
    print(f"ZuCo labels: {n} answers, {n-correct} errors, {exact}/{len(labels)} exact two-decimal matches")

    pages = defaultdict(list)
    with (RESULTS / "roamm/roamm_page_features.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            pages[row["sub"], int(row["run"])].append(int(row["label"]))
    runs = read_result("roamm/label_audit.json")["runs"]
    require(set(pages) == {(r["sub"], r["run"]) for r in runs}, "ROAMM run identifiers")
    for row in runs:
        values = pages[row["sub"], row["run"]]
        close(mean(values), row["published_story_accuracy"], "ROAMM run accuracy")
        require(len(values) == row["n_pages_assembled"], "ROAMM run size")
    print(f"ROAMM labels: {len(runs)}/{len(pages)} run accuracies match")


def paragraph_overlap():
    counts = read_result("onestop/version_counts.json")
    folds = read_result("onestop/item_keys.json")["folds"]["unique_with_level"]["item_folds"]
    seen = Counter()
    summaries = []
    for fold in folds:
        test = set(fold["test_items"])
        seen.update(test)
        train_paragraphs = {key.rsplit("_", 1)[0] for key in counts.keys() - test}
        held = sum(counts[k] for k in test)
        overlap = sum(counts[k] for k in test if k.rsplit("_", 1)[0] in train_paragraphs)
        require(held == fold["test_trials"], "OneStop fold size")
        summaries.append(dict(fold=fold["fold"], held_out_trials=held, other_level_in_training=overlap))
    require(seen == Counter({key: 1 for key in counts}), "Paragraph-version fold assignment")
    require(summaries == read_result("onestop/overlap.json")["folds"], "OneStop fold overlap")
    return sum(x["other_level_in_training"] for x in summaries), sum(counts.values())


def check_article_pages():
    rekey = read_result("roamm/results_rekey.json")
    primary = rekey["C0"]
    with (RESULTS / "roamm/keymap.csv").open(newline="") as f:
        keys = list(csv.DictReader(f))
    with (RESULTS / "roamm/roamm_page_features.csv").open(newline="") as f:
        features = list(csv.DictReader(f))
    join = rekey["join"]
    require(len(keys) == len(features) == join["n_joined"] == 2200, "article-page join size")
    require(join["unmatched_local"] == join["unmatched_public"] == join["duplicate_keys"] == 0,
            "recorded join discrepancies")
    items = defaultdict(dict)
    for page, row in zip(keys, features):
        require(all(page[k] == row[k] for k in ("sub", "run", "page")), "feature-row linkage")
        item = (page["reading"], page["page"])
        require(row["sub"] not in items[item], "duplicate reader on article page")
        items[item][row["sub"]] = int(row["label"])
    readers = set(primary["models"]["difficulty"]["per_reader"])
    require(len(readers) == 44 and len(items) == 50, "crossed design size")
    require(all(set(answers) == readers for answers in items.values()), "article-page coverage")
    trials = defaultdict(list)
    for answers in items.values():
        total = sum(answers.values())
        for reader, correct in answers.items():
            # Every item has 43 donors, so their count and their rate rank identically.
            trials[reader].append((total - correct, correct))
    with (RESULTS / "roamm/per_reader_rekey.csv").open(newline="") as f:
        primary_rows = [r for r in csv.DictReader(f) if r["encoding"] == "C0"]
    rows = {r["reader"]: r for r in primary_rows}
    require(len(primary_rows) == len(rows) == 44 and set(rows) == readers, "primary reader export")
    for reader, row in rows.items():
        yes = [score for score, hit in trials[reader] if hit]
        no = [score for score, hit in trials[reader] if not hit]
        auc = mean((a > b) + 0.5 * (a == b) for a in yes for b in no)
        close(auc, float(row["auc_difficulty"]), reader + " held-out difficulty")
        require(int(row["n"]) == 50 and int(row["errors"]) == len(no), "reader trial counts")
        require(int(row["flags_per_policy"]) == 5, "five flags per reader")
    print("ROAMM article-page linkage: 2,200 trials, 44 readers, 50 shared items")
    for model, expected in [("difficulty", 0.725), ("gaze9_lr", 0.579)]:
        summary = primary["models"][model]
        for r in readers:
            close(float(rows[r]["auc_" + model]), summary["per_reader"][r], model + " reader AUC")
        close(mean(summary["per_reader"].values()), summary["auc_mean"], model + " mean AUC")
        require(round(summary["auc_mean"], 3) == expected, model + " published AUC")
    difficulty = primary["models"]["difficulty"]
    require([round(x, 3) for x in difficulty["ci95"]] == [0.707, 0.743], "difficulty interval")
    print(f"ROAMM difficulty {difficulty['auc_mean']:.3f} [{difficulty['ci95'][0]:.3f}, "
          f"{difficulty['ci95'][1]:.3f}]; gaze {primary['models']['gaze9_lr']['auc_mean']:.3f}")
    family = sorted(primary["family"].items(), key=lambda pair: pair[1]["wilcoxon_p_raw"])
    require(len(family) == 8, "paired Holm family size")
    cumulative = 0.0
    for i, (name, rec) in enumerate(family):
        delta = {r: float(rows[r]["frozen_" + name]) for r in readers}
        for r in readers:
            close(delta[r], rec["per_reader_delta"][r], name + " reader contrast")
        close(mean(delta.values()), rec["delta_mean"], name)
        cumulative = min(1.0, max(cumulative, (8-i) * rec["wilcoxon_p_raw"]))
        close(cumulative, rec["p_holm"], name + " Holm p")
    added = primary["family"]["gaze9_difficulty_lr_minus_difficulty"]
    close(mean(float(r["auc_gaze9_difficulty_lr"])-float(r["auc_difficulty"]) for r in rows.values()),
          added["delta_mean"], "paired fixed gaze increment")
    headline("Adding gaze, paired AUC", added["delta_mean"], added["ci95"], (-0.002, -0.014, 0.008))
    close(added["p_holm"], 1.0, "published adjusted test")
    for policy, expected in [("gaze", (-0.136, -0.218, -0.050)),
                             ("gaze_plus_difficulty", (0.041, -0.009, 0.091))]:
        summary = primary["selection"][policy]
        for r, row in rows.items():
            for pol in ("difficulty", policy):
                precision = float(row[pol+"_precision"])
                close(precision, primary["selection"][pol]["per_reader_precision"][r], pol + " hits per flag")
                close(5*precision, round(5*precision), pol + " integer hits")
        delta = mean(float(row[policy+"_precision"])-float(row["difficulty_precision"]) for row in rows.values())
        close(delta, summary["lift_vs_content_mean"], policy + " paired precision")
        headline("Five flags, " + policy + " minus difficulty", delta, summary["lift_vs_content_ci"], expected)
    for policy, number in [("difficulty", 44), ("gaze", 33), ("gaze_plus_difficulty", 44)]:
        transfer = primary["transfer"][policy]
        require(transfer["n_eligible"] == 44 and transfer["n_prompted"] == number, policy + " prompted population")
        if policy != "gaze":
            counts = [int(row["transfer_"+policy+"_flagged"]) for row in rows.values()]
            require(sum(n > 0 for n in counts) == number, policy+" reader flags")
    print("Eight paired Holm tests; transferred cutoffs flag 44/44, 33/44 and 44/44 readers.")


def headline(label, estimate, interval, expected):
    values = (estimate, *interval)
    require(tuple(round(x, 3) for x in values) == expected, label + " published estimate and interval")
    print(f"{label}: {estimate:+.3f} [{interval[0]:+.3f}, {interval[1]:+.3f}]")



def check_historical():
    controls = read_archived_result("roamm/controls.json")
    for name, contrast in controls["contrasts"].items():
        left = controls["models"][contrast["left"]]["per_reader"]
        right = contrast["right"]
        baseline = controls["models"][right]["per_reader"] if isinstance(right, str) else dict.fromkeys(left, right)
        require(left.keys() == baseline.keys(), name + " reader set")
        close(mean(left[s] - baseline[s] for s in left), contrast["delta_mean"], name)
    increment = controls["contrasts"]["gaze9_difficulty_lr_minus_difficulty"]
    print(f"ROAMM fixed gaze + difficulty minus difficulty: {increment['delta_mean']:+.3f} AUC")

    for corpus, policies in read_archived_result("r5/online_burden.json").items():
        if corpus == "protocol":
            continue
        policy = policies["matched"]["budget_10"]
        gaze = policy["gaze"]["per_reader_precision"]
        material = policy["difficulty"]["per_reader_precision"]
        delta = mean(gaze[r] - material[r] for r in gaze)
        close(delta, policy["gaze"]["lift_vs_content_mean"], corpus + " precision difference")
        print(f"{corpus}: gaze minus material precision {delta:+.3f}")


def main(historical=False):
    check_labels()
    bounds = read_archived_result("r4/equivalence.json")["zuco_upper_bounds"]
    gru = read_result("e6_wordgru_corrected/five_seed_summary.json")
    cis = [x["ci95"] for x in bounds.values()]
    require(bounds["word_gru"]["ci95"] == gru["hier_ci95"], "Word-GRU interval")
    require(len(cis) == 14 and sum(ci[1] < 0.60 for ci in cis) == 9, "Pointwise threshold count")
    diff = read_archived_result("r2/r2_results.json")["zuco"]["item_difficulty_baseline"]
    close(mean(diff["per_fold"]), diff["auc_mean"], "ZuCo sentence difficulty")
    print(f"ZuCo material AUC {diff['auc_mean']:.3f}; word-gaze GRU {gru['seed_avg_reader_auc_mean']:.3f}")

    overlap, total = paragraph_overlap()
    print(f"OneStop: {overlap:,}/{total:,} held-out trials share a paragraph across levels")
    if historical:
        check_historical()
    else:
        check_article_pages()
        zuco = read_archived_result("r5/online_burden.json")["zuco"]["matched"]["budget_10"]
        diff = mean(p - zuco["difficulty"]["per_reader_precision"][r]
                    for r, p in zuco["gaze"]["per_reader_precision"].items())
        close(diff, zuco["gaze"]["lift_vs_content_mean"], "ZuCo selection")
        headline("ZuCo gaze minus difficulty precision", diff, zuco["gaze"]["lift_vs_content_ci"],
                 (-0.256, -0.378, -0.144))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--historical", action="store_true", help="check the earlier position-key analysis")
    main(parser.parse_args().historical)
