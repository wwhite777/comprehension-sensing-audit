"""Recalculate ZuCo reader and seed summaries, chance tests and policy sensitivities."""
from itertools import combinations

import numpy as np
from scipy.stats import wilcoxon

from archive_paths import read_archived_result as read_result, write_result

SEEDS = [42, 123, 7, 2026, 31415]
DRAWS = 10000


def interval(values, rng, readers_first=False):
    """Cross the sampled readers and seeds within each draw, keeping their draw order."""
    a = np.asarray(values, dtype=float)
    if a.ndim == 1:
        draws = a[rng.integers(len(a), size=(DRAWS, len(a)))].mean(axis=1)
    else:
        seeds, readers = a.shape
        draws = np.empty(DRAWS)
        for i in range(DRAWS):
            if readers_first:
                r = rng.integers(readers, size=readers)
                s = rng.integers(seeds, size=seeds)
            else:
                s = rng.integers(seeds, size=seeds)
                r = rng.integers(readers, size=readers)
            draws[i] = a[np.ix_(s, r)].mean()
    return np.percentile(draws, [2.5, 97.5]).tolist()


def holm(p_values):
    ordered = sorted(p_values, key=p_values.get)
    adjusted = {}
    largest = 0
    for i, key in enumerate(ordered):
        largest = max(largest, (len(ordered) - i) * p_values[key])
        adjusted[key] = min(1, largest)
    return adjusted


def chance(vector):
    return float(wilcoxon(vector - 0.5, alternative="two-sided", zero_method="wilcox",
                          correction=False, method="auto").pvalue)


def main():
    labels = read_result("labels_corrected/corrected_labels.json")["labels"]
    readers = sorted(labels)
    observed = np.array([r not in ("YMS", "YRH") for r in readers])
    assembly = ("tempered", "vanilla", "masked_mlp", "tempered_kl0", "vanilla_kl0",
                "tempered_kl01", "tempered_klanneal")
    bounds = read_result("r4/equivalence.json")["zuco_upper_bounds"]
    matrices = {}
    for name in assembly:
        matrices[name] = np.array([read_result(f"r1/neural/{name}_seed{s}/unified_eval.json")
                                   ["auc_per_fold"] for s in SEEDS])
    classical = read_result("r1/sklearn.json")
    for name, model in classical.items():
        if "per_subject" in model:
            matrices[name] = np.array([model["per_subject"][r] for r in readers])
    gru_runs = [read_result("e6_wordgru_corrected/e6_results" +
                            ("" if s == 42 else f"_seed{s}") + ".json") for s in SEEDS]
    matrices["word_gru"] = np.array([[run["per_subject"][r] for r in readers] for run in gru_runs])

    summary = {}
    raw = {}
    historical = np.random.default_rng(42)
    for name, a in matrices.items():
        reader_means = a.mean(axis=0) if a.ndim == 2 else a
        if name == "word_gru":
            original = interval(a, np.random.default_rng(42), readers_first=True)
        else:
            original = interval(a, historical)
        np.testing.assert_allclose(original, bounds[name]["ci95"], rtol=0, atol=1e-12)
        summary[name] = {
            "mean_18": float(a.mean()), "ci95_original": original,
            "mean_16": float(a[..., observed].mean()),
            "ci95_16": interval(a[..., observed], np.random.default_rng(0)),
            "reader_sd": float(reader_means.std()), "p_raw_18": chance(reader_means),
        }
        if a.ndim == 2:
            summary[name]["seed_sd"] = float(a.mean(axis=1).std())
        if name in assembly:
            raw[name] = chance(reader_means[observed])
    adjusted = holm(raw)
    for name in raw:
        summary[name].update(p_raw_16=raw[name], p_holm_16=adjusted[name])
    vaes = [key for key in assembly if key != "masked_mlp"]
    contrasts = {f"{a} minus {b}": float(wilcoxon(matrices[a].mean(axis=0) -
                 matrices[b].mean(axis=0)).pvalue) for a, b in combinations(vaes, 2)}

    policies = read_result("r5/online_burden.json")["zuco"]["matched"]["budget_10"]
    failures = np.array([sum(v == 0 for v in labels[r].values()) for r in readers])
    n = np.array([len(labels[r]) for r in readers])
    material = np.array([policies["difficulty"]["per_reader_precision"][r] for r in readers])
    policy_rows = {}
    for name, block in policies.items():
        precision = np.array([block["per_reader_precision"][r] for r in readers])
        measures = {"precision": precision, "failure_base_rate": failures / n,
                    "coverage": precision * np.maximum(1, np.round(n * .1)) / failures,
                    "lift_vs_base": precision - failures / n, "lift_vs_content": precision - material}
        policy_rows[name] = {key: {"mean_16": float(v[observed].mean()),
                                   "ci95_16": interval(v[observed], np.random.default_rng(0))}
                             for key, v in measures.items()}
    model_results = {}
    for name in assembly:
        row = summary[name]
        model_results[name] = {
            "n_seeds": len(SEEDS), "mean": row["mean_18"], "seed_sd_of_means": row["seed_sd"],
            "reader_sd_of_seedavg": row["reader_sd"], "hier_ci95": row["ci95_original"],
            "wilcoxon_p_seedavg": row["p_raw_18"],
        }
    write_result("r1/r1_neural_assembly.json", model_results)
    gru = summary["word_gru"]
    write_result("e6_wordgru_corrected/five_seed_summary.json", {
        "seed_means": matrices["word_gru"].mean(axis=1).tolist(),
        "seed_avg_reader_auc_mean": gru["mean_18"], "hier_ci95": gru["ci95_original"],
        "wilcoxon_p_seedavg": gru["p_raw_18"],
    })
    write_result("zuco/recomputed_statistics.json", {"configuration": summary, "policies": policy_rows,
                 "vae_pairwise_p_holm": holm(contrasts)})


if __name__ == "__main__":
    main()
