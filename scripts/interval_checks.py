"""Repeat independent reader resampling and the word-GRU upper-endpoint sensitivity."""
import argparse
import csv
from collections import defaultdict

import numpy as np

from archive_paths import RESULTS, read_archived_result as read_result, write_result
from reader_sensitivity import DRAWS, SEEDS, interval


def selection():
    labels = read_result("labels_corrected/corrected_labels.json")["labels"]
    base = {"zuco": {r: 1 - np.mean(list(a.values())) for r, a in labels.items()}}
    pages = defaultdict(list)
    with (RESULTS / "roamm/roamm_page_features.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            pages[row["sub"]].append(1 - int(row["label"]))
    base["roamm"] = {r: np.mean(v) for r, v in pages.items()}
    result = {}
    records = read_result("r5/online_burden.json")
    for corpus, bases in base.items():
        policies = records[corpus]["matched"]["budget_10"]
        readers = sorted(bases)
        material = np.array([policies["difficulty"]["per_reader_precision"][r] for r in readers])
        prevalence = np.array([bases[r] for r in readers])
        for name, policy in policies.items():
            precision = np.array([policy["per_reader_precision"][r] for r in readers])
            count = np.array([len(labels[r]) if corpus == "zuco" else len(pages[r]) for r in readers])
            coverage = precision * np.maximum(1, np.round(0.1 * count)) / np.rint(prevalence * count)
            measures = {"precision": precision, "coverage": coverage,
                        "lift_vs_base": precision - prevalence, "lift_vs_content": precision - material}
            result[f"{corpus}/{name}"] = {key: interval(values, np.random.default_rng(7))
                                           for key, values in measures.items()}
    return result


def upper_endpoint_range():
    rows = []
    for seed in SEEDS:
        suffix = "" if seed == 42 else f"_seed{seed}"
        rows.append(read_result(f"e6_wordgru_corrected/e6_results{suffix}.json")["per_fold_qa_auc"])
    matrix = np.asarray(rows)
    seeds, readers = matrix.shape
    high = []
    draw = np.arange(DRAWS)
    for stream in range(500):
        rng = np.random.default_rng(stream)
        s = rng.integers(seeds, size=(DRAWS, seeds))
        r = rng.integers(readers, size=(DRAWS, readers))
        scount = np.zeros((DRAWS, seeds))
        rcount = np.zeros((DRAWS, readers))
        np.add.at(scount, (np.repeat(draw, seeds), s.ravel()), 1)
        np.add.at(rcount, (np.repeat(draw, readers), r.ravel()), 1)
        means = np.einsum("ds,sr,dr->d", scount, matrix, rcount) / (seeds * readers)
        high.append(np.percentile(means, 97.5))
    return [min(high), max(high)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--streams", action="store_true", help="also repeat all 500 word-GRU streams")
    args = parser.parse_args()
    result = {"matched_selection": selection()}
    if args.streams:
        result["word_gru_upper_range"] = upper_endpoint_range()
    write_result("interval_checks.json", result)
