#!/usr/bin/python3
"""Verify published summaries from derived labels, reader scores and held-out item folds."""
import csv
import math
from collections import Counter, defaultdict
from statistics import mean

from archive_paths import RESULTS, read_result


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


def main():
    check_labels()
    bounds = read_result("r4/equivalence.json")["zuco_upper_bounds"]
    gru = read_result("e6_wordgru_corrected/five_seed_summary.json")
    cis = [x["ci95"] for x in bounds.values()]
    require(bounds["word_gru"]["ci95"] == gru["hier_ci95"], "Word-GRU interval")
    require(len(cis) == 14 and sum(ci[1] < 0.60 for ci in cis) == 9, "Pointwise threshold count")
    diff = read_result("r2/r2_results.json")["zuco"]["item_difficulty_baseline"]
    close(mean(diff["per_fold"]), diff["auc_mean"], "ZuCo sentence difficulty")
    print(f"ZuCo material AUC {diff['auc_mean']:.3f}; word-gaze GRU {gru['seed_avg_reader_auc_mean']:.3f}")

    controls = read_result("roamm/controls.json")
    for name, contrast in controls["contrasts"].items():
        left = controls["models"][contrast["left"]]["per_reader"]
        right = contrast["right"]
        baseline = controls["models"][right]["per_reader"] if isinstance(right, str) else dict.fromkeys(left, right)
        require(left.keys() == baseline.keys(), name + " reader set")
        close(mean(left[s] - baseline[s] for s in left), contrast["delta_mean"], name)
    increment = controls["contrasts"]["gaze9_difficulty_lr_minus_difficulty"]
    print(f"ROAMM fixed gaze + difficulty minus difficulty: {increment['delta_mean']:+.3f} AUC")

    overlap, total = paragraph_overlap()
    print(f"OneStop: {overlap:,}/{total:,} held-out trials share a paragraph across levels")
    for corpus, policies in read_result("r5/online_burden.json").items():
        if corpus == "protocol":
            continue
        policy = policies["matched"]["budget_10"]
        gaze = policy["gaze"]["per_reader_precision"]
        material = policy["difficulty"]["per_reader_precision"]
        delta = mean(gaze[r] - material[r] for r in gaze)
        close(delta, policy["gaze"]["lift_vs_content_mean"], corpus + " precision difference")
        print(f"{corpus}: gaze minus material precision {delta:+.3f}")


if __name__ == "__main__":
    main()
