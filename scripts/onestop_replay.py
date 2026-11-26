"""Recompute OneStop key, practice and pooled estimates from saved reader AUCs."""
import numpy as np

from archive_paths import read_result, write_result
from onestop_item_keys import bootstrap_ci, inference, sensitivity_comparisons, wilcox_p


def main():
    keys = read_result("onestop/item_keys.json")
    practice = read_result("onestop/practice_reader_auc.json")
    if keys["reader_order"] != practice["reader_order"]:
        raise ValueError("Inconsistent reader order between analyses")
    estimates = {k: inference(v) for k, v in keys["analyses"].items()}
    shifts = sensitivity_comparisons(keys["analyses"], estimates)
    estimates["unique_without_practice"] = inference(practice["without_practice"])
    estimates["short_without_practice"] = inference(practice["short_key_without_practice"])
    for stage in ["with_practice_pooled", "without_practice_pooled"]:
        estimates[stage] = {}
        for model, v in practice[stage].items():
            estimates[stage][model] = {"mean": np.mean(v), "ci95": bootstrap_ci(v),
                                        "p_raw": wilcox_p(np.array(v))}
    write_result("onestop/replayed.json", {"estimates": estimates, "key_shifts": shifts})


if __name__ == "__main__":
    main()
