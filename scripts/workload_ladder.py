"""Recompute the reader-averaged workload correlations in Table 9."""
from statistics import mean
from archive_paths import read_result, write_result


def main():
    learned = {}
    for model in ("tempered", "vanilla", "masked_mlp"):
        rows = read_result(f"workload/{model}.json")
        learned[model] = []
        for rung in ("full", "no_ratios", "disjoint"):
            if rung not in rows:
                continue
            scores = rows[rung]
            values = (scores["wl_r_per_reader"].values() if rung == "full"
                      else scores["wl_r_per_fold"])
            learned[model].append(mean(values))
    controls = read_result("l5_trivial/l5_results.json")
    write_result("workload/ladder.json", {
        "learned_per_reader": learned,
        "linear_per_reader": {name: mean(row["r_per_fold"])
                              for name, row in controls["linreg_2param"].items()},
        "arithmetic_stored_pooled": controls["arith"],
    })


if __name__ == "__main__":
    main()
