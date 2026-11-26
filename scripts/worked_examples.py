"""Evaluate the illustrative numbers used to explain scoring and policy selection."""
from archive_paths import read_result


if __name__ == "__main__":
    example = read_result("protocol/design.json")["worked_examples"]
    k = max(1, round(0.1 * example["n_trials"]))
    print("Material risk", example["material_training_errors"] / example["training_readers"])
    print("Item-demeaned fixation count", example["observed_fixations"] - example["demeaning_train_mean"])
    print("Sensor error risk", 1 - example["score_correct"])
    print("Risk rank selected", example["risk_rank"] <= k)
    print("Precision", example["selected_errors"] / k, "Coverage", example["selected_errors"] / example["n_errors"])
