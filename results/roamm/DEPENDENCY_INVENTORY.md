# Inputs and dependencies for the ROAMM article-page estimates

The article-page correction applies to quantities that use item identity. Independent sensor scores and results from the other corpora retain their original meaning. `C0` in [the result record](results_rekey.json) denotes the primary out-of-fold training partition.

| Quantity | Input and transformation | Output |
|---|---|---|
| Article identity | Join [derived page features](roamm_page_features.csv) and the OpenNeuro behavioral derivative on reader, run and page. Preserve feature-file order. The projected map has one row per trial. | [keymap.csv](keymap.csv) and `join` |
| Difficulty | Within each fitting partition, group answers by article and page. For training rows use own-answer inclusion (A), reader exclusion (B), or group exclusion (C). For a test reader use all fitting readers. | `models.difficulty`, `difficulty_chance_p`, `training_contributors` |
| Fixed and nested page controls | Recompute difficulty and mean gaze within every outer and inner fitting partition. Refit the affected logistic regressions. Reuse the saved key-independent models, the original unfloored fusion scores, and the unshuffled tuning folds. | `models`, `nested_C_by_reader`, `family`, `family_unfloored`, `gaze_minus_difficulty`, `table4_combined_ci` |
| Matched selection | Rank held-out risk within each reader. Keep the policy order, tied-score jitter and original shared reader-bootstrap sequence. Pair each policy’s precision with that reader’s difficulty precision. | `selection`, `independent_selection_ci` and [reader rows](per_reader_rekey.csv) |
| Transferred cutoff | Compare each reader’s held-out risk with the strict 90th-percentile cutoff from the corresponding training risks. Precision and prevalence refer to the readers with any flags. Carry forward the archived gaze-only summary. | `transfer`, `transfer_by_reader` |
| Copied comparisons | ZuCo and OneStop retain their own training encodings. The ROAMM gaze-only and sensor-fusion AUCs and the workload ladder use their archived scores. An updated Holm value can change for a fixed contrast when other tests in its family change. | [Earlier records and mixed-corpus files](../superseded/roamm_position_key/README.md), [paper map](../../MAP.md) |

The public item file is `derivatives/behavioral/roamm_page_level_reading_data.csv` from OpenNeuro ds007629 snapshot 1.3.0. Its SHA-256 is `650b740e86ee4cd67d71d59e06727da49c3bef523847434f0c3a44fa9c38055e`. The released map projects only `sub,run,page,reading`. The [key builder](../../scripts/roamm_rekey/item_keys.py) verifies both inputs, preserves row order and verifies the rebuilt map. The original dependency-inventory digest in the result JSON identifies the historical pre-linkage record.

For the five-percent cutoff that precedes the reported ten-percent cutoff in the bootstrap stream, the refit reconstructs the number of gaze-flagged readers from the saved features and original policy implementation. It checks the held-out scores against the archived gaze vector and checks the ten-percent prompted population. The earlier numerical comparisons must pass before the corrected fits start.

The [old-to-new comparison](OLD_VS_NEW.md) gives the position-key results, each article-page encoding and the range across out-of-fold seeds. The primary tables and figures use article pages. [Paper map and run commands](../../MAP.md)
