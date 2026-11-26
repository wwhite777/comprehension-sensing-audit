# Map of paper elements

Page numbers in this index refer to the final article and Supplementary Information 1, each starting on page 1. Table files give the displayed rows. The underlying JSON and reader records preserve the precision used for paired comparisons. For ROAMM, the primary block in \`results/roamm/results_rekey.json\` is \`C0\`. The earlier position-key results have a separate index below.

## Current tables

| Paper element | PDF page | Analysis or export code | Displayed values and underlying records |
|---|---:|---|---|
| Table 1. Participant characteristics | 16 | [participant_characteristics.py](scripts/participant_characteristics.py) | [1.tsv](results/tables/1.tsv), [derived.json](results/cohorts/derived.json), [release.json](results/cohorts/release.json) |
| Table 2. Corpora, reading units and labels | 17 | [check_results.py](scripts/check_results.py), [audit_labels_corrected.py](scripts/audit_labels_corrected.py), [audit_roamm_assemble.py](scripts/audit_roamm_assemble.py), [onestop_item_keys.py](scripts/onestop_item_keys.py) | [2.tsv](results/tables/2.tsv), [accuracy_gate.json](results/labels_corrected/accuracy_gate.json), [label_audit.json](results/roamm/label_audit.json), [item_keys.json](results/onestop/item_keys.json) |
| Table 3. Operational glossary | 27 | [report_tables.py](scripts/report_tables.py) | [3.tsv](results/tables/3.tsv), [glossary.json](results/protocol/glossary.json), [design.json](results/protocol/design.json) |
| Table 4. Answer histories, sensors and holdout splits | 36 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py), [onestop_practice.py](scripts/onestop_practice.py) | [4.tsv](results/tables/4.tsv), [table body](results/tables/rows/table_4.tex), [results_rekey.json](results/roamm/results_rekey.json), [r2_results.json](results/superseded/roamm_position_key/r2/r2_results.json), [practice.json](results/onestop/practice.json) (models, table4_combined_ci, difficulty_chance_p, family) |
| Table 5. ZuCo ranking and missing-gaze sensitivity | 39 | [reader_sensitivity.py](scripts/reader_sensitivity.py), [audit_r1_sklearn.py](scripts/audit_r1_sklearn.py) | [5.tsv](results/tables/5.tsv), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json), [chance_tests.json](results/zuco/chance_tests.json) |
| Table 6. Reader and seed variability | 42 | [reader_sensitivity.py](scripts/reader_sensitivity.py) | [6.tsv](results/tables/6.tsv), [variability.json](results/zuco/variability.json) |
| Table 7. Fixed page classifiers | 44 | [audit_roamm_loso.py](scripts/audit_roamm_loso.py), [audit_roamm_temporal.py](scripts/audit_roamm_temporal.py) | [7.tsv](results/tables/7.tsv), [roamm_loso_results.json](results/roamm/roamm_loso_results.json) |
| Table 8. Paired ROAMM controls | 45 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py) | [8.tsv](results/tables/8.tsv), [table body](results/tables/rows/table_8.tex), [results_rekey.json](results/roamm/results_rekey.json) (family (raw and Holm-adjusted paired tests)) |
| Table 9. Single-seed sequences and pooled gaze | 46 | [audit_roamm_temporal.py](scripts/audit_roamm_temporal.py), [audit_onestop.py](scripts/audit_onestop.py) | [9.tsv](results/tables/9.tsv), [roamm_loso_results.json](results/roamm/roamm_loso_results.json), [onestop_results.json](results/onestop/onestop_results.json) |
| Table 10. Workload by target and aggregation | 49 | [workload_ladder.py](scripts/workload_ladder.py), [audit_l5_trivial_baseline.py](scripts/audit_l5_trivial_baseline.py) | [10.tsv](results/tables/10.tsv), [ladder.json](results/workload/ladder.json), [l5_results.json](results/l5_trivial/l5_results.json) |
| Table 11. Five-flag selection | 50 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py), [audit_r5_online_burden.py](scripts/audit_r5_online_burden.py) | [11.tsv](results/tables/11.tsv), [table body](results/tables/rows/table_11.tex), [results_rekey.json](results/roamm/results_rekey.json), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json) (selection) |
| Table 12. Transferred cutoffs | 54 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py) | [12.tsv](results/tables/12.tsv), [table body](results/tables/rows/table_12.tex), [results_rekey.json](results/roamm/results_rekey.json), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json) (transfer, transfer_by_reader) |
| Table S-1. All ZuCo configurations | 2 | [reader_sensitivity.py](scripts/reader_sensitivity.py) | [S-1.tsv](results/tables/S-1.tsv), [equivalence.json](results/superseded/roamm_position_key/r4/equivalence.json), [chance_tests.json](results/zuco/chance_tests.json) |
| Table S-2. Additional ROAMM model means | 3 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py) | [S-2.tsv](results/tables/S-2.tsv), [table body](results/tables/rows/table_S-2.tex), [results_rekey.json](results/roamm/results_rekey.json), [controls.json](results/superseded/roamm_position_key/roamm/controls.json) (models and archived key-independent scores) |
| ZuCo training specifications (unnumbered) | 3 | [audit_r1_neural.py](scripts/audit_r1_neural.py), [audit_e6_wordgru.py](scripts/audit_e6_wordgru.py) | [training-settings.tsv](results/tables/training-settings.tsv), [design.json](results/protocol/design.json) |
| Table S-3. Per-result provenance and label qualifications | 6 | [tables.py](scripts/roamm_rekey/tables.py) | [S-3.tsv](results/tables/S-3.tsv), [table body](results/tables/rows/table_S-3.tex), [provenance.json](results/protocol/provenance.json), [results_rekey.json](results/roamm/results_rekey.json) (join, models) |
| Table S-4. Per-result provenance and replay limits | 7 | [tables.py](scripts/roamm_rekey/tables.py) | [S-4.tsv](results/tables/S-4.tsv), [table body](results/tables/rows/table_S-4.tex), [provenance.json](results/protocol/provenance.json), [results_rekey.json](results/roamm/results_rekey.json) (selection, transfer_by_reader) |
| Table S-5. Eligibility and exclusions | 8 | [check_results.py](scripts/check_results.py), [reader_sensitivity.py](scripts/reader_sensitivity.py) | [S-5.tsv](results/tables/S-5.tsv), [label_audit.json](results/roamm/label_audit.json), [item_keys.json](results/onestop/item_keys.json), [results_rekey.json](results/roamm/results_rekey.json) (join and eligible readers) |
| Table S-6. Refits under two ratio definitions | 10 | [roamm_ratio_sensitivity.py](scripts/roamm_ratio_sensitivity.py) | [S-6.tsv](results/tables/S-6.tsv), [ratio_floor.json](results/superseded/roamm_position_key/roamm/ratio_floor.json) |
| Table S-7. All paired contrasts under both ratio definitions | 11 | [rekey.py](scripts/roamm_rekey/rekey.py), [tables.py](scripts/roamm_rekey/tables.py) | [S-7.tsv](results/tables/S-7.tsv), [table body](results/tables/rows/table_S-7.tex), [results_rekey.json](results/roamm/results_rekey.json) (family, family_unfloored) |
| Table S-8. Neural chance tests and reader sensitivity | 13 | [reader_sensitivity.py](scripts/reader_sensitivity.py) | [S-8.tsv](results/tables/S-8.tsv), [chance_tests.json](results/zuco/chance_tests.json) |
| Table S-9. OneStop key estimates | 15 | [onestop_item_keys.py](scripts/onestop_item_keys.py) | [S-9.tsv](results/tables/S-9.tsv), [item_keys.json](results/onestop/item_keys.json) |
| Table S-10. OneStop key decisions | 16 | [onestop_item_keys.py](scripts/onestop_item_keys.py) | [S-10.tsv](results/tables/S-10.tsv), [item_keys.json](results/onestop/item_keys.json) |
| Table S-11. Identities merged under the earlier key | 17 | [onestop_item_keys.py](scripts/onestop_item_keys.py) | [S-11.tsv](results/tables/S-11.tsv), [item_keys.json](results/onestop/item_keys.json) |
| Table S-12. Fold overlap on earlier paragraph labels | 17 | [onestop_item_keys.py](scripts/onestop_item_keys.py) | [S-12.tsv](results/tables/S-12.tsv), [item_keys.json](results/onestop/item_keys.json) |
| Table S-13. Practice exclusion | 19 | [onestop_practice.py](scripts/onestop_practice.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-13.tsv](results/tables/S-13.tsv), [practice.json](results/onestop/practice.json), [practice_reader_auc.json](results/onestop/practice_reader_auc.json) |
| Table S-14. Practice-exclusion shifts | 20 | [onestop_practice.py](scripts/onestop_practice.py) | [S-14.tsv](results/tables/S-14.tsv), [practice.json](results/onestop/practice.json) |
| Table S-15. Article-page training encodings | 22–29 | [rekey.py](scripts/roamm_rekey/rekey.py), [report.py](scripts/roamm_rekey/report.py) | [S-15.tsv](results/tables/S-15.tsv), [results_rekey.json](results/roamm/results_rekey.json) (reported_quantities.rows: A, B, C0, C_seed_ranges) |
| Table S-16. Seed-specific paired estimates | 29 | [rekey.py](scripts/roamm_rekey/rekey.py), [report.py](scripts/roamm_rekey/report.py) | [S-16.tsv](results/tables/S-16.tsv), [results_rekey.json](results/roamm/results_rekey.json) (reported_quantities.rows: C0 through C4) |
| Table S-17. Earlier run-and-page analysis | 30–33 | [rekey.py](scripts/roamm_rekey/rekey.py), [report.py](scripts/roamm_rekey/report.py) | [S-17.tsv](results/tables/S-17.tsv), [results_rekey.json](results/roamm/results_rekey.json) (reported_quantities.rows: old_as_printed) |

## Current figures and equation

| Paper element | Article page | Script | Figure and result |
|---|---:|---|---|
| Figure 1. Reading units, shared items and selection | 5 | [generate_figures.py](scripts/generate_figures.py) | [fig1_overview.pdf](figures/fig1_overview.pdf), [design.json](results/protocol/design.json) |
| Figure 2a. Within-reader ranking | 37 | [figures.py](scripts/roamm_rekey/figures.py), [generate_figures.py](scripts/generate_figures.py) | [fig2_evidence_a.pdf](figures/fig2_evidence_a.pdf), [figure_2a.csv](results/plots/roamm_rekey/figure_2a.csv) |
| Figure 2b. Paired differences | 38 | [figures.py](scripts/roamm_rekey/figures.py), [generate_figures.py](scripts/generate_figures.py) | [fig2_evidence_b.pdf](figures/fig2_evidence_b.pdf), [figure_2b.csv](results/plots/roamm_rekey/figure_2b.csv) |
| Figure 3. Workload inputs and targets | 48 | [generate_figures.py](scripts/generate_figures.py), [workload_ladder.py](scripts/workload_ladder.py) | [fig3_ladder.pdf](figures/fig3_ladder.pdf), [ladder.json](results/workload/ladder.json) |
| Figure 4a–b. Policy precision and reader points | 53 | [figures.py](scripts/roamm_rekey/figures.py), [generate_figures.py](scripts/generate_figures.py) | [fig4_prompting.pdf](figures/fig4_prompting.pdf), [figure_4.csv](results/plots/roamm_rekey/figure_4.csv) |
| Equation 1. Guarded mean theta/alpha ratio | 28 | [zuco_loader.py](src/neurobelief/data/zuco_loader.py), [audit_l5_trivial_baseline.py](scripts/audit_l5_trivial_baseline.py) | [design.json](results/protocol/design.json), [l5_results.json](results/l5_trivial/l5_results.json) |

## Run the current analyses

From the repository root, \`./scripts/check_results.py\` checks the headline results with the standard library. \`python3 scripts/report_tables.py 4\` prints the displayed rows of Table 4. All main and supplementary table identifiers in the index work the same way.

The commands below use NumPy, pandas, SciPy, scikit-learn (with shuffled reader-group folds), threadpoolctl, Matplotlib and PyMuPDF. Run the first two to refit the eight analysis variants and assemble the old-to-new report from the new output. The refit checks the earlier key before fitting the article-page controls. Rebuilt files go under \`recomputed/\`. Set \`ANALYSIS_OUTPUT\` to change the output root.

\`\`\`sh
python3 scripts/roamm_rekey/rekey.py
python3 scripts/roamm_rekey/report.py --results recomputed/roamm/results_rekey.json
python3 scripts/roamm_rekey/tables.py --results recomputed/roamm/results_rekey.json
python3 scripts/roamm_rekey/figures.py --results recomputed/roamm/results_rekey.json
python3 scripts/roamm_rekey/verify.py
\`\`\`

The verifier independently reconstructs the donor groups, outer model scores, both Holm families, selected errors and transferred cutoffs from the shipped features, key map and reader exports. The full refit selects the nested regularization strength again. Its runtime fields vary. The raw gaze, EEG and fusion score vectors used as comparators are archived. To verify the link against the original release, set \`ROAMM_ITEM_FILE\` to the fetched behavioral CSV before running either script. The [input inventory](results/roamm/DEPENDENCY_INVENTORY.md) identifies the checksums, the archived inputs and the transfer-stream reconstruction.

For Figures 2 and 4, \`python3 scripts/generate_figures.py fig2\` and \`python3 scripts/generate_figures.py fig4\` redraw from the shipped plotting CSVs. Figures 1 and 3 render the supplied figure-only vector masters. Outputs go to \`recomputed/figures/\` or \`FIGURE_OUTPUT\`. In the CSV source column, \`C0/\` names a path within the primary result block. Older source identifiers refer to paths relative to \`results/\` in the earlier index. Relocated records are under \`results/superseded/roamm_position_key/\`; other sources keep their listed paths.

## Earlier analysis and numerical concordance

The rest of this map documents the earlier numbering, source lines and estimates. Its ROAMM difficulty and item-demeaned gaze use run and page position. The current article reports those estimates only as the earlier analysis. The historical command flag selects that numbering explicitly.

### Earlier tables

| Paper element | PDF page | Analysis code | Export and underlying records | Interpretation |
|---|---|---|---|---|
| Participant characteristics (unnumbered) | 8–9 | [report_tables.py](scripts/report_tables.py), [participant_characteristics.py](scripts/participant_characteristics.py) | [cohorts.tsv](results/superseded/roamm_position_key/tables/cohorts.tsv), [derived.json](results/cohorts/derived.json), [release.json](results/cohorts/release.json) | Aggregate re-extraction for the OneStop subset and ROAMM metadata. ZuCo and the full OneStop release use published cohort descriptions. |
| Table 1. Corpus units, counts and correctness | 10 | [report_tables.py](scripts/report_tables.py), [check_results.py](scripts/check_results.py), [audit_labels_corrected.py](scripts/audit_labels_corrected.py), [audit_roamm_assemble.py](scripts/audit_roamm_assemble.py), [onestop_item_keys.py](scripts/onestop_item_keys.py), [onestop_replay.py](scripts/onestop_replay.py) | [1.tsv](results/superseded/roamm_position_key/tables/1.tsv), [corrected_labels.json](results/labels_corrected/corrected_labels.json), [accuracy_gate.json](results/labels_corrected/accuracy_gate.json), [label_audit.json](results/roamm/label_audit.json), [item_keys.json](results/onestop/item_keys.json) | Different label checks across corpora. |
| Table 2. Operational glossary | 16 | [report_tables.py](scripts/report_tables.py) | [2.tsv](results/superseded/roamm_position_key/tables/2.tsv), [design.json](results/superseded/roamm_position_key/protocol/design.json), [glossary.json](results/superseded/roamm_position_key/protocol/glossary.json) | Definitions and eligibility rules. |
| Table 3. ZuCo sensor AUCs and reporting sensitivity | 26 | [report_tables.py](scripts/report_tables.py), [reader_sensitivity.py](scripts/reader_sensitivity.py) | [3.tsv](results/superseded/roamm_position_key/tables/3.tsv), [S-1.tsv](results/superseded/roamm_position_key/tables/S-1.tsv), [equivalence.json](results/superseded/roamm_position_key/r4/equivalence.json), [chance_tests.json](results/zuco/chance_tests.json), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json) | Primary intervals are the named originals. The reduced population keeps the original fits. See also the configurations in the caption. |
| Table 4. Material, reader and item generalization | 27 | [report_tables.py](scripts/report_tables.py), [onestop_practice.py](scripts/onestop_practice.py), [onestop_replay.py](scripts/onestop_replay.py) | [4.tsv](results/superseded/roamm_position_key/tables/4.tsv), [r2_results.json](results/superseded/roamm_position_key/r2/r2_results.json), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json), [practice.json](results/onestop/practice.json), [practice_reader_auc.json](results/onestop/practice_reader_auc.json) | Different test populations, feature sets and material keys. The combined-model interval in this table uses the new seed-zero analysis. |
| Table 5. Configuration variability | 27 | [report_tables.py](scripts/report_tables.py), [reader_sensitivity.py](scripts/reader_sensitivity.py) | [5.tsv](results/superseded/roamm_position_key/tables/5.tsv), [variability.json](results/zuco/variability.json) | Population SD across seeds and across seed-averaged readers. |
| Table 6. Saved page-level classifiers | 28 | [report_tables.py](scripts/report_tables.py), [audit_roamm_loso.py](scripts/audit_roamm_loso.py), [audit_roamm_temporal.py](scripts/audit_roamm_temporal.py), [audit_onestop.py](scripts/audit_onestop.py) | [6.tsv](results/superseded/roamm_position_key/tables/6.tsv), [roamm_loso_results.json](results/roamm/roamm_loso_results.json), [8.tsv](results/superseded/roamm_position_key/tables/8.tsv), [feature_census.json](results/roamm/feature_census.json) | Six fixed models share one Holm family. The temporal probe has a single seed. |
| Table 7. Paired page-level controls | 29 | [report_tables.py](scripts/report_tables.py), [roamm_controls.py](scripts/roamm_controls.py), [roamm_fixed_refit.py](scripts/roamm_fixed_refit.py) | [7.tsv](results/superseded/roamm_position_key/tables/7.tsv), [controls.json](results/superseded/roamm_position_key/roamm/controls.json), [float_parse.json](results/roamm/float_parse.json), [fixed_gb_refit.json](results/roamm/fixed_gb_refit.json) | Two-sided paired signed-rank tests. Holm family of eight. |
| Table 8. Temporal and pooled gaze comparisons | 30 | [report_tables.py](scripts/report_tables.py), [audit_roamm_temporal.py](scripts/audit_roamm_temporal.py), [audit_onestop.py](scripts/audit_onestop.py) | [8.tsv](results/superseded/roamm_position_key/tables/8.tsv), [feature_census.json](results/roamm/feature_census.json) | Single-seed temporal probes. OneStop reader partitions differ. |
| Table 9. Workload-target dependence | 31 | [report_tables.py](scripts/report_tables.py), [workload_ladder.py](scripts/workload_ladder.py), [audit_l5_trivial_baseline.py](scripts/audit_l5_trivial_baseline.py), [audit_e1_circularity_strong.py](scripts/audit_e1_circularity_strong.py), [audit_l3_channel_disjoint.py](scripts/audit_l3_channel_disjoint.py) | [9.tsv](results/superseded/roamm_position_key/tables/9.tsv), [ladder.json](results/workload/ladder.json), [tempered.json](results/workload/tempered.json), [vanilla.json](results/workload/vanilla.json), [masked_mlp.json](results/workload/masked_mlp.json), [l5_results.json](results/l5_trivial/l5_results.json), [design.json](results/superseded/roamm_position_key/protocol/design.json) | Earlier joint-training answer labels. Learned and fitted-linear entries average within-reader correlations. Arithmetic entries pool rows. |
| Table 10. Primary matched selection | 35 | [report_tables.py](scripts/report_tables.py), [audit_r5_online_burden.py](scripts/audit_r5_online_burden.py), [reader_sensitivity.py](scripts/reader_sensitivity.py), [interval_checks.py](scripts/interval_checks.py) | [10.tsv](results/superseded/roamm_position_key/tables/10.tsv), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json), [chance_tests.json](results/zuco/chance_tests.json), [independent_intervals.json](results/superseded/roamm_position_key/r5/independent_intervals.json) | Equal counts within reader. Original intervals retained. Includes a reporting-only reduced ZuCo row. |
| Table 11. Transferred thresholds | 37 | [report_tables.py](scripts/report_tables.py), [audit_r5_online_burden.py](scripts/audit_r5_online_burden.py) | [11.tsv](results/superseded/roamm_position_key/tables/11.tsv), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json) | Aggregate precision is conditional on selection. Each policy can select a different population. |
| Table S-1. All ZuCo sensor configurations | 2 | [report_tables.py](scripts/report_tables.py), [reader_sensitivity.py](scripts/reader_sensitivity.py), [interval_checks.py](scripts/interval_checks.py) | [S-1.tsv](results/superseded/roamm_position_key/tables/S-1.tsv), [3.tsv](results/superseded/roamm_position_key/tables/3.tsv), [equivalence.json](results/superseded/roamm_position_key/r4/equivalence.json), [five_seed_summary.json](results/e6_wordgru_corrected/five_seed_summary.json), [interval_replay.json](results/zuco/interval_replay.json) | Threshold flag compares the named upper endpoint with 0.60. |
| Table S-2. Fixed and nested ROAMM model means | 3 | [report_tables.py](scripts/report_tables.py), [roamm_controls.py](scripts/roamm_controls.py) | [S-2.tsv](results/superseded/roamm_position_key/tables/S-2.tsv), [controls.json](results/superseded/roamm_position_key/roamm/controls.json) | Each held-out reader receives equal weight. |
| Table S-3. Origins of prediction and workload evidence | 5 | [report_tables.py](scripts/report_tables.py), [audit_labels_corrected.py](scripts/audit_labels_corrected.py), [check_results.py](scripts/check_results.py), [workload_ladder.py](scripts/workload_ladder.py), [audit_l5_trivial_baseline.py](scripts/audit_l5_trivial_baseline.py), [audit_e1_circularity_strong.py](scripts/audit_e1_circularity_strong.py), [audit_l3_channel_disjoint.py](scripts/audit_l3_channel_disjoint.py) | [S-3.tsv](results/superseded/roamm_position_key/tables/S-3.tsv), [corrected_labels.json](results/labels_corrected/corrected_labels.json), [accuracy_gate.json](results/labels_corrected/accuracy_gate.json), [ladder.json](results/workload/ladder.json), [tempered.json](results/workload/tempered.json), [vanilla.json](results/workload/vanilla.json), [masked_mlp.json](results/workload/masked_mlp.json), [l5_results.json](results/l5_trivial/l5_results.json), [design.json](results/superseded/roamm_position_key/protocol/design.json) | Descriptive inventory of saved and recomputed results and their label histories. |
| Table S-4. Origins of selection and sensitivity evidence | 6 | [report_tables.py](scripts/report_tables.py), [audit_r5_online_burden.py](scripts/audit_r5_online_burden.py), [reader_sensitivity.py](scripts/reader_sensitivity.py) | [S-4.tsv](results/superseded/roamm_position_key/tables/S-4.tsv), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json), [10.tsv](results/superseded/roamm_position_key/tables/10.tsv), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json), [chance_tests.json](results/zuco/chance_tests.json) | Descriptive inventory including unavailable records. |
| Table S-5. Comparison-specific inclusion | 7 | [report_tables.py](scripts/report_tables.py), [check_results.py](scripts/check_results.py) | [S-5.tsv](results/superseded/roamm_position_key/tables/S-5.tsv), [practice.json](results/onestop/practice.json), [feature_census.json](results/roamm/feature_census.json) | Counts follow from labels, class counts and complete scoring. Evaluator trial masks are unavailable. |
| Table S-6. Six ratio-dependent refits | 9 | [report_tables.py](scripts/report_tables.py), [roamm_ratio_sensitivity.py](scripts/roamm_ratio_sensitivity.py) | [S-6.tsv](results/superseded/roamm_position_key/tables/S-6.tsv), [ratio_floor.json](results/superseded/roamm_position_key/roamm/ratio_floor.json), [feature_census.json](results/roamm/feature_census.json) | Frozen and unfloored columns. The reader change is unfloored minus frozen. |
| Table S-7. Paired contrasts under both ratio definitions | 10 | [report_tables.py](scripts/report_tables.py), [roamm_ratio_sensitivity.py](scripts/roamm_ratio_sensitivity.py), [roamm_controls.py](scripts/roamm_controls.py) | [S-7.tsv](results/superseded/roamm_position_key/tables/S-7.tsv), [ratio_floor.json](results/superseded/roamm_position_key/roamm/ratio_floor.json), [feature_census.json](results/roamm/feature_census.json), [controls.json](results/superseded/roamm_position_key/roamm/controls.json) | Same planned eight-contrast Holm family within each definition. |
| Table S-8. Neural chance tests in two reporting populations | 12 | [report_tables.py](scripts/report_tables.py), [reader_sensitivity.py](scripts/reader_sensitivity.py) | [S-8.tsv](results/superseded/roamm_position_key/tables/S-8.tsv), [chance_tests.json](results/zuco/chance_tests.json) | Unadjusted reader-level signed-rank tests, then Holm across seven reduced-population tests. |
| Table S-9. OneStop short-key and corrected estimates | 14 | [report_tables.py](scripts/report_tables.py), [onestop_item_keys.py](scripts/onestop_item_keys.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-9.tsv](results/superseded/roamm_position_key/tables/S-9.tsv), [item_keys.json](results/onestop/item_keys.json), [onestop_short_key.json](results/superseded/onestop_short_key.json) | Full-version and level-pooled contracts each compared with the earlier key. |
| Table S-10. Item-key test and threshold decisions | 15 | [report_tables.py](scripts/report_tables.py), [onestop_item_keys.py](scripts/onestop_item_keys.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-10.tsv](results/superseded/roamm_position_key/tables/S-10.tsv), [item_keys.json](results/onestop/item_keys.json), [onestop_short_key.json](results/superseded/onestop_short_key.json) | Raw signed-rank decision and interval sign have different meanings. No Holm family here. |
| Table S-11. Paragraph identities per earlier key | 16 | [report_tables.py](scripts/report_tables.py), [onestop_item_keys.py](scripts/onestop_item_keys.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-11.tsv](results/superseded/roamm_position_key/tables/S-11.tsv), [item_keys.json](results/onestop/item_keys.json), [onestop_short_key.json](results/superseded/onestop_short_key.json) | Count distinct identities in each grouping. |
| Table S-12. Overlap for earlier item-grouped folds | 16 | [report_tables.py](scripts/report_tables.py), [onestop_item_keys.py](scripts/onestop_item_keys.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-12.tsv](results/superseded/roamm_position_key/tables/S-12.tsv), [item_keys.json](results/onestop/item_keys.json), [onestop_short_key.json](results/superseded/onestop_short_key.json) | Short-key folds. The primary full-key cross-level diagnostic is a different join. |
| Table S-13. OneStop with and without practice | 18 | [report_tables.py](scripts/report_tables.py), [onestop_practice.py](scripts/onestop_practice.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-13.tsv](results/superseded/roamm_position_key/tables/S-13.tsv), [practice.json](results/onestop/practice.json), [practice_reader_auc.json](results/onestop/practice_reader_auc.json) | Same preprocessing and folds procedure. No practice-excluded temporal fit. |
| Table S-14. Changes after practice exclusion | 19 | [report_tables.py](scripts/report_tables.py), [onestop_practice.py](scripts/onestop_practice.py), [onestop_replay.py](scripts/onestop_replay.py) | [S-14.tsv](results/superseded/roamm_position_key/tables/S-14.tsv), [practice.json](results/onestop/practice.json), [practice_reader_auc.json](results/onestop/practice_reader_auc.json) | Differences of point estimates, with descriptive changes in decisions. No shift test. |

### Earlier figures

| Paper element | Main PDF page | Drawing code | Delivered image | Plot values and supporting records |
|---|---|---|---|---|
| Figure 1. Study design | 20–21 | [generate_figures.py](scripts/generate_figures.py) | [fig1.png](results/superseded/roamm_position_key/fig1.png) | [figure_values.json](results/superseded/roamm_position_key/plots/figure_values.json), [1.tsv](results/superseded/roamm_position_key/tables/1.tsv), [item_keys.json](results/onestop/item_keys.json), [practice.json](results/onestop/practice.json), [practice_reader_auc.json](results/onestop/practice_reader_auc.json) |
| Figure 2. Absolute AUC and paired model differences | 23–25 | [generate_figures.py](scripts/generate_figures.py) | [fig2_evidence.png](results/superseded/roamm_position_key/figures/fig2_evidence.png) · [Panel a](results/superseded/roamm_position_key/figures/fig2_evidence_a.png) · [Panel b](results/superseded/roamm_position_key/figures/fig2_evidence_b.png) | [figure_values.json](results/superseded/roamm_position_key/plots/figure_values.json), [reader_sensitivity.json](results/superseded/roamm_position_key/zuco/reader_sensitivity.json) |
| Figure 3. EEG workload-target ladder | 32 | [generate_figures.py](scripts/generate_figures.py) | [fig3_ladder.png](results/superseded/roamm_position_key/figures/fig3_ladder.png) | [figure_values.json](results/superseded/roamm_position_key/plots/figure_values.json), [ladder.json](results/workload/ladder.json), [tempered.json](results/workload/tempered.json), [vanilla.json](results/workload/vanilla.json), [masked_mlp.json](results/workload/masked_mlp.json), [l5_results.json](results/l5_trivial/l5_results.json), [design.json](results/superseded/roamm_position_key/protocol/design.json) |
| Figure 4. Retrospective matched-count selection | 33–34 | [generate_figures.py](scripts/generate_figures.py) | [fig4_prompting.png](results/superseded/roamm_position_key/figures/fig4_prompting.png) | [prompting_values.json](results/superseded/roamm_position_key/plots/prompting_values.json), [online_burden.json](results/superseded/roamm_position_key/r5/online_burden.json), [10.tsv](results/superseded/roamm_position_key/tables/10.tsv) |

### Earlier equation

| Paper element | Main PDF page | Implementation | Parameters and result |
|---|---|---|---|
| Equation 1. Mean of guarded channel-wise theta/alpha ratios | 15 | [Workload target loader](src/neurobelief/data/zuco_loader.py) and [arithmetic and linear controls](scripts/audit_l5_trivial_baseline.py) | [Target and arithmetic guards](results/superseded/roamm_position_key/protocol/design.json) and [pooled and reader-level results](results/l5_trivial/l5_results.json) |

### Running the earlier analyses

The paper defines an item as material shared by readers. A trial is one reader’s response to that item. All paths below are relative to the repository root. The examples use system Python.

```sh
./scripts/check_results.py --historical
python3 scripts/report_tables.py --historical 3
python3 scripts/report_tables.py --historical S-7
python3 scripts/generate_figures.py --historical fig2
python3 scripts/reader_sensitivity.py
python3 scripts/workload_ladder.py
python3 scripts/onestop_replay.py
python3 scripts/roamm_fixed_refit.py
python3 scripts/interval_checks.py --streams
python3 scripts/roamm_controls.py
python3 scripts/roamm_ratio_sensitivity.py
```

The table command writes TSV to standard output. Table identifiers run from 1 to 11 and S-1 to S-14. Use `cohorts` for the participant table. The figure command accepts `fig1` through `fig4`. Its PNG and vector PDF outputs go to `recomputed/figures`. Set `FIGURE_OUTPUT` to choose another directory. The figure data contain recorded plotting intervals, including the original paired ZuCo interval.

The two ROAMM control commands recalculate the eight paired contrasts from archived reader AUCs. Add `--refit` to repeat the fixed and nested training or the six ratio-dependent refits. The independent fixed LR and GB implementations are in `scripts/roamm_fixed_refit.py`. The original and independent fixed GB values are separately archived. Reader, interval and refit commands use `recomputed/` or `ANALYSIS_OUTPUT`. Raw training and preprocessing scripts use `DATA_ROOT` (default `data/`) and `RESULTS_ROOT` (default `results/`), where successive stages read earlier outputs. Use a working analysis tree for these runs. `REPO_ROOT` overrides the default repository location.

| Input from corpus provider | Placement and sequence | Historical replay limit |
|---|---|---|
| ZuCo task materials, natural-reading matrices and answers, and the released pooled gaze feature files | Put the matrices, answers and task CSV files in `data/raw/zuco_raw/{NR,answers,task_materials}/`, respectively, and the gaze files in `data/raw/zuco_data/features/features/`. Run `python3 scripts/cache_zuco.py` and `python3 scripts/audit_labels_corrected.py` before `python3 scripts/audit_r1_sklearn.py` or, for example, `python3 scripts/audit_r1_neural.py tempered 42 cpu`. For the workload fits use `audit_e1_circularity_strong.py tempered cpu` (add `--full` to retain ratios) or `audit_l3_channel_disjoint.py tempered cpu` from the scripts directory. The download helpers document provider file identifiers. The loader requires h5py, SciPy, NumPy and PyTorch. | Reported answer scores and fold metrics are archived. Exact historical checkpoints and the YMS gaze LR trial vector are unavailable. |
| ROAMM synchronized reading data and reading metadata | Place the synchronized files under `data/raw/roamm/synced/` and the metadata at `data/raw/roamm/reading_metadata.csv`. Run `scripts/audit_roamm_assemble.py` to rebuild page features. The fixation extraction and sequence training stages are in `scripts/audit_roamm_temporal.py`. The archived page CSV already supports the fixed and nested models. | These scripts use the earlier position key. The behavioral derivative supplies article identity for the corrected analysis above. |
| OneStop ordinary-reading word interest-area report | Place `ia_Paragraph_ordinary.csv` under `data/raw/onestop/`. Run `scripts/onestop_item_keys.py` or `scripts/onestop_practice.py`. Both accept an explicit CSV or single-member ZIP path. The original pooled and sequence analysis is in `scripts/audit_onestop.py` and its parquet stage needs a pandas parquet engine. | No temporal fit with practice excluded. The held-out-text comparison with levels pooled was run on the retained-practice population only. |
| Participant metadata | Give `scripts/participant_characteristics.py` the OneStop questionnaire and session directory with `--onestop`, and the released ROAMM participants TSV with `--roamm`. The full-cohort descriptions in the table come from the cited corpus publications. | Only aggregates of demographics are distributed. |

### Earlier numerical concordance

Each entry identifies a printed quantity by source line and, for table cells, row and column. M denotes the main article and S the additional file. Main source line numbers are shared by the compact and line-numbered sources. Figure entries also cover quantities represented by markers, their bounds and individual reader points. Values in a row with multiple source records follow the analysis and population identified by the paper element. The code links below open in this tree.

The concordance covers analytical quantities, protocol settings, release descriptions and schematic examples. Bibliographic identifiers, funding codes, page furniture, source-layout dimensions and cross-reference numbers identify documents or their structure. The table and figure indexes supply the cross-reference numbers.

### Main article

| Paper location and quantity | As reported | Script | Result |
|---|---:|---|---|
| M L22 · Study questions, cited releases and definitions | three | [report_tables.py][d1] | [design.json][d2] |
| M L23 · Analysed populations | 242 | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4] |
| M L24 · Pointwise analysis thresholds | 0.60 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L24 · Pointwise analysis thresholds | 0.03 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L26 · Shared-material comparisons | 2.0 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13], [design.json][d2], [glossary.json][d14] |
| M L26 · Shared-material comparisons | 0.699 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13], [design.json][d2], [glossary.json][d14] |
| M L26 · Shared-material comparisons | 0.563 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13], [design.json][d2], [glossary.json][d14] |
| M L27 · ZuCo reader AUCs | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L27 · ZuCo reader AUCs | nine | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L27 · ZuCo reader AUCs | fourteen | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L27 · ZuCo reader AUCs | 95% | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L27 · ZuCo reader AUCs | 0.60 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L27 · ZuCo reader AUCs | five | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L28 · ROAMM fixed and tuned controls | 0.039 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L28 · ROAMM fixed and tuned controls | 95% | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L28 · ROAMM fixed and tuned controls | 0.014 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L28 · ROAMM fixed and tuned controls | 0.064 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L28 · ROAMM fixed and tuned controls | 0.531 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L28 · ROAMM fixed and tuned controls | 0.006 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L29 · ROAMM fixed and tuned controls | 0.03 | [roamm_controls.py][d17], [audit_r4_equivalence.py][d5] | [controls.json][d18], [equivalence.json][d6] |
| M L29 · ROAMM fixed and tuned controls | eight | [roamm_controls.py][d17], [audit_r4_equivalence.py][d5] | [controls.json][d18], [equivalence.json][d6] |
| M L29 · ROAMM fixed and tuned controls | 0.123 | [roamm_controls.py][d17], [audit_r4_equivalence.py][d5] | [controls.json][d18], [equivalence.json][d6] |
| M L31 · Workload ladder and arithmetic controls | 1.000 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L32 · Matched error selection | 10% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L32 · Matched error selection | -0.256 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L32 · Matched error selection | +0.173 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L54 · ROAMM fixed and tuned controls | five | [roamm_controls.py][d17] | [controls.json][d18] |
| M L54 · ROAMM fixed and tuned controls | ten | [roamm_controls.py][d17] | [controls.json][d18] |
| M L55 · OneStop full and level-pooled keys | 330 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L55 · OneStop full and level-pooled keys | 10,078 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L55 · OneStop full and level-pooled keys | 180 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L55 · OneStop full and level-pooled keys | 360 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L57 · Channel and gaze feature definitions | one | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L57 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L57 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L58 · Design and operational definitions | one | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L61 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L62 · Design and operational definitions | one | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L65 · Design and operational definitions | one | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L81 · Design and operational definitions | half | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L82 · Design and operational definitions | 0.5 | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L89 · Analysed populations | 2.0 | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4], [design.json][d2], [glossary.json][d14] |
| M L98 · Study questions, cited releases and definitions | four | [report_tables.py][d1] | [design.json][d2] |
| M L99 · Study questions, cited releases and definitions | four | [report_tables.py][d1] | [design.json][d2] |
| M L99 · Study questions, cited releases and definitions | four | [report_tables.py][d1] | [design.json][d2] |
| M L101 · Study questions, cited releases and definitions | three | [report_tables.py][d1] | [design.json][d2] |
| M L110 · Study questions, cited releases and definitions | four | [report_tables.py][d1] | [design.json][d2] |
| M L110 · Study questions, cited releases and definitions | three | [report_tables.py][d1] | [design.json][d2] |
| M L111 · Study questions, cited releases and definitions | four | [report_tables.py][d1] | [design.json][d2] |
| M L120 · Study questions, cited releases and definitions | two | [report_tables.py][d1] | [design.json][d2] |
| M L191 · Analysed populations | 2.0 | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4], [design.json][d2], [glossary.json][d14] |
| M L191 · Analysed populations | 2.0 | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4], [design.json][d2], [glossary.json][d14] |
| M L194 · Ordinary-reading practice sensitivity | 360 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L194 · Ordinary-reading practice sensitivity | 0 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L194 · Ordinary-reading practice sensitivity | two | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L196 · Analysed populations | one | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4] |
| M L197 · Analysed populations | 242 | [check_results.py][d3], [report_tables.py][d1] | [1.tsv][d4] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Cohort | 2.0 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Cohort | 18 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Cohort | 19 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Cohort | 1 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 34 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 8.3 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 23 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 52 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 10 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Age and gender | 8 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Language and other available charac | 88.54% | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Language and other available charac | 3 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L208 · cohorts · ZuCo 2.0: 18 shared; 19 recorded, 1 discarded f · 1 · Language and other available charac | 2 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Cohort | 44 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Cohort | 58 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 18 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 64 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 22.6 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 7.8 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 30 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 9 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Age and gender | 5 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Language and other available charac | 37 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Language and other available charac | 7 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Language and other available charac | 8 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L210 · cohorts · ROAMM: 44 of 58 recruited · 2 · Language and other available charac | 1 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Cohort | 360 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Age and gender | 22.8 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Age and gender | 238 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Age and gender | 117 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Age and gender | 5 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Language and other available charac | First | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Language and other available charac | 29 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Language and other available charac | 289 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L212 · cohorts · OneStop: full release, 360 · 3 · Language and other available charac | 264 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Cohort | 180 | [report_tables.py][d1], [participant_characteristics.py][d39] | [cohorts.tsv][d42], [derived.json][d40], [release.json][d41] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 18 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 52 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 23.44 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 6.40 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 21 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 120 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 56 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Age and gender | 4 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 5 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 4 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 146 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 34 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 127 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 138 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 22 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 1 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L214 · cohorts · OneStop: ordinary-reading subset, 180 (derived) · 4 · Language and other available charac | 1 | [report_tables.py][d1] | [cohorts.tsv][d42] |
| M L218 · Release metadata | 1.0 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L218 · Release metadata | 2.0 | [participant_characteristics.py][d39], [report_tables.py][d1] | [design.json][d2], [release.json][d41], [glossary.json][d14] |
| M L220 · Release metadata | 2.0 | [participant_characteristics.py][d39], [report_tables.py][d1] | [design.json][d2], [release.json][d41], [glossary.json][d14] |
| M L221 · Release metadata | 4.0 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L221 · Release metadata | 4.0 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L223 · Release metadata | 4.0 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L227 · Release metadata | 1.3 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L227 · Release metadata | 0 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L227 · Release metadata | 30 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L227 · Release metadata | 2026 | [participant_characteristics.py][d39] | [design.json][d2], [release.json][d41] |
| M L234 · Table 1 description | three | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | 54 | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | 162 | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | 330 | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | 324 | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | six | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L234 · Table 1 description | 65 | [check_results.py][d3], [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36], [participant_characteristics.py][d39] | [1.tsv][d4], [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38], [derived.json][d40], [release.json][d41] |
| M L244 · 1 · ZuCo 2.0 · 1 · Corpus | 2.0 | [report_tables.py][d1], [check_results.py][d3] | [1.tsv][d4] |
| M L244 · 1 · ZuCo 2.0 · 1 · Readers | 18 | [report_tables.py][d1] | [1.tsv][d4] |
| M L244 · 1 · ZuCo 2.0 · 1 · Items | 46 | [report_tables.py][d1] | [1.tsv][d4] |
| M L244 · 1 · ZuCo 2.0 · 1 · Trials | 828 | [report_tables.py][d1] | [1.tsv][d4] |
| M L244 · 1 · ZuCo 2.0 · 1 · Correct | 86.4% | [report_tables.py][d1] | [1.tsv][d4] |
| M L244 · 1 · ZuCo 2.0 · 1 · Split | 18 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Readers | 44 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Items | 50 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Trials | 2,200 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Correct | 61.8% | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Split | 44 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Label provenance | 220 | [report_tables.py][d1] | [1.tsv][d4] |
| M L245 · 1 · ROAMM · 2 · Label provenance | 220 | [report_tables.py][d1] | [1.tsv][d4] |
| M L246 · 1 · OneStop (ordinary) · 3 · Readers | 180 | [report_tables.py][d1] | [1.tsv][d4] |
| M L246 · 1 · OneStop (ordinary) · 3 · Items | 330 | [report_tables.py][d1] | [1.tsv][d4] |
| M L246 · 1 · OneStop (ordinary) · 3 · Trials | 10,078 | [report_tables.py][d1] | [1.tsv][d4] |
| M L246 · 1 · OneStop (ordinary) · 3 · Correct | 80.7% | [report_tables.py][d1] | [1.tsv][d4] |
| M L246 · 1 · OneStop (ordinary) · 3 · Split | 10 | [report_tables.py][d1] | [1.tsv][d4] |
| M L253 · ZuCo reconstruction | two | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L253 · ZuCo reconstruction | 17 | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L253 · ZuCo reconstruction | 18 | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L253 · ZuCo reconstruction | 0.2 | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L254 · ZuCo reconstruction | 86.35% | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L254 · ZuCo reconstruction | 86.36% | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L255 · ZuCo reconstruction | 828 | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L255 · ZuCo reconstruction | 113 | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L255 · ZuCo reconstruction | 13.6% | [audit_labels_corrected.py][d43], [check_results.py][d3] | [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L258 · ROAMM released accuracy | 220 | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L258 · ROAMM released accuracy | 220 | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L259 · ROAMM released accuracy | one | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L259 · ROAMM released accuracy | ten | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L259 · ROAMM released accuracy | five | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L259 · ROAMM released accuracy | 44 | [audit_roamm_assemble.py][d34], [check_results.py][d3] | [label_audit.json][d46] |
| M L271 · AUC under different evaluation contracts | one | [report_tables.py][d1] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47] |
| M L281 · Worked arithmetic, hypothetical inputs | four | [worked_examples.py][d48] | [design.json][d2] |
| M L281 · Worked arithmetic, hypothetical inputs | 17 | [worked_examples.py][d48] | [design.json][d2] |
| M L281 · Worked arithmetic, hypothetical inputs | 4 | [worked_examples.py][d48] | [design.json][d2] |
| M L281 · Worked arithmetic, hypothetical inputs | 17 | [worked_examples.py][d48] | [design.json][d2] |
| M L285 · Shared-material comparisons | second | [audit_r2_content_item.py][d7], [report_tables.py][d1] | [r2_results.json][d8], [4.tsv][d9] |
| M L289 · Worked arithmetic, hypothetical inputs | 20 | [worked_examples.py][d48] | [design.json][d2] |
| M L289 · Worked arithmetic, hypothetical inputs | 25 | [worked_examples.py][d48] | [design.json][d2] |
| M L289 · Worked arithmetic, hypothetical inputs | +5 | [worked_examples.py][d48] | [design.json][d2] |
| M L304 · ZuCo model settings | = 1.0 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L304 · ZuCo model settings | 1,000 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L304 · ZuCo model settings | 100 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L304 · ZuCo model settings | 3 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L306 · ZuCo model settings | one | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L308 · ZuCo model settings | ninth | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L309 · Channel and gaze feature definitions | ninth | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L313 · ROAMM fixed and tuned controls | four | [roamm_controls.py][d17] | [controls.json][d18] |
| M L314 · ROAMM fixed and tuned controls | zero | [roamm_controls.py][d17] | [controls.json][d18] |
| M L315 · ROAMM fixed and tuned controls | 1.0 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L315 · ROAMM fixed and tuned controls | 1,000 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L316 · Independent numeric preprocessing check | 0.005 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | two | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.5756 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.5223 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.5762 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.5212 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.013 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | 0.051 | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L317 · Independent numeric preprocessing check | two | [roamm_fixed_refit.py][d54] | [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L321 · Missing pooled gaze | 16 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L321 · Missing pooled gaze | 18 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L321 · Missing pooled gaze | 0.745 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L321 · Missing pooled gaze | 0.871 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L321 · Missing pooled gaze | 349 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L322 · Missing pooled gaze | 46 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L323 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L323 · Missing pooled gaze | nine | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L323 · Missing pooled gaze | 18 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L325 · Missing pooled gaze | 0.524 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L325 · Missing pooled gaze | 0.500 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L325 · Missing pooled gaze | 0.500 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L327 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L327 · Missing pooled gaze | 0.500 | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L328 · Reporting-population sensitivity | 16 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L332 · Channel and gaze feature definitions | second | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L333 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L333 · Channel and gaze feature definitions | 128 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L333 · Channel and gaze feature definitions | 129 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L335 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L335 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L336 · Theta/alpha floor sensitivity | 1,372 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L336 · Theta/alpha floor sensitivity | 2,200 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L336 · Theta/alpha floor sensitivity | 17 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L336 · Theta/alpha floor sensitivity | 44 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L336 · Theta/alpha floor sensitivity | 1e12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L337 · Theta/alpha floor sensitivity | 128 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L337 · Theta/alpha floor sensitivity | 129 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L337 · Theta/alpha floor sensitivity | 128 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L337 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L339 · Workload ladder and arithmetic controls | 315 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L339 · Workload ladder and arithmetic controls | 105 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L339 · Workload ladder and arithmetic controls | 105 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L339 · Workload ladder and arithmetic controls | 105 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L340 · Workload ladder and arithmetic controls | first | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L340 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L341 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L341 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L341 · Workload ladder and arithmetic controls | zero | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L343 · Channel and gaze feature definitions | 256 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L343 · Channel and gaze feature definitions | 256 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L344 · Channel and gaze feature definitions | 512 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L344 · Channel and gaze feature definitions | 4 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L344 · Channel and gaze feature definitions | 8 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L344 · Channel and gaze feature definitions | 8 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L344 · Channel and gaze feature definitions | 12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L346 · Channel and gaze feature definitions | two | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L353 · Coarse temporal probes | single | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62], [reader_sensitivity.py][d10], [report_tables.py][d1] | [8.tsv][d63], [feature_census.json][d53], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L353 · Coarse temporal probes | five | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62], [reader_sensitivity.py][d10], [report_tables.py][d1] | [8.tsv][d63], [feature_census.json][d53], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L354 · Coarse temporal probes | one | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62], [reader_sensitivity.py][d10], [report_tables.py][d1] | [8.tsv][d63], [feature_census.json][d53], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L369 · ZuCo model settings | zero | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L369 · ZuCo model settings | 0.1 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L370 · ZuCo model settings | zero | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L370 · ZuCo model settings | one | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L370 · ZuCo model settings | 1 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L370 · ZuCo model settings | 10 | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L370 · ZuCo model settings | one | [audit_r1_sklearn.py][d49], [audit_r1_neural.py][d50] | [design.json][d2], [sklearn.json][d51] |
| M L376 · Earlier gaze tuning comparison | 0.02 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L378 · Earlier gaze tuning comparison | 0.522 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L380 · Earlier gaze tuning comparison | 0.520 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L380 · Earlier gaze tuning comparison | 0.522 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L381 · Earlier gaze tuning comparison | 0.522 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L382 · Earlier gaze tuning comparison | 0.522 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6], [sklearn.json][d51] |
| M L399 · Table 2 description | first | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L399 · Table 2 description | single | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L409 · 2 · CI / LOSO · 3 · Meaning | one | [report_tables.py][d1] | [2.tsv][d64] |
| M L418 · 2 · Item / trial · 12 · Meaning | one | [report_tables.py][d1] | [2.tsv][d64] |
| M L421 · 2 · Fusion / compact EEG · 15 · Meaning | 1e-12 | [report_tables.py][d1] | [2.tsv][d64] |
| M L421 · 2 · Fusion / compact EEG · 15 · Meaning | 1e-12 | [report_tables.py][d1] | [2.tsv][d64] |
| M L426 · 2 · Masked multitask MLP · 20 · Meaning | Zero | [report_tables.py][d1] | [2.tsv][d64] |
| M L429 · 2 · Eligible reader · 23 · Meaning | four | [report_tables.py][d1] | [2.tsv][d64] |
| M L439 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | zero | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | zero | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | 325 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L440 · Workload ladder and arithmetic controls | 328 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L441 · Workload ladder and arithmetic controls | 105 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L443 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L443 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L444 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L444 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L444 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L447 · Workload ladder and arithmetic controls | 6,282 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L450 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L450 · Workload ladder and arithmetic controls | 315 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L450 · Workload ladder and arithmetic controls | 2 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L450 · Workload ladder and arithmetic controls | 210 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L451 · Workload ladder and arithmetic controls | third | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L451 · Workload ladder and arithmetic controls | 0 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L451 · Workload ladder and arithmetic controls | 52 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L451 · Workload ladder and arithmetic controls | 53 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L451 · Workload ladder and arithmetic controls | 104 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L454 · Workload ladder and arithmetic controls | 159 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L458 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L459 · Workload ladder and arithmetic controls | 6,282 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L459 · Workload ladder and arithmetic controls | 828 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L462 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L462 · Workload ladder and arithmetic controls | first | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L464 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L464 · Workload ladder and arithmetic controls | 2 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L464 · Workload ladder and arithmetic controls | 0 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L464 · Workload ladder and arithmetic controls | 52 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L464 · Workload ladder and arithmetic controls | 3 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L469 · Reader eligibility | four | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L473 · Matched error selection | 1,000 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L478 · Matched error selection | 1 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L478 · Matched error selection | 0.1 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L479 · Matched error selection | one | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L479 · Matched error selection | billionth | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L480 · Matched error selection | 42 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L486 · Worked arithmetic, hypothetical inputs | one | [worked_examples.py][d48] | [design.json][d2] |
| M L488 · Worked arithmetic, hypothetical inputs | 1 | [worked_examples.py][d48] | [design.json][d2] |
| M L488 · Worked arithmetic, hypothetical inputs | 1 | [worked_examples.py][d48] | [design.json][d2] |
| M L490 · Worked arithmetic, hypothetical inputs | 46 | [worked_examples.py][d48] | [design.json][d2] |
| M L490 · Worked arithmetic, hypothetical inputs | 10% | [worked_examples.py][d48] | [design.json][d2] |
| M L490 · Worked arithmetic, hypothetical inputs | five | [worked_examples.py][d48] | [design.json][d2] |
| M L493 · Worked arithmetic, hypothetical inputs | 0.8 | [worked_examples.py][d48] | [design.json][d2] |
| M L493 · Worked arithmetic, hypothetical inputs | 0.2 | [worked_examples.py][d48] | [design.json][d2] |
| M L493 · Worked arithmetic, hypothetical inputs | sixth | [worked_examples.py][d48] | [design.json][d2] |
| M L493 · Worked arithmetic, hypothetical inputs | 46 | [worked_examples.py][d48] | [design.json][d2] |
| M L494 · Worked arithmetic, hypothetical inputs | five | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | six | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | two | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | 2 | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | 5 | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | = 0.40 | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | 2 | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | 6 | [worked_examples.py][d48] | [design.json][d2] |
| M L495 · Worked arithmetic, hypothetical inputs | 0.33 | [worked_examples.py][d48] | [design.json][d2] |
| M L501 · Transfer to held-out readers | one | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L505 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L506 · Reader eligibility | 0.5 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L506 · Reader eligibility | 0.5 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L507 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 0 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 18 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 0 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 44 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 0 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | 180 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | three | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L509 · Reader eligibility | four | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L510 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L510 · Reader eligibility | 18 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L510 · Reader eligibility | 44 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L510 · Reader eligibility | 180 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L510 · Reader eligibility | 16 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L511 · Reader eligibility | zero | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L511 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| M L517 · Design and operational definitions | 95% | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L524 · ZuCo reader AUCs | six | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L524 · ZuCo reader AUCs | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L525 · Neural signed-rank family | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L525 · Neural signed-rank family | 0.029 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L525 · Neural signed-rank family | 0.034 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L525 · Neural signed-rank family | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L525 · Neural signed-rank family | 0.203 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L526 · ZuCo reader AUCs | six | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L527 · Fixed page models | six | [audit_roamm_loso.py][d66] | [roamm_loso_results.json][d67] |
| M L528 · Design and operational definitions | 0.5 | [report_tables.py][d1] | [design.json][d2], [glossary.json][d14] |
| M L530 · ROAMM fixed and tuned controls | eight | [roamm_controls.py][d17] | [controls.json][d18] |
| M L536 · Pointwise analysis thresholds | 0.60 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L536 · Pointwise analysis thresholds | 0.03 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L536 · Pointwise analysis thresholds | 0.10 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L537 · Pointwise analysis thresholds | 0.60 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L537 · Pointwise analysis thresholds | 0.03 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L537 · Pointwise analysis thresholds | 0.10 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L538 · Pointwise analysis thresholds | ten | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L561 · Study design | 0.56 | [generate_figures.py][d68], [reader_sensitivity.py][d10], [report_tables.py][d1], [audit_roamm_loso.py][d66] | [figure_values.json][d69], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [roamm_loso_results.json][d67] |
| M L561 · Study design | 0.58 | [generate_figures.py][d68], [reader_sensitivity.py][d10], [report_tables.py][d1], [audit_roamm_loso.py][d66] | [figure_values.json][d69], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [roamm_loso_results.json][d67] |
| M L561 · Study design | 0.53 | [generate_figures.py][d68], [reader_sensitivity.py][d10], [report_tables.py][d1], [audit_roamm_loso.py][d66] | [figure_values.json][d69], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [roamm_loso_results.json][d67] |
| M L563 · Study design | three | [generate_figures.py][d68], [reader_sensitivity.py][d10], [report_tables.py][d1], [audit_roamm_loso.py][d66] | [figure_values.json][d69], [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [roamm_loso_results.json][d67] |
| M L564 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L564 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L565 · OneStop full and level-pooled keys | 330 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 10,078 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 180 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 360 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.526 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.511 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.542 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.516 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.499 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.533 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L565 · OneStop full and level-pooled keys | 0.115 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L580 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L580 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L581 · ZuCo reader AUCs | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L581 · ZuCo reader AUCs | 0.060 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L582 · Neural signed-rank family | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L582 · Neural signed-rank family | 0.029 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L582 · Neural signed-rank family | 0.034 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L582 · Neural signed-rank family | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L582 · Neural signed-rank family | 0.203 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L583 · ZuCo reader AUCs | 0.503 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L587 · ZuCo reader AUCs | fourteen | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L588 · Neural signed-rank family | 1 | [reader_sensitivity.py][d10], [audit_labels_corrected.py][d43], [check_results.py][d3] | [chance_tests.json][d58], [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L588 · Neural signed-rank family | 12 | [reader_sensitivity.py][d10], [audit_labels_corrected.py][d43], [check_results.py][d3] | [chance_tests.json][d58], [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L588 · Neural signed-rank family | 46 | [reader_sensitivity.py][d10], [audit_labels_corrected.py][d43], [check_results.py][d3] | [chance_tests.json][d58], [corrected_labels.json][d44], [accuracy_gate.json][d45] |
| M L593 · Table 3 description | 95% | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L594 · Table 3 description | six | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L594 · Table 3 description | one | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L596 · Table 3 description | fourteen | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L596 · Table 3 description | six | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L596 · Table 3 description | seven | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L596 · Table 3 description | 0.1 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L597 · Table 3 description | three | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L597 · Table 3 description | 0.1 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 95% | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.517 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.469 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.565 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.534 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.487 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.580 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.530 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.487 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L598 · Table 3 description | 0.574 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | three | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 16 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.521 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.471 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.572 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.540 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.489 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.587 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.531 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.483 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L599 · Table 3 description | 0.579 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | 16 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | two | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | 0.029 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | 0.034 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | seven | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | 0.203 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L600 · Table 3 description | seven | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 16 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 10,000 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 0 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 0.628 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L601 · Table 3 description | 0.634 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [chance_tests.json][d58], [reader_sensitivity.json][d47], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L608 · 3 · column headings · AUC (18) | 18 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L608 · 3 · column headings · 95% CI (18) | 95% | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L608 · 3 · column headings · 95% CI (18) | 18 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L608 · 3 · column headings · p (18) | 18 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L608 · 3 · column headings · AUC (16) [95% CI] | 16 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L608 · 3 · column headings · AUC (16) [95% CI] | 95% | [report_tables.py][d1], [reader_sensitivity.py][d10] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · AUC (18) | 0.522 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · 95% CI (18) | 0.430 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · 95% CI (18) | 0.616 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · p (18) | 1.000 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · AUC (16) [95% CI] | 0.546 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · AUC (16) [95% CI] | 0.453 | [report_tables.py][d1] | [3.tsv][d15] |
| M L610 · 3 · Logistic regression (EEG+gaze) · 1 · AUC (16) [95% CI] | 0.644 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · AUC (18) | 0.549 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · 95% CI (18) | 0.488 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · 95% CI (18) | 0.610 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · p (18) | 0.557 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · AUC (16) [95% CI] | 0.560 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · AUC (16) [95% CI] | 0.493 | [report_tables.py][d1] | [3.tsv][d15] |
| M L611 · 3 · Gradient boosting (EEG+gaze) · 2 · AUC (16) [95% CI] | 0.629 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · AUC (18) | 0.524 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · 95% CI (18) | 0.437 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · 95% CI (18) | 0.623 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · p (18) | 1.000 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · AUC (16) [95% CI] | 0.544 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · AUC (16) [95% CI] | 0.451 | [report_tables.py][d1] | [3.tsv][d15] |
| M L612 · 3 · Logistic regression (EEG) · 3 · AUC (16) [95% CI] | 0.646 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · AUC (18) | 0.546 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · 95% CI (18) | 0.490 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · 95% CI (18) | 0.601 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · p (18) | 0.665 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · AUC (16) [95% CI] | 0.554 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · AUC (16) [95% CI] | 0.493 | [report_tables.py][d1] | [3.tsv][d15] |
| M L613 · 3 · Gradient boosting (EEG) · 4 · AUC (16) [95% CI] | 0.613 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · AUC (18) | 0.522 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · 95% CI (18) | 0.491 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · 95% CI (18) | 0.555 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · p (18) | 0.985 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · AUC (16) [95% CI] | 0.523 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · AUC (16) [95% CI] | 0.488 | [report_tables.py][d1] | [3.tsv][d15] |
| M L614 · 3 · Logistic regression (gaze) · 5 · AUC (16) [95% CI] | 0.559 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · Seeds | 1 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · AUC (18) | 0.501 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · 95% CI (18) | 0.447 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · 95% CI (18) | 0.554 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · p (18) | 1.000 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · AUC (16) [95% CI] | 0.501 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · AUC (16) [95% CI] | 0.441 | [report_tables.py][d1] | [3.tsv][d15] |
| M L615 · 3 · Gradient boosting (gaze) · 6 · AUC (16) [95% CI] | 0.561 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · Seeds | 5 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · AUC (18) | 0.513 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · 95% CI (18) | 0.461 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · 95% CI (18) | 0.561 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · p (18) | 0.523 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · AUC (16) [95% CI] | 0.516 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · AUC (16) [95% CI] | 0.459 | [report_tables.py][d1] | [3.tsv][d15] |
| M L617 · 3 · Masked MLP (multitask) · 7 · AUC (16) [95% CI] | 0.569 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · Seeds | 5 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · AUC (18) | 0.541 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · 95% CI (18) | 0.495 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · 95% CI (18) | 0.589 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · p (18) | 0.060 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · AUC (16) [95% CI] | 0.550 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · AUC (16) [95% CI] | 0.500 | [report_tables.py][d1] | [3.tsv][d15] |
| M L618 · 3 · PoE-VAE (vanilla) · 8 · AUC (16) [95% CI] | 0.600 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · Seeds | 5 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · AUC (18) | 0.536 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · 95% CI (18) | 0.484 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · 95% CI (18) | 0.589 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · p (18) | 0.108 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · AUC (16) [95% CI] | 0.541 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · AUC (16) [95% CI] | 0.480 | [report_tables.py][d1] | [3.tsv][d15] |
| M L619 · 3 · PoE-VAE (tempered) · 9 · AUC (16) [95% CI] | 0.599 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · Seeds | 5 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · AUC (18) | 0.545 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · 95% CI (18) | 0.503 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · 95% CI (18) | 0.589 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · p (18) | 0.060 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · AUC (16) [95% CI] | 0.550 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · AUC (16) [95% CI] | 0.504 | [report_tables.py][d1] | [3.tsv][d15] |
| M L620 · 3 · PoE-VAE (KL-annealed) · 10 · AUC (16) [95% CI] | 0.597 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · Seeds | 5 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · AUC (18) | 0.563 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · 95% CI (18) | 0.499 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · 95% CI (18) | 0.630 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · p (18) | 0.108 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · AUC (16) [95% CI] | 0.562 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · AUC (16) [95% CI] | 0.489 | [report_tables.py][d1] | [3.tsv][d15] |
| M L622 · 3 · Word-level gaze GRU · 11 · AUC (16) [95% CI] | 0.637 | [report_tables.py][d1] | [3.tsv][d15] |
| M L630 · Pointwise analysis thresholds | Nine | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | fourteen | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | 0.60 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | 0.55 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | 0.65 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | zero | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L630 · Pointwise analysis thresholds | fourteen | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L631 · Pointwise analysis thresholds | five | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L631 · Pointwise analysis thresholds | 0.60 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L632 · Pointwise analysis thresholds | 0.616 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L632 · Pointwise analysis thresholds | 0.610 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L632 · Pointwise analysis thresholds | 0.623 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L632 · Pointwise analysis thresholds | 0.601 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L632 · Pointwise analysis thresholds | 0.630 | [audit_r4_equivalence.py][d5], [reader_sensitivity.py][d10], [report_tables.py][d1] | [equivalence.json][d6], [3.tsv][d15], [S-1.tsv][d16] |
| M L633 · Word-level interval replay | 18 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L633 · Word-level interval replay | 0.499 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L633 · Word-level interval replay | 0.630 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L633 · Word-level interval replay | 42 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L633 · Word-level interval replay | 0.628 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L633 · Word-level interval replay | 0.634 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L634 · ZuCo reader AUCs | nine | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L634 · ZuCo reader AUCs | five | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L638 · Shared-material comparisons | 0.699 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L638 · Shared-material comparisons | 1e-4 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L638 · Shared-material comparisons | 0.617 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L638 · Shared-material comparisons | 0.563 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [r2_results.json][d8], [4.tsv][d9], [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L639 · Paired effects in the prediction figure | -0.136 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L639 · Paired effects in the prediction figure | 95% | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L639 · Paired effects in the prediction figure | -0.193 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L639 · Paired effects in the prediction figure | -0.082 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L639 · Paired effects in the prediction figure | five | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L640 · Word-level interval replay | five | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L642 · Paired effects in the prediction figure | first | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L642 · Paired effects in the prediction figure | one | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L642 · Paired effects in the prediction figure | five | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L651 · Table 4 description | 360 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L651 · Table 4 description | 0.516 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L651 · Table 4 description | 0.499 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L651 · Table 4 description | 0.533 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L651 · Table 4 description | 0.115 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L653 · Table 4 description | 0.60 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L653 · Table 4 description | 360 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L653 · Table 4 description | 0.115 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L655 · Table 4 description | zero | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L655 · Table 4 description | two | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L655 · Table 4 description | 16 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L655 · Table 4 description | 10,000 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L655 · Table 4 description | 0 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L664 · 4 · ZuCo · 1 · item difficulty (no sensors) · AUC / Δ | 0.699 | [report_tables.py][d1] | [4.tsv][d9] |
| M L664 · 4 · ZuCo · 1 · item difficulty (no sensors) · p | <.001 | [report_tables.py][d1] | [4.tsv][d9] |
| M L665 · 4 · ZuCo · 2 · sentence length only · AUC / Δ | 0.617 | [report_tables.py][d1] | [4.tsv][d9] |
| M L665 · 4 · ZuCo · 2 · sentence length only · p | 0.018 | [report_tables.py][d1] | [4.tsv][d9] |
| M L666 · 4 · ZuCo · 3 · best sensing model (word-sequence GRU), 18 re · Predictor | 18 | [report_tables.py][d1] | [4.tsv][d9] |
| M L666 · 4 · ZuCo · 3 · best sensing model (word-sequence GRU), 18 re · AUC / Δ | 0.563 | [report_tables.py][d1] | [4.tsv][d9] |
| M L666 · 4 · ZuCo · 3 · best sensing model (word-sequence GRU), 18 re · p | 0.108 | [report_tables.py][d1] | [4.tsv][d9] |
| M L667 · 4 · ZuCo · 4 · same gaze GRU, 16-reader sensitivity [95% CI] · Predictor | 16 | [report_tables.py][d1] | [4.tsv][d9] |
| M L667 · 4 · ZuCo · 4 · same gaze GRU, 16-reader sensitivity [95% CI] · Predictor | 95% | [report_tables.py][d1] | [4.tsv][d9] |
| M L667 · 4 · ZuCo · 4 · same gaze GRU, 16-reader sensitivity [95% CI] · AUC / Δ | 0.562 | [report_tables.py][d1] | [4.tsv][d9] |
| M L667 · 4 · ZuCo · 4 · same gaze GRU, 16-reader sensitivity [95% CI] · AUC / Δ | 0.489 | [report_tables.py][d1] | [4.tsv][d9] |
| M L667 · 4 · ZuCo · 4 · same gaze GRU, 16-reader sensitivity [95% CI] · AUC / Δ | 0.637 | [report_tables.py][d1] | [4.tsv][d9] |
| M L669 · 4 · ROAMM · 5 · item difficulty · AUC / Δ | 0.531 | [report_tables.py][d1] | [4.tsv][d9] |
| M L669 · 4 · ROAMM · 5 · item difficulty · p | 0.078 | [report_tables.py][d1] | [4.tsv][d9] |
| M L670 · 4 · ROAMM · 6 · gaze · AUC / Δ | 0.579 | [report_tables.py][d1] | [4.tsv][d9] |
| M L670 · 4 · ROAMM · 6 · gaze · p | <.001 | [report_tables.py][d1] | [4.tsv][d9] |
| M L671 · 4 · ROAMM · 7 · gaze + difficulty AUC [95% CI] · Predictor | 95% | [report_tables.py][d1] | [4.tsv][d9] |
| M L671 · 4 · ROAMM · 7 · gaze + difficulty AUC [95% CI] · AUC / Δ | 0.570 | [report_tables.py][d1] | [4.tsv][d9] |
| M L671 · 4 · ROAMM · 7 · gaze + difficulty AUC [95% CI] · AUC / Δ | 0.541 | [report_tables.py][d1] | [4.tsv][d9] |
| M L671 · 4 · ROAMM · 7 · gaze + difficulty AUC [95% CI] · AUC / Δ | 0.601 | [report_tables.py][d1] | [4.tsv][d9] |
| M L672 · 4 · ROAMM · 8 · gaze+difficulty - difficulty · AUC / Δ | +0.039 | [report_tables.py][d1] | [4.tsv][d9] |
| M L672 · 4 · ROAMM · 8 · gaze+difficulty - difficulty · p | 0.002 | [report_tables.py][d1] | [4.tsv][d9] |
| M L674 · 4 · OneStop · 9 · full-key item difficulty [95% CI] · Predictor | 95% | [report_tables.py][d1] | [4.tsv][d9] |
| M L674 · 4 · OneStop · 9 · full-key item difficulty [95% CI] · AUC / Δ | 0.644 | [report_tables.py][d1] | [4.tsv][d9] |
| M L674 · 4 · OneStop · 9 · full-key item difficulty [95% CI] · AUC / Δ | 0.628 | [report_tables.py][d1] | [4.tsv][d9] |
| M L674 · 4 · OneStop · 9 · full-key item difficulty [95% CI] · AUC / Δ | 0.660 | [report_tables.py][d1] | [4.tsv][d9] |
| M L674 · 4 · OneStop · 9 · full-key item difficulty [95% CI] · p | <.001 | [report_tables.py][d1] | [4.tsv][d9] |
| M L675 · 4 · OneStop · 10 · gaze (reader-grouped) · AUC / Δ | 0.533 | [report_tables.py][d1] | [4.tsv][d9] |
| M L675 · 4 · OneStop · 10 · gaze (reader-grouped) · p | <.001 | [report_tables.py][d1] | [4.tsv][d9] |
| M L676 · 4 · OneStop · 11 · pooled gaze GB, reader-grouped [95% CI] · Predictor | 95% | [report_tables.py][d1] | [4.tsv][d9] |
| M L676 · 4 · OneStop · 11 · pooled gaze GB, reader-grouped [95% CI] · AUC / Δ | 0.511 | [report_tables.py][d1] | [4.tsv][d9] |
| M L676 · 4 · OneStop · 11 · pooled gaze GB, reader-grouped [95% CI] · AUC / Δ | 0.497 | [report_tables.py][d1] | [4.tsv][d9] |
| M L676 · 4 · OneStop · 11 · pooled gaze GB, reader-grouped [95% CI] · AUC / Δ | 0.526 | [report_tables.py][d1] | [4.tsv][d9] |
| M L676 · 4 · OneStop · 11 · pooled gaze GB, reader-grouped [95% CI] · p | 0.178 | [report_tables.py][d1] | [4.tsv][d9] |
| M L677 · 4 · OneStop · 12 · gaze (full-key item holdout) [95% CI] · Predictor | 95% | [report_tables.py][d1] | [4.tsv][d9] |
| M L677 · 4 · OneStop · 12 · gaze (full-key item holdout) [95% CI] · AUC / Δ | 0.526 | [report_tables.py][d1] | [4.tsv][d9] |
| M L677 · 4 · OneStop · 12 · gaze (full-key item holdout) [95% CI] · AUC / Δ | 0.511 | [report_tables.py][d1] | [4.tsv][d9] |
| M L677 · 4 · OneStop · 12 · gaze (full-key item holdout) [95% CI] · AUC / Δ | 0.542 | [report_tables.py][d1] | [4.tsv][d9] |
| M L677 · 4 · OneStop · 12 · gaze (full-key item holdout) [95% CI] · p | 0.0006 | [report_tables.py][d1] | [4.tsv][d9] |
| M L678 · 4 · OneStop · 13 · same split, practice trials excluded · AUC / Δ | 0.516 | [report_tables.py][d1] | [4.tsv][d9] |
| M L678 · 4 · OneStop · 13 · same split, practice trials excluded · AUC / Δ | 0.499 | [report_tables.py][d1] | [4.tsv][d9] |
| M L678 · 4 · OneStop · 13 · same split, practice trials excluded · AUC / Δ | 0.533 | [report_tables.py][d1] | [4.tsv][d9] |
| M L678 · 4 · OneStop · 13 · same split, practice trials excluded · p | 0.115 | [report_tables.py][d1] | [4.tsv][d9] |
| M L679 · 4 · OneStop · 14 · paired gaze minus full-key difficulty · AUC / Δ | -0.111 | [report_tables.py][d1] | [4.tsv][d9] |
| M L679 · 4 · OneStop · 14 · paired gaze minus full-key difficulty · AUC / Δ | -0.132 | [report_tables.py][d1] | [4.tsv][d9] |
| M L679 · 4 · OneStop · 14 · paired gaze minus full-key difficulty · AUC / Δ | -0.090 | [report_tables.py][d1] | [4.tsv][d9] |
| M L679 · 4 · OneStop · 14 · paired gaze minus full-key difficulty · p | <.001 | [report_tables.py][d1] | [4.tsv][d9] |
| M L685 · Reader and training-seed variation | seven | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L686 · Reader and training-seed variation | 0.01 | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L686 · Reader and training-seed variation | 0.03 | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L686 · Reader and training-seed variation | 0.08 | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L686 · Reader and training-seed variation | 0.10 | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L687 · Reader and training-seed variation | 0.14 | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L687 · Reader and training-seed variation | seven | [reader_sensitivity.py][d10] | [variability.json][d70] |
| M L701 · 5 · Seven corrected-label configurations · 1 · Scope | Seven | [report_tables.py][d1], [reader_sensitivity.py][d10] | [5.tsv][d71], [variability.json][d70] |
| M L701 · 5 · Seven corrected-label configurations · 1 · Seed SD | .01 | [report_tables.py][d1] | [5.tsv][d71] |
| M L701 · 5 · Seven corrected-label configurations · 1 · Seed SD | .03 | [report_tables.py][d1] | [5.tsv][d71] |
| M L701 · 5 · Seven corrected-label configurations · 1 · Reader SD | .08 | [report_tables.py][d1] | [5.tsv][d71] |
| M L701 · 5 · Seven corrected-label configurations · 1 · Reader SD | .10 | [report_tables.py][d1] | [5.tsv][d71] |
| M L702 · 5 · Word-level gaze GRU · 2 · Seed SD | .006 | [report_tables.py][d1] | [5.tsv][d71] |
| M L702 · 5 · Word-level gaze GRU · 2 · Reader SD | .143 | [report_tables.py][d1] | [5.tsv][d71] |
| M L708 · Reporting-population sensitivity | 0.563 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 18 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.562 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.489 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.637 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 18 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.522 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.549 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 16 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.546 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.453 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.644 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.560 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.493 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L708 · Reporting-population sensitivity | 0.629 | [reader_sensitivity.py][d10] | [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| M L710 · ROAMM fixed and tuned controls | 0.043 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 95% | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.017 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.068 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.036 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 95% | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.002 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.070 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L710 · ROAMM fixed and tuned controls | 0.123 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L716 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L716 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L717 · Absolute AUC and paired model differences | 0.40 | [generate_figures.py][d68] | [figure_values.json][d69] |
| M L719 · Channel and gaze feature definitions | 129 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L719 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L719 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| M L721 · Coarse temporal probes | one | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L722 · OneStop full and level-pooled keys | 0.526 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.511 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.542 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.516 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.499 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.533 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L722 · OneStop full and level-pooled keys | 0.115 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [onestop_practice.py][d36] | [item_keys.json][d33], [practice.json][d37], [practice_reader_auc.json][d38] |
| M L723 · ROAMM fixed and tuned controls | 0.056 | [roamm_controls.py][d17], [audit_r2_content_item.py][d7], [report_tables.py][d1] | [controls.json][d18], [r2_results.json][d8], [4.tsv][d9] |
| M L724 · Absolute AUC and paired model differences | 95% | [generate_figures.py][d68] | [figure_values.json][d69] |
| M L725 · Paired effects in the prediction figure | -0.193 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L725 · Paired effects in the prediction figure | -0.082 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L725 · Paired effects in the prediction figure | 0 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L725 · Paired effects in the prediction figure | -0.192 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L725 · Paired effects in the prediction figure | -0.083 | [generate_figures.py][d68], [reader_sensitivity.py][d10] | [figure_values.json][d69], [reader_sensitivity.json][d47] |
| M L750 · ROAMM fixed and tuned controls | 0.039 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L751 · ROAMM fixed and tuned controls | two | [roamm_controls.py][d17] | [controls.json][d18] |
| M L753 · ROAMM fixed and tuned controls | 0.579 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L753 · ROAMM fixed and tuned controls | 1e-4 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L753 · ROAMM fixed and tuned controls | 0.039 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L753 · ROAMM fixed and tuned controls | 0.002 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L754 · Shared-material comparisons | 0.048 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L754 · Shared-material comparisons | 0.004 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L754 · Shared-material comparisons | 0.094 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L754 · Shared-material comparisons | 0.056 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L755 · Shared-material comparisons | 0.531 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L755 · Shared-material comparisons | = 0.078 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L757 · Shared-material comparisons | 0.039 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L758 · Shared-material comparisons | 0.048 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L760 · Shared-material comparisons | 0.03 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.570 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.541 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.601 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.039 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.014 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.064 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L761 · Shared-material comparisons | 0.03 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L765 · Table 6 description | six | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L765 · Table 6 description | single | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L766 · Table 6 description | 128 | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L766 · Table 6 description | 129 | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L766 · Table 6 description | 128 | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L766 · Table 6 description | 1e-12 | [audit_roamm_loso.py][d66], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [roamm_loso_results.json][d67], [8.tsv][d63], [feature_census.json][d53] |
| M L774 · 6 · Gaze only (LR) · 1 · AUC  ±  reader SD | 0.579 | [report_tables.py][d1] | [6.tsv][d72] |
| M L774 · 6 · Gaze only (LR) · 1 · AUC  ±  reader SD | 0.098 | [report_tables.py][d1] | [6.tsv][d72] |
| M L774 · 6 · Gaze only (LR) · 1 · p | <.001 | [report_tables.py][d1] | [6.tsv][d72] |
| M L775 · 6 · Gaze only (GB) · 2 · AUC  ±  reader SD | 0.576 | [report_tables.py][d1] | [6.tsv][d72] |
| M L775 · 6 · Gaze only (GB) · 2 · AUC  ±  reader SD | 0.086 | [report_tables.py][d1] | [6.tsv][d72] |
| M L775 · 6 · Gaze only (GB) · 2 · p | <.001 | [report_tables.py][d1] | [6.tsv][d72] |
| M L776 · 6 · EEG-128 selector, 129 cols (LR) · 3 · Model | 128 | [report_tables.py][d1], [audit_roamm_loso.py][d66] | [6.tsv][d72], [roamm_loso_results.json][d67] |
| M L776 · 6 · EEG-128 selector, 129 cols (LR) · 3 · Model | 129 | [report_tables.py][d1], [audit_roamm_loso.py][d66] | [6.tsv][d72], [roamm_loso_results.json][d67] |
| M L776 · 6 · EEG-128 selector, 129 cols (LR) · 3 · AUC  ±  reader SD | 0.497 | [report_tables.py][d1] | [6.tsv][d72] |
| M L776 · 6 · EEG-128 selector, 129 cols (LR) · 3 · AUC  ±  reader SD | 0.091 | [report_tables.py][d1] | [6.tsv][d72] |
| M L776 · 6 · EEG-128 selector, 129 cols (LR) · 3 · p | 1.000 | [report_tables.py][d1] | [6.tsv][d72] |
| M L777 · 6 · EEG compact (LR) · 4 · AUC  ±  reader SD | 0.504 | [report_tables.py][d1] | [6.tsv][d72] |
| M L777 · 6 · EEG compact (LR) · 4 · AUC  ±  reader SD | 0.111 | [report_tables.py][d1] | [6.tsv][d72] |
| M L777 · 6 · EEG compact (LR) · 4 · p | 1.000 | [report_tables.py][d1] | [6.tsv][d72] |
| M L778 · 6 · EEG+gaze (LR) · 5 · AUC  ±  reader SD | 0.533 | [report_tables.py][d1] | [6.tsv][d72] |
| M L778 · 6 · EEG+gaze (LR) · 5 · AUC  ±  reader SD | 0.099 | [report_tables.py][d1] | [6.tsv][d72] |
| M L778 · 6 · EEG+gaze (LR) · 5 · p | 0.189 | [report_tables.py][d1] | [6.tsv][d72] |
| M L779 · 6 · EEG+gaze (GB) · 6 · AUC  ±  reader SD | 0.522 | [report_tables.py][d1] | [6.tsv][d72] |
| M L779 · 6 · EEG+gaze (GB) · 6 · AUC  ±  reader SD | 0.103 | [report_tables.py][d1] | [6.tsv][d72] |
| M L779 · 6 · EEG+gaze (GB) · 6 · p | 0.469 | [report_tables.py][d1] | [6.tsv][d72] |
| M L781 · 6 · Gaze fixation-sequence GRU^* · 7 · AUC  ±  reader SD | 0.558 | [report_tables.py][d1] | [6.tsv][d72] |
| M L781 · 6 · Gaze fixation-sequence GRU^* · 7 · AUC  ±  reader SD | 0.101 | [report_tables.py][d1] | [6.tsv][d72] |
| M L781 · 6 · Gaze fixation-sequence GRU^* · 7 · p | <.001 | [report_tables.py][d1] | [6.tsv][d72] |
| M L789 · ROAMM fixed and tuned controls | 0.575 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L789 · ROAMM fixed and tuned controls | 0.043 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L789 · ROAMM fixed and tuned controls | 0.017 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L789 · ROAMM fixed and tuned controls | 0.068 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L789 · ROAMM fixed and tuned controls | 0.006 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L791 · ROAMM fixed and tuned controls | 0.036 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L791 · ROAMM fixed and tuned controls | 0.002 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L791 · ROAMM fixed and tuned controls | 0.070 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L791 · ROAMM fixed and tuned controls | 0.123 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L795 · Pointwise analysis thresholds | -0.046 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L795 · Pointwise analysis thresholds | -0.069 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L795 · Pointwise analysis thresholds | -0.023 | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L796 · ROAMM fixed and tuned controls | -0.036 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | -0.045 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | -0.063 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | -0.010 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | -0.069 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | -0.020 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | 0.010 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L796 · ROAMM fixed and tuned controls | 0.006 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | -0.001 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | -0.002 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | -0.014 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | 0.010 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | -0.014 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L798 · ROAMM fixed and tuned controls | 0.009 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L800 · Theta/alpha floor sensitivity | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L800 · Theta/alpha floor sensitivity | 0.05 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L807 · Table 7 description | eight | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L808 · Table 7 description | 1e-12 | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L808 · Table 7 description | 1e-12 | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L810 · Table 7 description | four | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L811 · Table 7 description | zero | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L811 · Table 7 description | 0.005 | [roamm_controls.py][d17], [roamm_fixed_refit.py][d54] | [controls.json][d18], [float_parse.json][d55], [fixed_gb_refit.json][d56] |
| M L817 · 7 · column headings · 95% CI | 95% | [report_tables.py][d1], [roamm_controls.py][d17] | [7.tsv][d73], [controls.json][d18] |
| M L819 · 7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · Mean ΔAUC | -0.036 | [report_tables.py][d1] | [7.tsv][d73] |
| M L819 · 7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · 95% CI | -0.063 | [report_tables.py][d1] | [7.tsv][d73] |
| M L819 · 7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · 95% CI | -0.010 | [report_tables.py][d1] | [7.tsv][d73] |
| M L819 · 7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · Holm p | 0.0104 | [report_tables.py][d1] | [7.tsv][d73] |
| M L820 · 7 · Tuned high-dimensional fusion GB - tuned gaze G · 2 · Mean ΔAUC | -0.045 | [report_tables.py][d1] | [7.tsv][d73] |
| M L820 · 7 · Tuned high-dimensional fusion GB - tuned gaze G · 2 · 95% CI | -0.069 | [report_tables.py][d1] | [7.tsv][d73] |
| M L820 · 7 · Tuned high-dimensional fusion GB - tuned gaze G · 2 · 95% CI | -0.020 | [report_tables.py][d1] | [7.tsv][d73] |
| M L820 · 7 · Tuned high-dimensional fusion GB - tuned gaze G · 2 · Holm p | 0.0055 | [report_tables.py][d1] | [7.tsv][d73] |
| M L821 · 7 · Tuned compact fusion LR - tuned gaze LR · 3 · Mean ΔAUC | -0.002 | [report_tables.py][d1] | [7.tsv][d73] |
| M L821 · 7 · Tuned compact fusion LR - tuned gaze LR · 3 · 95% CI | -0.014 | [report_tables.py][d1] | [7.tsv][d73] |
| M L821 · 7 · Tuned compact fusion LR - tuned gaze LR · 3 · 95% CI | +0.009 | [report_tables.py][d1] | [7.tsv][d73] |
| M L821 · 7 · Tuned compact fusion LR - tuned gaze LR · 3 · Holm p | 1.0000 | [report_tables.py][d1] | [7.tsv][d73] |
| M L822 · 7 · Fixed compact fusion LR - fixed gaze LR · 4 · Mean ΔAUC | -0.001 | [report_tables.py][d1] | [7.tsv][d73] |
| M L822 · 7 · Fixed compact fusion LR - fixed gaze LR · 4 · 95% CI | -0.014 | [report_tables.py][d1] | [7.tsv][d73] |
| M L822 · 7 · Fixed compact fusion LR - fixed gaze LR · 4 · 95% CI | +0.010 | [report_tables.py][d1] | [7.tsv][d73] |
| M L822 · 7 · Fixed compact fusion LR - fixed gaze LR · 4 · Holm p | 1.0000 | [report_tables.py][d1] | [7.tsv][d73] |
| M L823 · 7 · Fixed gaze + difficulty - difficulty · 5 · Mean ΔAUC | +0.039 | [report_tables.py][d1] | [7.tsv][d73] |
| M L823 · 7 · Fixed gaze + difficulty - difficulty · 5 · 95% CI | +0.014 | [report_tables.py][d1] | [7.tsv][d73] |
| M L823 · 7 · Fixed gaze + difficulty - difficulty · 5 · 95% CI | +0.064 | [report_tables.py][d1] | [7.tsv][d73] |
| M L823 · 7 · Fixed gaze + difficulty - difficulty · 5 · Holm p | 0.0089 | [report_tables.py][d1] | [7.tsv][d73] |
| M L824 · 7 · Fixed residual gaze + difficulty - difficulty · 6 · Mean ΔAUC | +0.043 | [report_tables.py][d1] | [7.tsv][d73] |
| M L824 · 7 · Fixed residual gaze + difficulty - difficulty · 6 · 95% CI | +0.017 | [report_tables.py][d1] | [7.tsv][d73] |
| M L824 · 7 · Fixed residual gaze + difficulty - difficulty · 6 · 95% CI | +0.068 | [report_tables.py][d1] | [7.tsv][d73] |
| M L824 · 7 · Fixed residual gaze + difficulty - difficulty · 6 · Holm p | 0.0057 | [report_tables.py][d1] | [7.tsv][d73] |
| M L825 · 7 · Tuned residual gaze + difficulty - difficulty · 7 · Mean ΔAUC | +0.036 | [report_tables.py][d1] | [7.tsv][d73] |
| M L825 · 7 · Tuned residual gaze + difficulty - difficulty · 7 · 95% CI | +0.002 | [report_tables.py][d1] | [7.tsv][d73] |
| M L825 · 7 · Tuned residual gaze + difficulty - difficulty · 7 · 95% CI | +0.070 | [report_tables.py][d1] | [7.tsv][d73] |
| M L825 · 7 · Tuned residual gaze + difficulty - difficulty · 7 · Holm p | 0.1226 | [report_tables.py][d1] | [7.tsv][d73] |
| M L826 · 7 · Residual gaze - chance · 8 · Mean ΔAUC | +0.075 | [report_tables.py][d1] | [7.tsv][d73] |
| M L826 · 7 · Residual gaze - chance · 8 · 95% CI | +0.045 | [report_tables.py][d1] | [7.tsv][d73] |
| M L826 · 7 · Residual gaze - chance · 8 · 95% CI | +0.106 | [report_tables.py][d1] | [7.tsv][d73] |
| M L826 · 7 · Residual gaze - chance · 8 · Holm p | 0.0003 | [report_tables.py][d1] | [7.tsv][d73] |
| M L832 · OneStop full and level-pooled keys | 0.644 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 0.628 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 0.660 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 1.37e-28 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 0.533 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L832 · OneStop full and level-pooled keys | 3.6e-5 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L833 · Short and revised item keys | -0.111 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| M L833 · Short and revised item keys | -0.132 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| M L833 · Short and revised item keys | -0.090 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| M L833 · Short and revised item keys | 6.61e-17 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| M L833 · Short and revised item keys | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| M L834 · Ordinary-reading practice sensitivity | 0.526 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.511 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.542 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.0006 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 360 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.516 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.499 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.533 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L834 · Ordinary-reading practice sensitivity | 0.115 | [onestop_practice.py][d36], [onestop_replay.py][d32], [onestop_item_keys.py][d31] | [practice.json][d37], [practice_reader_auc.json][d38], [item_keys.json][d33] |
| M L835 · Cross-level version overlap | 8,939 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 10,078 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 88.7% | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 0.516 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 0.501 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 0.530 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L835 · Cross-level version overlap | 0.0495 | [check_results.py][d3], [onestop_item_keys.py][d31] | [overlap.json][d75], [item_keys.json][d33], [version_counts.json][d76] |
| M L838 · Ordinary-reading practice sensitivity | 0.004 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L840 · Ordinary-reading practice sensitivity | single | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L842 · Coarse temporal probes | 0.558 | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L842 · Coarse temporal probes | 0.579 | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L842 · Coarse temporal probes | 0.528 | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L842 · Coarse temporal probes | 0.533 | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L844 · Coarse temporal probes | Single | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L846 · Table 8 description | Single | [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [8.tsv][d63], [feature_census.json][d53] |
| M L855 · 8 · ROAMM · 1 · Sequence GRU AUC | .558 | [report_tables.py][d1] | [8.tsv][d63] |
| M L855 · 8 · ROAMM · 1 · Pooled gaze AUC | .579 | [report_tables.py][d1] | [8.tsv][d63] |
| M L856 · 8 · OneStop · 2 · Sequence GRU AUC | .528 | [report_tables.py][d1] | [8.tsv][d63] |
| M L856 · 8 · OneStop · 2 · Pooled gaze AUC | .533 | [report_tables.py][d1] | [8.tsv][d63] |
| M L863 · Workload ladder and arithmetic controls | 1.000 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L863 · Workload ladder and arithmetic controls | 0.52 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L863 · Workload ladder and arithmetic controls | 0.95 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L866 · Workload ladder and arithmetic controls | 0.81 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L866 · Workload ladder and arithmetic controls | 0.95 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L866 · Workload ladder and arithmetic controls | 1.000 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L867 · Workload ladder and arithmetic controls | 1.000 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L868 · Workload ladder and arithmetic controls | second | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L868 · Workload ladder and arithmetic controls | 0.545 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L868 · Workload ladder and arithmetic controls | 0.521 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L868 · Workload ladder and arithmetic controls | 0.613 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L879 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L879 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L880 · Workload ladder and arithmetic controls | 6,282 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L881 · Workload ladder and arithmetic controls | three | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L881 · Workload ladder and arithmetic controls | 0 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L881 · Workload ladder and arithmetic controls | 52 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L881 · Workload ladder and arithmetic controls | 53 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L881 · Workload ladder and arithmetic controls | 104 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L882 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L883 · Workload ladder and arithmetic controls | third | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L883 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L895 · Workload ladder and arithmetic controls | 0.628 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L895 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L895 · Workload ladder and arithmetic controls | 0.640 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L895 · Workload ladder and arithmetic controls | 0.795 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L897 · Workload ladder and arithmetic controls | first | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L897 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L898 · Workload ladder and arithmetic controls | 0.919 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L900 · Workload ladder and arithmetic controls | one | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L904 · Table 9 description | single | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L905 · Table 9 description | 6,282 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L905 · Table 9 description | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L905 · Table 9 description | 2 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L906 · Table 9 description | third | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L914 · 9 · Ratios included; all-channel target · 1 · Tempered | .811 | [report_tables.py][d1] | [9.tsv][d77] |
| M L914 · 9 · Ratios included; all-channel target · 1 · Vanilla | .827 | [report_tables.py][d1] | [9.tsv][d77] |
| M L914 · 9 · Ratios included; all-channel target · 1 · MLP | .946 | [report_tables.py][d1] | [9.tsv][d77] |
| M L914 · 9 · Ratios included; all-channel target · 1 · Arithmetic, across-reader r | 1.000 | [report_tables.py][d1] | [9.tsv][d77] |
| M L915 · 9 · Ratios removed; components retained; same targe · 2 · Tempered | .545 | [report_tables.py][d1] | [9.tsv][d77] |
| M L915 · 9 · Ratios removed; components retained; same targe · 2 · Vanilla | .521 | [report_tables.py][d1] | [9.tsv][d77] |
| M L915 · 9 · Ratios removed; components retained; same targe · 2 · MLP | .613 | [report_tables.py][d1] | [9.tsv][d77] |
| M L915 · 9 · Ratios removed; components retained; same targe · 2 · Arithmetic, across-reader r | 1.000 | [report_tables.py][d1] | [9.tsv][d77] |
| M L915 · 9 · Ratios removed; components retained; same targe · 2 · Fitted linear, per-reader r | .816 | [report_tables.py][d1] | [9.tsv][d77] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Input and target | 0 | [report_tables.py][d1], [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [9.tsv][d77], [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Input and target | 52 | [report_tables.py][d1], [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [9.tsv][d77], [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Input and target | 53 | [report_tables.py][d1], [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [9.tsv][d77], [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Input and target | 104 | [report_tables.py][d1], [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [9.tsv][d77], [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Tempered | .628 | [report_tables.py][d1] | [9.tsv][d77] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · MLP | .795 | [report_tables.py][d1] | [9.tsv][d77] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Arithmetic, across-reader r | .919 | [report_tables.py][d1] | [9.tsv][d77] |
| M L916 · 9 · Input channels 0 – 52; target channels 53 – 104 · 3 · Fitted linear, per-reader r | .640 | [report_tables.py][d1] | [9.tsv][d77] |
| M L922 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L922 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L923 · Matched error selection | 10% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | five | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | 46 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | five | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | 50 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | 10.9% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L923 · Matched error selection | 10% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | -0.256 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | -0.378 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | -0.144 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | 0.197 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | 0.104 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L925 · Matched error selection | 0.293 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L926 · Matched error selection | -0.044 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L926 · Matched error selection | -0.100 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L926 · Matched error selection | 0.011 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L927 · Independent selection intervals | 0.011 | [interval_checks.py][d11] | [independent_intervals.json][d78], [online_burden.json][d29] |
| M L933 · Table 10 description | 10% | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 16 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 0.139 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | -0.051 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | -0.107 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 0.005 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 10,000 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 0 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L937 · Table 10 description | 0.011 | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10], [interval_checks.py][d11] | [online_burden.json][d29], [10.tsv][d30], [reader_sensitivity.json][d47], [chance_tests.json][d58], [independent_intervals.json][d78] |
| M L943 · 10 · column headings · Precision [95% CI] | 95% | [report_tables.py][d1], [audit_r5_online_burden.py][d28] | [10.tsv][d30], [online_burden.json][d29] |
| M L943 · 10 · column headings · Δ vs. material [95% CI] | 95% | [report_tables.py][d1], [audit_r5_online_burden.py][d28] | [10.tsv][d30], [online_burden.json][d29] |
| M L945 · 10 · ROAMM (page) · 1 · material difficulty · Precision [95% CI] | 0.345 | [report_tables.py][d1] | [10.tsv][d30] |
| M L945 · 10 · ROAMM (page) · 1 · material difficulty · Precision [95% CI] | 0.273 | [report_tables.py][d1] | [10.tsv][d30] |
| M L945 · 10 · ROAMM (page) · 1 · material difficulty · Precision [95% CI] | 0.418 | [report_tables.py][d1] | [10.tsv][d30] |
| M L945 · 10 · ROAMM (page) · 1 · material difficulty · Lift vs. base | -0.036 | [report_tables.py][d1] | [10.tsv][d30] |
| M L945 · 10 · ROAMM (page) · 1 · material difficulty · Coverage | 0.089 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Precision [95% CI] | 0.518 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Precision [95% CI] | 0.455 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Precision [95% CI] | 0.586 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Lift vs. base | +0.136 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Coverage | 0.144 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Δ vs. material [95% CI] | +0.173 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Δ vs. material [95% CI] | +0.091 | [report_tables.py][d1] | [10.tsv][d30] |
| M L946 · 10 · continued row · 2 · gaze · Δ vs. material [95% CI] | +0.259 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Precision [95% CI] | 0.505 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Precision [95% CI] | 0.445 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Precision [95% CI] | 0.568 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Lift vs. base | +0.123 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Coverage | 0.137 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Δ vs. material [95% CI] | +0.159 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Δ vs. material [95% CI] | +0.109 | [report_tables.py][d1] | [10.tsv][d30] |
| M L947 · 10 · continued row · 3 · gaze + difficulty · Δ vs. material [95% CI] | +0.214 | [report_tables.py][d1] | [10.tsv][d30] |
| M L949 · 10 · ZuCo (sentence) · 4 · material difficulty · Precision [95% CI] | 0.333 | [report_tables.py][d1] | [10.tsv][d30] |
| M L949 · 10 · ZuCo (sentence) · 4 · material difficulty · Precision [95% CI] | 0.222 | [report_tables.py][d1] | [10.tsv][d30] |
| M L949 · 10 · ZuCo (sentence) · 4 · material difficulty · Precision [95% CI] | 0.445 | [report_tables.py][d1] | [10.tsv][d30] |
| M L949 · 10 · ZuCo (sentence) · 4 · material difficulty · Lift vs. base | +0.197 | [report_tables.py][d1] | [10.tsv][d30] |
| M L949 · 10 · ZuCo (sentence) · 4 · material difficulty · Coverage | 0.244 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Policy | 18 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Precision [95% CI] | 0.078 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Precision [95% CI] | 0.022 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Precision [95% CI] | 0.133 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Lift vs. base | -0.059 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Coverage | 0.054 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Δ vs. material [95% CI] | -0.256 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Δ vs. material [95% CI] | -0.378 | [report_tables.py][d1] | [10.tsv][d30] |
| M L950 · 10 · continued row · 5 · gaze (18 readers) · Δ vs. material [95% CI] | -0.144 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Policy | 16 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Precision [95% CI] | 0.088 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Precision [95% CI] | 0.038 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Precision [95% CI] | 0.150 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Lift vs. base | -0.051 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Coverage | 0.061 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Δ vs. material [95% CI] | -0.225 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Δ vs. material [95% CI] | -0.350 | [report_tables.py][d1] | [10.tsv][d30] |
| M L951 · 10 · continued row · 6 · gaze (16-reader sensitivity) · Δ vs. material [95% CI] | -0.113 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Precision [95% CI] | 0.289 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Precision [95% CI] | 0.178 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Precision [95% CI] | 0.400 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Lift vs. base | +0.152 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Coverage | 0.211 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Δ vs. material [95% CI] | -0.044 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Δ vs. material [95% CI] | -0.100 | [report_tables.py][d1] | [10.tsv][d30] |
| M L952 · 10 · continued row · 7 · gaze + difficulty · Δ vs. material [95% CI] | +0.011 | [report_tables.py][d1] | [10.tsv][d30] |
| M L960 · Matched error selection | 0.136 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.518 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.455 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.586 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.382 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.136 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.173 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.091 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L961 · Matched error selection | 0.259 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L962 · Matched error selection | 10% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L962 · Matched error selection | 95% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L963 · Matched error selection | 0.197 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L963 · Matched error selection | 0.104 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L963 · Matched error selection | 0.293 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L964 · Matched error selection | -0.059 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L964 · Matched error selection | -0.108 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L964 · Matched error selection | -0.007 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L965 · Matched error selection | 0.152 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L965 · Matched error selection | 0.060 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L965 · Matched error selection | 0.247 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L966 · Matched error selection | 0.345 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L966 · Matched error selection | -0.036 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L966 · Matched error selection | -0.095 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L966 · Matched error selection | 0.021 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L967 · Matched error selection | 0.136 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L967 · Matched error selection | 0.075 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L967 · Matched error selection | 0.199 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L968 · Matched error selection | 0.123 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L968 · Matched error selection | 0.073 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L968 · Matched error selection | 0.174 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L969 · Independent selection intervals | 0.011 | [interval_checks.py][d11] | [independent_intervals.json][d78], [online_burden.json][d29] |
| M L970 · Matched error selection | zero | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L970 · Matched error selection | zero | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L971 · Matched error selection | 14.4% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L972 · Matched error selection | 85.6% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L973 · Matched error selection | 0.10 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L973 · Matched error selection | 0.159 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L973 · Matched error selection | 0.109 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L973 · Matched error selection | 0.214 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L974 · Pointwise analysis thresholds | 0.10 | [audit_r4_equivalence.py][d5], [audit_r5_online_burden.py][d28] | [equivalence.json][d6], [online_burden.json][d29], [10.tsv][d30] |
| M L975 · Pointwise analysis thresholds | two | [audit_r4_equivalence.py][d5], [audit_r5_online_burden.py][d28] | [equivalence.json][d6], [online_burden.json][d29], [10.tsv][d30] |
| M L980 · Retrospective matched-count selection | 10% | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L981 · Retrospective matched-count selection | 95% | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L982 · Retrospective matched-count selection | five | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L983 · Retrospective matched-count selection | one | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L984 · Retrospective matched-count selection | 10.9% | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L984 · Retrospective matched-count selection | 10% | [generate_figures.py][d68] | [prompting_values.json][d79] |
| M L985 · Matched error selection | five | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L985 · Matched error selection | 46 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L985 · Matched error selection | five | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L985 · Matched error selection | 50 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1002 · Transfer to held-out readers | 6.6% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 9.9% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 0.319 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 0.095 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 0.330 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 18 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 13 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1002 · Transfer to held-out readers | 17 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 0.415 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 0.520 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 0.482 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 44 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 33 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1003 · Transfer to held-out readers | 40 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1010 · Table 11 description | 10% | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10] | [online_burden.json][d29], [11.tsv][d65], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L1013 · Table 11 description | one | [audit_r5_online_burden.py][d28], [reader_sensitivity.py][d10] | [online_burden.json][d29], [11.tsv][d65], [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L1022 · 11 · ROAMM (page) · 1 · material difficulty · Achieved budget | 0.066 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1022 · 11 · ROAMM (page) · 1 · material difficulty · Precision | 0.415 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1022 · 11 · ROAMM (page) · 1 · material difficulty · Base, same population | 0.382 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1022 · 11 · ROAMM (page) · 1 · material difficulty · Prompted/eligible | 44 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1022 · 11 · ROAMM (page) · 1 · material difficulty · Prompted/eligible | 44 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1023 · 11 · continued row · 2 · gaze · Achieved budget | 0.098 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1023 · 11 · continued row · 2 · gaze · Precision | 0.520 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1023 · 11 · continued row · 2 · gaze · Base, same population | 0.387 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1023 · 11 · continued row · 2 · gaze · Prompted/eligible | 33 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1023 · 11 · continued row · 2 · gaze · Prompted/eligible | 44 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1024 · 11 · continued row · 3 · gaze + difficulty · Achieved budget | 0.099 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1024 · 11 · continued row · 3 · gaze + difficulty · Precision | 0.482 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1024 · 11 · continued row · 3 · gaze + difficulty · Base, same population | 0.392 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1024 · 11 · continued row · 3 · gaze + difficulty · Prompted/eligible | 40 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1024 · 11 · continued row · 3 · gaze + difficulty · Prompted/eligible | 44 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1026 · 11 · ZuCo (sentence) · 4 · material difficulty · Achieved budget | 0.077 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1026 · 11 · ZuCo (sentence) · 4 · material difficulty · Precision | 0.319 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1026 · 11 · ZuCo (sentence) · 4 · material difficulty · Base, same population | 0.136 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1026 · 11 · ZuCo (sentence) · 4 · material difficulty · Prompted/eligible | 18 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1026 · 11 · ZuCo (sentence) · 4 · material difficulty · Prompted/eligible | 18 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1027 · 11 · continued row · 5 · gaze · Achieved budget | 0.069 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1027 · 11 · continued row · 5 · gaze · Precision | 0.095 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1027 · 11 · continued row · 5 · gaze · Base, same population | 0.140 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1027 · 11 · continued row · 5 · gaze · Prompted/eligible | 13 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1027 · 11 · continued row · 5 · gaze · Prompted/eligible | 18 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1028 · 11 · continued row · 6 · gaze + difficulty · Achieved budget | 0.095 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1028 · 11 · continued row · 6 · gaze + difficulty · Precision | 0.330 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1028 · 11 · continued row · 6 · gaze + difficulty · Base, same population | 0.139 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1028 · 11 · continued row · 6 · gaze + difficulty · Prompted/eligible | 17 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1028 · 11 · continued row · 6 · gaze + difficulty · Prompted/eligible | 18 | [report_tables.py][d1] | [11.tsv][d65] |
| M L1042 · ZuCo reader AUCs | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1042 · ZuCo reader AUCs | nine | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1043 · Neural signed-rank family | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L1043 · Neural signed-rank family | two | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L1043 · Neural signed-rank family | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| M L1044 · ZuCo reader AUCs | five | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1045 · Word-level interval replay | 0.628 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L1045 · Word-level interval replay | 0.634 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| M L1053 · ROAMM fixed and tuned controls | 0.570 | [roamm_controls.py][d17], [report_tables.py][d1] | [controls.json][d18], [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47] |
| M L1053 · ROAMM fixed and tuned controls | 0.579 | [roamm_controls.py][d17], [report_tables.py][d1] | [controls.json][d18], [4.tsv][d9], [r2_results.json][d8], [reader_sensitivity.json][d47] |
| M L1054 · Matched error selection | 0.345 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1054 · Matched error selection | 0.415 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1055 · Transfer to held-out readers | 0.033 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1055 · Transfer to held-out readers | 95% | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1055 · Transfer to held-out readers | -0.050 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1055 · Transfer to held-out readers | 0.118 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1056 · Transfer to held-out readers | two | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1058 · Ordinary-reading practice sensitivity | second | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.526 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.511 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.542 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.516 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.499 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.533 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 360 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1058 · Ordinary-reading practice sensitivity | 0.115 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| M L1059 · OneStop full and level-pooled keys | 0.644 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | 0.628 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | 0.660 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | -0.111 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | -0.132 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1059 · OneStop full and level-pooled keys | -0.090 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1062 · ROAMM fixed and tuned controls | zero | [roamm_controls.py][d17] | [controls.json][d18] |
| M L1063 · Theta/alpha floor sensitivity | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L1063 · Theta/alpha floor sensitivity | 0.05 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| M L1070 · Workload ladder and arithmetic controls | 1 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1070 · Workload ladder and arithmetic controls | 2 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1071 · Workload ladder and arithmetic controls | 1.000 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1071 · Workload ladder and arithmetic controls | 0.52 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1071 · Workload ladder and arithmetic controls | 0.95 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1073 · Workload ladder and arithmetic controls | third | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| M L1079 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L1079 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L1081 · Matched error selection | 0.078 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | 0.136 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | -0.059 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | -0.108 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | -0.007 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | two | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | zero | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | 0.088 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | 0.139 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | -0.051 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | -0.107 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1081 · Matched error selection | 0.005 | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [10.tsv][d30] |
| M L1082 · Independent selection intervals | 0.011 | [interval_checks.py][d11] | [independent_intervals.json][d78], [online_burden.json][d29] |
| M L1104 · Transfer to held-out readers | one | [audit_r5_online_burden.py][d28] | [online_burden.json][d29], [11.tsv][d65] |
| M L1126 · Pointwise analysis thresholds | one | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L1141 · Pointwise analysis thresholds | third | [audit_r4_equivalence.py][d5] | [equivalence.json][d6] |
| M L1144 · Latent configuration summaries | 0.01 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| M L1145 · Latent configuration summaries | one | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| M L1164 · ZuCo reader AUCs | 18 | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1164 · ZuCo reader AUCs | nine | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1164 · ZuCo reader AUCs | five | [reader_sensitivity.py][d10], [report_tables.py][d1] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6] |
| M L1165 · ROAMM fixed and tuned controls | 0.039 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L1166 · ROAMM fixed and tuned controls | eight | [roamm_controls.py][d17] | [controls.json][d18] |
| M L1166 · ROAMM fixed and tuned controls | 0.123 | [roamm_controls.py][d17] | [controls.json][d18] |
| M L1167 · OneStop full and level-pooled keys | 0.644 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.628 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.660 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.526 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.511 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.542 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.516 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.499 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.533 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1167 · OneStop full and level-pooled keys | 0.115 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33] |
| M L1168 · Shared-material comparisons | 0.531 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L1168 · Shared-material comparisons | 0.014 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L1168 · Shared-material comparisons | 0.064 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L1168 · Shared-material comparisons | 0.03 | [audit_r2_content_item.py][d7], [report_tables.py][d1], [roamm_controls.py][d17] | [r2_results.json][d8], [4.tsv][d9], [controls.json][d18] |
| M L1171 · Missing pooled gaze | zero | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |
| M L1171 · Missing pooled gaze | two | [reader_sensitivity.py][d10] | [gaze_coverage.json][d57], [sklearn.json][d51] |

### Additional file 1

| Paper location and quantity | As reported | Script | Result |
|---|---:|---|---|
| S L23 · Table S-1 description | fourteen | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L26 · Table S-1 description | 0.60 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | zero | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | two | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | 0.499 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | 0.630 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | 0.628 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L27 · Table S-1 description | 0.634 | [reader_sensitivity.py][d10], [report_tables.py][d1], [interval_checks.py][d11] | [3.tsv][d15], [S-1.tsv][d16], [equivalence.json][d6], [five_seed_summary.json][d12], [interval_replay.json][d13], [gaze_coverage.json][d57], [sklearn.json][d51] |
| S L33 · S-1 · column headings · 95% CI | 95% | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-1.tsv][d16], [3.tsv][d15], [equivalence.json][d6] |
| S L35 · S-1 · Logistic regression (EEG+gaze) · 1 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L35 · S-1 · Logistic regression (EEG+gaze) · 1 · AUC | 0.522 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L35 · S-1 · Logistic regression (EEG+gaze) · 1 · 95% CI | 0.430 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L35 · S-1 · Logistic regression (EEG+gaze) · 1 · 95% CI | 0.616 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L36 · S-1 · Gradient boosting (EEG+gaze) · 2 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L36 · S-1 · Gradient boosting (EEG+gaze) · 2 · AUC | 0.549 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L36 · S-1 · Gradient boosting (EEG+gaze) · 2 · 95% CI | 0.488 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L36 · S-1 · Gradient boosting (EEG+gaze) · 2 · 95% CI | 0.610 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L37 · S-1 · Logistic regression (EEG) · 3 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L37 · S-1 · Logistic regression (EEG) · 3 · AUC | 0.524 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L37 · S-1 · Logistic regression (EEG) · 3 · 95% CI | 0.437 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L37 · S-1 · Logistic regression (EEG) · 3 · 95% CI | 0.623 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L38 · S-1 · Gradient boosting (EEG) · 4 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L38 · S-1 · Gradient boosting (EEG) · 4 · AUC | 0.546 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L38 · S-1 · Gradient boosting (EEG) · 4 · 95% CI | 0.490 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L38 · S-1 · Gradient boosting (EEG) · 4 · 95% CI | 0.601 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L39 · S-1 · Logistic regression (gaze) · 5 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L39 · S-1 · Logistic regression (gaze) · 5 · AUC | 0.522 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L39 · S-1 · Logistic regression (gaze) · 5 · 95% CI | 0.491 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L39 · S-1 · Logistic regression (gaze) · 5 · 95% CI | 0.555 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L40 · S-1 · Gradient boosting (gaze) · 6 · Seeds | 1 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L40 · S-1 · Gradient boosting (gaze) · 6 · AUC | 0.501 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L40 · S-1 · Gradient boosting (gaze) · 6 · 95% CI | 0.447 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L40 · S-1 · Gradient boosting (gaze) · 6 · 95% CI | 0.554 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L41 · S-1 · Masked MLP (multitask) · 7 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L41 · S-1 · Masked MLP (multitask) · 7 · AUC | 0.513 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L41 · S-1 · Masked MLP (multitask) · 7 · 95% CI | 0.461 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L41 · S-1 · Masked MLP (multitask) · 7 · 95% CI | 0.561 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L42 · S-1 · PoE-VAE (vanilla) · 8 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L42 · S-1 · PoE-VAE (vanilla) · 8 · AUC | 0.541 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L42 · S-1 · PoE-VAE (vanilla) · 8 · 95% CI | 0.495 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L42 · S-1 · PoE-VAE (vanilla) · 8 · 95% CI | 0.589 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L43 · S-1 · PoE-VAE (tempered) · 9 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L43 · S-1 · PoE-VAE (tempered) · 9 · AUC | 0.536 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L43 · S-1 · PoE-VAE (tempered) · 9 · 95% CI | 0.484 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L43 · S-1 · PoE-VAE (tempered) · 9 · 95% CI | 0.589 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L44 · S-1 · PoE-VAE (vanilla, no KL) · 10 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L44 · S-1 · PoE-VAE (vanilla, no KL) · 10 · AUC | 0.517 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L44 · S-1 · PoE-VAE (vanilla, no KL) · 10 · 95% CI | 0.469 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L44 · S-1 · PoE-VAE (vanilla, no KL) · 10 · 95% CI | 0.565 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L45 · S-1 · PoE-VAE (tempered, no KL) · 11 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L45 · S-1 · PoE-VAE (tempered, no KL) · 11 · AUC | 0.534 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L45 · S-1 · PoE-VAE (tempered, no KL) · 11 · 95% CI | 0.487 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L45 · S-1 · PoE-VAE (tempered, no KL) · 11 · 95% CI | 0.580 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L46 · S-1 · PoE-VAE (tempered, KL 0.1) · 12 · Model | 0.1 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-1.tsv][d16], [3.tsv][d15], [equivalence.json][d6] |
| S L46 · S-1 · PoE-VAE (tempered, KL 0.1) · 12 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L46 · S-1 · PoE-VAE (tempered, KL 0.1) · 12 · AUC | 0.530 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L46 · S-1 · PoE-VAE (tempered, KL 0.1) · 12 · 95% CI | 0.487 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L46 · S-1 · PoE-VAE (tempered, KL 0.1) · 12 · 95% CI | 0.574 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L47 · S-1 · PoE-VAE (KL-annealed) · 13 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L47 · S-1 · PoE-VAE (KL-annealed) · 13 · AUC | 0.545 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L47 · S-1 · PoE-VAE (KL-annealed) · 13 · 95% CI | 0.503 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L47 · S-1 · PoE-VAE (KL-annealed) · 13 · 95% CI | 0.589 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L48 · S-1 · Word-level gaze GRU · 14 · Seeds | 5 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L48 · S-1 · Word-level gaze GRU · 14 · AUC | 0.563 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L48 · S-1 · Word-level gaze GRU · 14 · 95% CI | 0.499 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L48 · S-1 · Word-level gaze GRU · 14 · 95% CI | 0.630 | [report_tables.py][d1] | [S-1.tsv][d16] |
| S L56 · ROAMM fixed and tuned controls | 44 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L56 · ROAMM fixed and tuned controls | 43 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L57 · ROAMM fixed and tuned controls | five | [roamm_controls.py][d17] | [controls.json][d18] |
| S L62 · ROAMM fixed and tuned controls | 0.001 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L62 · ROAMM fixed and tuned controls | 0.01 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L62 · ROAMM fixed and tuned controls | 0.1 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L62 · ROAMM fixed and tuned controls | 1 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L62 · ROAMM fixed and tuned controls | 10 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L64 · ROAMM fixed and tuned controls | 2 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L64 · ROAMM fixed and tuned controls | 3 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L64 · ROAMM fixed and tuned controls | 100,300 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L64 · ROAMM fixed and tuned controls | 0.05 | [roamm_controls.py][d17] | [controls.json][d18] |
| S L65 · Channel and gaze feature definitions | 128 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| S L65 · Channel and gaze feature definitions | 128 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| S L65 · Channel and gaze feature definitions | 1e-12 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| S L65 · Channel and gaze feature definitions | 129 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| S L65 · Channel and gaze feature definitions | 138 | [audit_roamm_assemble.py][d34], [audit_common.py][d35] | [design.json][d2], [controls.json][d18] |
| S L66 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L66 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L67 · Theta/alpha floor sensitivity | 1,372 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L67 · Theta/alpha floor sensitivity | 2,200 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L67 · Theta/alpha floor sensitivity | 17 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L67 · Theta/alpha floor sensitivity | 44 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L67 · Theta/alpha floor sensitivity | 1e12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L79 · S-2 · column headings · 95% CI | 95% | [report_tables.py][d1], [roamm_controls.py][d17] | [S-2.tsv][d83], [controls.json][d18] |
| S L81 · S-2 · Fixed gaze LR · 1 · Mean reader AUC | 0.5792 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L81 · S-2 · Fixed gaze LR · 1 · 95% CI | 0.5506 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L81 · S-2 · Fixed gaze LR · 1 · 95% CI | 0.6087 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L82 · S-2 · Fixed high-dimensional fusion LR · 2 · Mean reader AUC | 0.5333 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L82 · S-2 · Fixed high-dimensional fusion LR · 2 · 95% CI | 0.5043 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L82 · S-2 · Fixed high-dimensional fusion LR · 2 · 95% CI | 0.5623 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L83 · S-2 · Fixed compact fusion LR · 3 · Mean reader AUC | 0.5781 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L83 · S-2 · Fixed compact fusion LR · 3 · 95% CI | 0.5464 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L83 · S-2 · Fixed compact fusion LR · 3 · 95% CI | 0.6095 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L84 · S-2 · Material difficulty · 4 · Mean reader AUC | 0.5308 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L84 · S-2 · Material difficulty · 4 · 95% CI | 0.5009 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L84 · S-2 · Material difficulty · 4 · 95% CI | 0.5620 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L85 · S-2 · Fixed gaze + difficulty LR · 5 · Mean reader AUC | 0.5698 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L85 · S-2 · Fixed gaze + difficulty LR · 5 · 95% CI | 0.5406 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L85 · S-2 · Fixed gaze + difficulty LR · 5 · 95% CI | 0.6008 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L86 · S-2 · Fixed residual gaze + difficulty LR · 6 · Mean reader AUC | 0.5734 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L86 · S-2 · Fixed residual gaze + difficulty LR · 6 · 95% CI | 0.5446 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L86 · S-2 · Fixed residual gaze + difficulty LR · 6 · 95% CI | 0.6038 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L87 · S-2 · Fixed residual gaze LR · 7 · Mean reader AUC | 0.5749 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L87 · S-2 · Fixed residual gaze LR · 7 · 95% CI | 0.5445 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L87 · S-2 · Fixed residual gaze LR · 7 · 95% CI | 0.6060 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L88 · S-2 · Tuned gaze LR · 8 · Mean reader AUC | 0.5792 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L88 · S-2 · Tuned gaze LR · 8 · 95% CI | 0.5501 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L88 · S-2 · Tuned gaze LR · 8 · 95% CI | 0.6090 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L89 · S-2 · Tuned high-dimensional fusion LR · 9 · Mean reader AUC | 0.5433 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L89 · S-2 · Tuned high-dimensional fusion LR · 9 · 95% CI | 0.5086 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L89 · S-2 · Tuned high-dimensional fusion LR · 9 · 95% CI | 0.5780 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L90 · S-2 · Tuned compact fusion LR · 10 · Mean reader AUC | 0.5771 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L90 · S-2 · Tuned compact fusion LR · 10 · 95% CI | 0.5451 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L90 · S-2 · Tuned compact fusion LR · 10 · 95% CI | 0.6087 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L91 · S-2 · Tuned high-dimensional EEG LR · 11 · Mean reader AUC | 0.4866 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L91 · S-2 · Tuned high-dimensional EEG LR · 11 · 95% CI | 0.4555 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L91 · S-2 · Tuned high-dimensional EEG LR · 11 · 95% CI | 0.5182 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L92 · S-2 · Tuned residual gaze + difficulty LR · 12 · Mean reader AUC | 0.5668 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L92 · S-2 · Tuned residual gaze + difficulty LR · 12 · 95% CI | 0.5388 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L92 · S-2 · Tuned residual gaze + difficulty LR · 12 · 95% CI | 0.5952 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L93 · S-2 · Tuned gaze GB · 13 · Mean reader AUC | 0.5818 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L93 · S-2 · Tuned gaze GB · 13 · 95% CI | 0.5542 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L93 · S-2 · Tuned gaze GB · 13 · 95% CI | 0.6106 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L94 · S-2 · Tuned high-dimensional fusion GB · 14 · Mean reader AUC | 0.5369 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L94 · S-2 · Tuned high-dimensional fusion GB · 14 · 95% CI | 0.5066 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L94 · S-2 · Tuned high-dimensional fusion GB · 14 · 95% CI | 0.5670 | [report_tables.py][d1] | [S-2.tsv][d83] |
| S L110 · Latent configuration summaries | six | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L110 · Latent configuration summaries | 90 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L111 · Latent configuration summaries | 0.79 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L111 · Latent configuration summaries | 0.83 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L111 · Latent configuration summaries | 0.78 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L111 · Latent configuration summaries | 0.84 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L112 · Latent configuration summaries | 1.000 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L113 · Latent configuration summaries | 0.01 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L114 · Latent configuration summaries | 59.1 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L114 · Latent configuration summaries | 62.5 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L114 · Latent configuration summaries | 64 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L114 · Latent configuration summaries | 41 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L114 · Latent configuration summaries | 64 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L117 · Latent configuration summaries | 15 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L117 · Latent configuration summaries | 0.58 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L120 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L120 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L120 · Workload ladder and arithmetic controls | zero | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L121 · Workload ladder and arithmetic controls | first | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L121 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L121 · Workload ladder and arithmetic controls | 1e-10 | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L121 · Workload ladder and arithmetic controls | zero | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L122 · Workload ladder and arithmetic controls | two | [workload_ladder.py][d19], [audit_l5_trivial_baseline.py][d20], [audit_e1_circularity_strong.py][d21], [audit_l3_channel_disjoint.py][d22] | [ladder.json][d23], [tempered.json][d24], [vanilla.json][d25], [masked_mlp.json][d26], [l5_results.json][d27], [design.json][d2] |
| S L132 · Reader eligibility | single | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| S L136 · Latent configuration summaries | 0.01 | [audit_diagnostics_corrected.py][d80], [reader_sensitivity.py][d10] | [diagnostics.json][d81], [paired_tests.json][d82] |
| S L150 · S-3 · ZuCo sensor AUCs, intervals, chance tests and v · 2 · Missing records or qualification | zero | [report_tables.py][d1] | [S-3.tsv][d84] |
| S L152 · S-3 · ROAMM fixed models and sequence probe · 4 · Missing records or qualification | one | [report_tables.py][d1] | [S-3.tsv][d84] |
| S L154 · S-3 · ZuCo workload ladder, learned heads · 6 · Recomputed / retained | single | [report_tables.py][d1] | [S-3.tsv][d84] |
| S L156 · S-3 · Workload arithmetic and fitted linear controls · 8 · Missing records or qualification | third | [report_tables.py][d1] | [S-3.tsv][d84] |
| S L175 · S-4 · ZuCo 16-reader AUC and policy sensitivities · 5 · Result | 16 | [report_tables.py][d1], [audit_r5_online_burden.py][d28] | [S-4.tsv][d85], [online_burden.json][d29], [10.tsv][d30] |
| S L176 · S-4 · ROAMM combined absolute AUC · 6 · Missing records or qualification | 0 | [report_tables.py][d1] | [S-4.tsv][d85] |
| S L177 · S-4 · One-class counts and paired sets · 7 · Result | One | [report_tables.py][d1], [audit_r5_online_burden.py][d28] | [S-4.tsv][d85], [online_burden.json][d29], [10.tsv][d30] |
| S L186 · Table S-5 description | zero | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L186 · Table S-5 description | 16 | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L186 · Table S-5 description | two | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L187 · Table S-5 description | five | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L187 · Table S-5 description | one | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L187 · Table S-5 description | 49 | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L187 · Table S-5 description | 44 | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L193 · S-5 · column headings · One class | One | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| S L193 · S-5 · column headings · n<3 | 3 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| S L193 · S-5 · column headings · n<4 | 4 | [report_tables.py][d1], [check_results.py][d3] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53] |
| S L195 · S-5 · ZuCo · 1 · Comparison columns (each) | Six | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L195 · S-5 · ZuCo · 1 · Readers | 18 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L195 · S-5 · ZuCo · 1 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L195 · S-5 · ZuCo · 1 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L195 · S-5 · ZuCo · 1 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · Comparison columns (each) | Seven | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · Comparison columns (each) | 0.1 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · Readers | 18 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L196 · S-5 · ZuCo · 2 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L197 · S-5 · ZuCo · 3 · Readers | 18 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L197 · S-5 · ZuCo · 3 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L197 · S-5 · ZuCo · 3 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L197 · S-5 · ZuCo · 3 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L198 · S-5 · ZuCo · 4 · Readers | 18 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L198 · S-5 · ZuCo · 4 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L198 · S-5 · ZuCo · 4 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L198 · S-5 · ZuCo · 4 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L199 · S-5 · ZuCo · 5 · Comparison columns (each) | Fourteen | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L199 · S-5 · ZuCo · 5 · Readers | 16 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L199 · S-5 · ZuCo · 5 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L199 · S-5 · ZuCo · 5 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L199 · S-5 · ZuCo · 5 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L200 · S-5 · ROAMM · 6 · Comparison columns (each) | Six | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L200 · S-5 · ROAMM · 6 · Readers | 44 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L200 · S-5 · ROAMM · 6 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L200 · S-5 · ROAMM · 6 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L200 · S-5 · ROAMM · 6 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L201 · S-5 · ROAMM · 7 · Readers | 44 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L201 · S-5 · ROAMM · 7 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L201 · S-5 · ROAMM · 7 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L201 · S-5 · ROAMM · 7 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L202 · S-5 · ROAMM · 8 · Readers | 44 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L202 · S-5 · ROAMM · 8 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L202 · S-5 · ROAMM · 8 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L202 · S-5 · ROAMM · 8 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L203 · S-5 · ROAMM · 9 · Readers | 44 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L203 · S-5 · ROAMM · 9 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L203 · S-5 · ROAMM · 9 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L203 · S-5 · ROAMM · 9 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L204 · S-5 · OneStop · 10 · Readers | 180 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L204 · S-5 · OneStop · 10 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L204 · S-5 · OneStop · 10 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L204 · S-5 · OneStop · 10 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L205 · S-5 · ZuCo / ROAMM · 11 · Readers | 18 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L205 · S-5 · ZuCo / ROAMM · 11 · Readers | 44 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L205 · S-5 · ZuCo / ROAMM · 11 · One class | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L205 · S-5 · ZuCo / ROAMM · 11 · n<3 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L205 · S-5 · ZuCo / ROAMM · 11 · n<4 | 0 | [report_tables.py][d1] | [S-5.tsv][d52] |
| S L210 · Reader eligibility | zero | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L210 · Reader eligibility | one | [report_tables.py][d1], [check_results.py][d3], [audit_roamm_temporal.py][d61], [audit_onestop.py][d62] | [S-5.tsv][d52], [practice.json][d37], [feature_census.json][d53], [8.tsv][d63] |
| S L218 · Theta/alpha floor sensitivity | 1e-12 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L219 · Theta/alpha floor sensitivity | six | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L219 · Theta/alpha floor sensitivity | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L219 · Theta/alpha floor sensitivity | 143 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L222 · Theta/alpha floor sensitivity | 10,000 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L222 · Theta/alpha floor sensitivity | 42 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L222 · Theta/alpha floor sensitivity | two | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L222 · Theta/alpha floor sensitivity | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L223 · Theta/alpha floor sensitivity | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L223 · Theta/alpha floor sensitivity | 0.05 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L227 · Table S-6 description | 95% | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L227 · Table S-6 description | 129 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L233 · S-6 · column headings · Frozen AUC [95% CI] | 95% | [report_tables.py][d1], [roamm_ratio_sensitivity.py][d59] | [S-6.tsv][d86], [ratio_floor.json][d60], [feature_census.json][d53] |
| S L233 · S-6 · column headings · Unfloored AUC [95% CI] | 95% | [report_tables.py][d1], [roamm_ratio_sensitivity.py][d59] | [S-6.tsv][d86], [ratio_floor.json][d60], [feature_census.json][d53] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Frozen AUC [95% CI] | 0.578140 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Frozen AUC [95% CI] | 0.546376 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Frozen AUC [95% CI] | 0.609495 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Unfloored AUC [95% CI] | 0.580318 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Unfloored AUC [95% CI] | 0.548575 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Unfloored AUC [95% CI] | 0.612128 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Reader Δ: min / median / max | -0.115809 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Reader Δ: min / median / max | 0.007858 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L235 · S-6 · eeg3gaze9_lr · 1 · Reader Δ: min / median / max | 0.100233 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Frozen AUC [95% CI] | 0.577101 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Frozen AUC [95% CI] | 0.545148 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Frozen AUC [95% CI] | 0.608716 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Unfloored AUC [95% CI] | 0.578847 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Unfloored AUC [95% CI] | 0.546938 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Unfloored AUC [95% CI] | 0.610896 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Reader Δ: min / median / max | -0.115809 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Reader Δ: min / median / max | 0.007858 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L236 · S-6 · tuned_eeg3gaze9_lr · 2 · Reader Δ: min / median / max | 0.097902 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Frozen AUC [95% CI] | 0.533301 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Frozen AUC [95% CI] | 0.504345 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Frozen AUC [95% CI] | 0.562272 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Unfloored AUC [95% CI] | 0.531133 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Unfloored AUC [95% CI] | 0.502748 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Unfloored AUC [95% CI] | 0.559221 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Reader Δ: min / median / max | -0.043659 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Reader Δ: min / median / max | -0.002763 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L237 · S-6 · both_lr · 3 · Reader Δ: min / median / max | 0.036458 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Frozen AUC [95% CI] | 0.543279 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Frozen AUC [95% CI] | 0.508582 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Frozen AUC [95% CI] | 0.577994 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Unfloored AUC [95% CI] | 0.546247 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Unfloored AUC [95% CI] | 0.511673 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Unfloored AUC [95% CI] | 0.581748 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Reader Δ: min / median / max | -0.014553 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Reader Δ: min / median / max | 0.000800 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L238 · S-6 · tuned_both_lr · 4 · Reader Δ: min / median / max | 0.085386 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Frozen AUC [95% CI] | 0.486597 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Frozen AUC [95% CI] | 0.455513 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Frozen AUC [95% CI] | 0.518198 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Unfloored AUC [95% CI] | 0.498236 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Unfloored AUC [95% CI] | 0.466521 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Unfloored AUC [95% CI] | 0.531488 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Reader Δ: min / median / max | -0.032381 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Reader Δ: min / median / max | 0.001673 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L239 · S-6 · tuned_eeg128_lr · 5 · Reader Δ: min / median / max | 0.338259 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Frozen AUC [95% CI] | 0.536904 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Frozen AUC [95% CI] | 0.506591 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Frozen AUC [95% CI] | 0.566952 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Unfloored AUC [95% CI] | 0.540225 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Unfloored AUC [95% CI] | 0.508177 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Unfloored AUC [95% CI] | 0.571867 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Reader Δ: min / median / max | -0.070772 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Reader Δ: min / median / max | 0.003917 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L240 · S-6 · tuned_both_gb · 6 · Reader Δ: min / median / max | 0.112800 | [report_tables.py][d1] | [S-6.tsv][d86] |
| S L248 · Table S-7 description | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L248 · Table S-7 description | 44 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L248 · Table S-7 description | eight | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L248 · Table S-7 description | 0.05 | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L248 · Table S-7 description | zero | [roamm_ratio_sensitivity.py][d59] | [ratio_floor.json][d60], [feature_census.json][d53] |
| S L254 · S-7 · column headings · 95% CI | 95% | [report_tables.py][d1], [roamm_ratio_sensitivity.py][d59] | [S-7.tsv][d87], [ratio_floor.json][d60], [feature_census.json][d53] |
| S L254 · S-7 · column headings · Holm p (8) | 8 | [report_tables.py][d1], [roamm_ratio_sensitivity.py][d59] | [S-7.tsv][d87], [ratio_floor.json][d60], [feature_census.json][d53] |
| S L256 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · Δ AUC | -0.035880 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L256 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · 95% CI | -0.062665 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L256 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · 95% CI | -0.010107 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L256 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · Raw p | 0.0026080977 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L256 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 1 · Holm p (8) | 0.010432391 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L257 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 2 · Δ AUC | -0.032912 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L257 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 2 · 95% CI | -0.058942 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L257 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 2 · 95% CI | -0.007745 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L257 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 2 · Raw p | 0.0068347717 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L257 · S-7 · Tuned high-dimensional fusion LR - tuned gaze L · 2 · Holm p (8) | 0.027339087 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L258 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 3 · Δ AUC | -0.044927 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L258 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 3 · 95% CI | -0.069100 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L258 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 3 · 95% CI | -0.019840 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L258 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 3 · Raw p | 0.00078839641 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L258 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 3 · Holm p (8) | 0.0055187748 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L259 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 4 · Δ AUC | -0.041606 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L259 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 4 · 95% CI | -0.067509 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L259 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 4 · 95% CI | -0.014708 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L259 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 4 · Raw p | 0.0016967596 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L259 · S-7 · Tuned high-dimensional fusion GB - tuned gaze G · 4 · Holm p (8) | 0.010180558 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L260 · S-7 · Tuned compact fusion LR - tuned gaze LR · 5 · Δ AUC | -0.002058 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L260 · S-7 · Tuned compact fusion LR - tuned gaze LR · 5 · 95% CI | -0.014457 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L260 · S-7 · Tuned compact fusion LR - tuned gaze LR · 5 · 95% CI | 0.009153 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L260 · S-7 · Tuned compact fusion LR - tuned gaze LR · 5 · Raw p | 0.80706397 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L260 · S-7 · Tuned compact fusion LR - tuned gaze LR · 5 · Holm p (8) | 1 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L261 · S-7 · Tuned compact fusion LR - tuned gaze LR · 6 · Δ AUC | -0.000312 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L261 · S-7 · Tuned compact fusion LR - tuned gaze LR · 6 · 95% CI | -0.010713 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L261 · S-7 · Tuned compact fusion LR - tuned gaze LR · 6 · 95% CI | 0.009823 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L261 · S-7 · Tuned compact fusion LR - tuned gaze LR · 6 · Raw p | 0.82906539 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L261 · S-7 · Tuned compact fusion LR - tuned gaze LR · 6 · Holm p (8) | 1 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L262 · S-7 · Fixed compact fusion LR - fixed gaze LR · 7 · Δ AUC | -0.001109 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L262 · S-7 · Fixed compact fusion LR - fixed gaze LR · 7 · 95% CI | -0.013640 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L262 · S-7 · Fixed compact fusion LR - fixed gaze LR · 7 · 95% CI | 0.010176 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L262 · S-7 · Fixed compact fusion LR - fixed gaze LR · 7 · Raw p | 0.91535847 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L262 · S-7 · Fixed compact fusion LR - fixed gaze LR · 7 · Holm p (8) | 1 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L263 · S-7 · Fixed compact fusion LR - fixed gaze LR · 8 · Δ AUC | 0.001070 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L263 · S-7 · Fixed compact fusion LR - fixed gaze LR · 8 · 95% CI | -0.009704 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L263 · S-7 · Fixed compact fusion LR - fixed gaze LR · 8 · 95% CI | 0.011339 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L263 · S-7 · Fixed compact fusion LR - fixed gaze LR · 8 · Raw p | 0.61629013 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L263 · S-7 · Fixed compact fusion LR - fixed gaze LR · 8 · Holm p (8) | 1 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L264 · S-7 · Fixed gaze + difficulty - difficulty · 9 · Δ AUC | 0.038943 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L264 · S-7 · Fixed gaze + difficulty - difficulty · 9 · 95% CI | 0.014276 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L264 · S-7 · Fixed gaze + difficulty - difficulty · 9 · 95% CI | 0.063555 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L264 · S-7 · Fixed gaze + difficulty - difficulty · 9 · Raw p | 0.0017728529 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L264 · S-7 · Fixed gaze + difficulty - difficulty · 9 · Holm p (8) | 0.0088642646 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L265 · S-7 · Fixed gaze + difficulty - difficulty · 10 · Δ AUC | 0.038943 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L265 · S-7 · Fixed gaze + difficulty - difficulty · 10 · 95% CI | 0.014276 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L265 · S-7 · Fixed gaze + difficulty - difficulty · 10 · 95% CI | 0.063555 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L265 · S-7 · Fixed gaze + difficulty - difficulty · 10 · Raw p | 0.0017728529 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L265 · S-7 · Fixed gaze + difficulty - difficulty · 10 · Holm p (8) | 0.010180558 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L266 · S-7 · Fixed residual gaze + difficulty - difficulty · 11 · Δ AUC | 0.042565 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L266 · S-7 · Fixed residual gaze + difficulty - difficulty · 11 · 95% CI | 0.017159 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L266 · S-7 · Fixed residual gaze + difficulty - difficulty · 11 · 95% CI | 0.067887 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L266 · S-7 · Fixed residual gaze + difficulty - difficulty · 11 · Raw p | 0.00094178105 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L266 · S-7 · Fixed residual gaze + difficulty - difficulty · 11 · Holm p (8) | 0.0056506863 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L267 · S-7 · Fixed residual gaze + difficulty - difficulty · 12 · Δ AUC | 0.042565 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L267 · S-7 · Fixed residual gaze + difficulty - difficulty · 12 · 95% CI | 0.017159 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L267 · S-7 · Fixed residual gaze + difficulty - difficulty · 12 · 95% CI | 0.067887 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L267 · S-7 · Fixed residual gaze + difficulty - difficulty · 12 · Raw p | 0.00094178105 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L267 · S-7 · Fixed residual gaze + difficulty - difficulty · 12 · Holm p (8) | 0.0065924674 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L268 · S-7 · Tuned residual gaze + difficulty - difficulty · 13 · Δ AUC | 0.035957 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L268 · S-7 · Tuned residual gaze + difficulty - difficulty · 13 · 95% CI | 0.001951 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L268 · S-7 · Tuned residual gaze + difficulty - difficulty · 13 · 95% CI | 0.070168 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L268 · S-7 · Tuned residual gaze + difficulty - difficulty · 13 · Raw p | 0.040878038 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L268 · S-7 · Tuned residual gaze + difficulty - difficulty · 13 · Holm p (8) | 0.12263411 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L269 · S-7 · Tuned residual gaze + difficulty - difficulty · 14 · Δ AUC | 0.035957 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L269 · S-7 · Tuned residual gaze + difficulty - difficulty · 14 · 95% CI | 0.001951 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L269 · S-7 · Tuned residual gaze + difficulty - difficulty · 14 · 95% CI | 0.070168 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L269 · S-7 · Tuned residual gaze + difficulty - difficulty · 14 · Raw p | 0.040878038 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L269 · S-7 · Tuned residual gaze + difficulty - difficulty · 14 · Holm p (8) | 0.12263411 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L270 · S-7 · Residual gaze - chance · 15 · Δ AUC | 0.074919 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L270 · S-7 · Residual gaze - chance · 15 · 95% CI | 0.044530 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L270 · S-7 · Residual gaze - chance · 15 · 95% CI | 0.105952 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L270 · S-7 · Residual gaze - chance · 15 · Raw p | 3.4286129e-05 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L270 · S-7 · Residual gaze - chance · 15 · Holm p (8) | 0.00027428903 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L271 · S-7 · Residual gaze - chance · 16 · Δ AUC | 0.074919 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L271 · S-7 · Residual gaze - chance · 16 · 95% CI | 0.044530 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L271 · S-7 · Residual gaze - chance · 16 · 95% CI | 0.105952 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L271 · S-7 · Residual gaze - chance · 16 · Raw p | 3.4286129e-05 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L271 · S-7 · Residual gaze - chance · 16 · Holm p (8) | 0.00027428903 | [report_tables.py][d1] | [S-7.tsv][d87] |
| S L278 · section heading | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L279 · Neural signed-rank family | five | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | two | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | 0.5 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | zero | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L280 · Neural signed-rank family | 18 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 18 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | seven | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 18 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 18 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L284 · Table S-8 description | 16 | [reader_sensitivity.py][d10] | [chance_tests.json][d58] |
| S L290 · S-8 · column headings · Raw p (18) | 18 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-8.tsv][d88], [chance_tests.json][d58] |
| S L290 · S-8 · column headings · Raw p (16) | 16 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-8.tsv][d88], [chance_tests.json][d58] |
| S L290 · S-8 · column headings · Holm p (16; 7) | 16 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-8.tsv][d88], [chance_tests.json][d58] |
| S L290 · S-8 · column headings · Holm p (16; 7) | 7 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-8.tsv][d88], [chance_tests.json][d58] |
| S L292 · S-8 · Masked multitask MLP · 1 · Raw p (18) | 0.52261353 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L292 · S-8 · Masked multitask MLP · 1 · Raw p (16) | 0.43319702 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L292 · S-8 · Masked multitask MLP · 1 · Holm p (16; 7) | 0.59570312 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L293 · S-8 · PoE-VAE (vanilla) · 2 · Raw p (18) | 0.059936523 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L293 · S-8 · PoE-VAE (vanilla) · 2 · Raw p (16) | 0.028991699 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L293 · S-8 · PoE-VAE (vanilla) · 2 · Holm p (16; 7) | 0.20294189 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L294 · S-8 · PoE-VAE (tempered) · 3 · Raw p (18) | 0.10838318 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L294 · S-8 · PoE-VAE (tempered) · 3 · Raw p (16) | 0.093444824 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L294 · S-8 · PoE-VAE (tempered) · 3 · Holm p (16; 7) | 0.3737793 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L295 · S-8 · Vanilla without KL · 4 · Raw p (18) | 0.39273834 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L295 · S-8 · Vanilla without KL · 4 · Raw p (16) | 0.29785156 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L295 · S-8 · Vanilla without KL · 4 · Holm p (16; 7) | 0.59570312 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L296 · S-8 · Tempered without KL · 5 · Raw p (18) | 0.059936523 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L296 · S-8 · Tempered without KL · 5 · Raw p (16) | 0.033538818 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L296 · S-8 · Tempered without KL · 5 · Holm p (16; 7) | 0.20294189 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L297 · S-8 · Tempered, KL weight 0.1 · 6 · Model | 0.1 | [report_tables.py][d1], [reader_sensitivity.py][d10] | [S-8.tsv][d88], [chance_tests.json][d58] |
| S L297 · S-8 · Tempered, KL weight 0.1 · 6 · Raw p (18) | 0.11870575 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L297 · S-8 · Tempered, KL weight 0.1 · 6 · Raw p (16) | 0.14385986 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L297 · S-8 · Tempered, KL weight 0.1 · 6 · Holm p (16; 7) | 0.43157959 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L298 · S-8 · Tempered, KL annealing · 7 · Raw p (18) | 0.059936523 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L298 · S-8 · Tempered, KL annealing · 7 · Raw p (16) | 0.05065918 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L298 · S-8 · Tempered, KL annealing · 7 · Holm p (16; 7) | 0.2532959 | [report_tables.py][d1] | [S-8.tsv][d88] |
| S L311 · Short and revised item keys | three | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 65 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | six | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 330 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 10,078 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 180 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 324 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | six | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 0.588 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | 0.523 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L311 · Short and revised item keys | -0.054 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | 168 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | second | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | four | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | first | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | ten | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | 1,000 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | two | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | 10,000 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L313 · Short and revised item keys | 42 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L315 · Short and revised item keys | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L315 · Short and revised item keys | 0.05 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L320 · Table S-9 description | 95% | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L326 · S-9 · column headings · Superseded [95% CI] | 95% | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-9.tsv][d89], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L326 · S-9 · column headings · Unique [95% CI] | 95% | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-9.tsv][d89], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L326 · S-9 · column headings · Shift [95% CI] | 95% | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-9.tsv][d89], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Superseded [95% CI] | 0.588 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Superseded [95% CI] | 0.573 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Superseded [95% CI] | 0.603 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Unique [95% CI] | 0.644 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Unique [95% CI] | 0.628 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Unique [95% CI] | 0.660 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Shift [95% CI] | +0.056 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Shift [95% CI] | 0.042 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L328 · S-9 · Full key · 1 · Difficulty, reader grouped · Shift [95% CI] | 0.071 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Superseded [95% CI] | 0.533 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Superseded [95% CI] | 0.518 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Superseded [95% CI] | 0.549 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Unique [95% CI] | 0.533 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Unique [95% CI] | 0.518 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Unique [95% CI] | 0.549 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Shift [95% CI] | +0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Shift [95% CI] | 0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L329 · S-9 · Full key · 2 · Gaze LR, reader grouped · Shift [95% CI] | 0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Superseded [95% CI] | -0.054 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Superseded [95% CI] | -0.077 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Superseded [95% CI] | -0.032 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Unique [95% CI] | -0.111 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Unique [95% CI] | -0.132 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Unique [95% CI] | -0.090 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Shift [95% CI] | -0.056 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Shift [95% CI] | -0.071 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L330 · S-9 · Full key · 3 · Paired gaze minus difficulty · Shift [95% CI] | -0.042 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Superseded [95% CI] | 0.523 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Superseded [95% CI] | 0.506 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Superseded [95% CI] | 0.539 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Unique [95% CI] | 0.526 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Unique [95% CI] | 0.511 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Unique [95% CI] | 0.542 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Shift [95% CI] | +0.004 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Shift [95% CI] | -0.002 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L331 · S-9 · Full key · 4 · Gaze LR, item grouped · Shift [95% CI] | 0.010 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Superseded [95% CI] | 0.588 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Superseded [95% CI] | 0.573 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Superseded [95% CI] | 0.603 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Unique [95% CI] | 0.667 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Unique [95% CI] | 0.653 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Unique [95% CI] | 0.682 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Shift [95% CI] | +0.079 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Shift [95% CI] | 0.066 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L332 · S-9 · Level pooled · 5 · Difficulty, reader grouped · Shift [95% CI] | 0.093 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Superseded [95% CI] | 0.533 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Superseded [95% CI] | 0.518 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Superseded [95% CI] | 0.549 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Unique [95% CI] | 0.533 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Unique [95% CI] | 0.518 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Unique [95% CI] | 0.549 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Shift [95% CI] | +0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Shift [95% CI] | 0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L333 · S-9 · Level pooled · 6 · Gaze LR, reader grouped · Shift [95% CI] | 0.000 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Superseded [95% CI] | -0.054 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Superseded [95% CI] | -0.077 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Superseded [95% CI] | -0.032 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Unique [95% CI] | -0.134 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Unique [95% CI] | -0.154 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Unique [95% CI] | -0.114 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Shift [95% CI] | -0.079 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Shift [95% CI] | -0.093 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L334 · S-9 · Level pooled · 7 · Paired gaze minus difficulty · Shift [95% CI] | -0.066 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Superseded [95% CI] | 0.523 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Superseded [95% CI] | 0.506 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Superseded [95% CI] | 0.539 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Unique [95% CI] | 0.516 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Unique [95% CI] | 0.501 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Unique [95% CI] | 0.530 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Shift [95% CI] | -0.007 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Shift [95% CI] | -0.013 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L335 · S-9 · Level pooled · 8 · Gaze LR, item grouped · Shift [95% CI] | -0.001 | [report_tables.py][d1] | [S-9.tsv][d89] |
| S L345 · Table S-10 description | 0.50 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L345 · Table S-10 description | zero | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L345 · Table S-10 description | 0.60 | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L351 · S-10 · column headings · 0.60 class | 0.60 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-10.tsv][d90], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L353 · S-10 · Full key · 1 · Difficulty, reader grouped · Raw p: old  →  unique | 4.57e-21 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L353 · S-10 · Full key · 1 · Difficulty, reader grouped · Raw p: old  →  unique | 1.37e-28 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L353 · S-10 · Full key · 1 · Difficulty, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L353 · S-10 · Full key · 1 · Difficulty, reader grouped · 0.60 class | ≥0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L354 · S-10 · Full key · 2 · Gaze LR, reader grouped · Raw p: old  →  unique | 3.63e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L354 · S-10 · Full key · 2 · Gaze LR, reader grouped · Raw p: old  →  unique | 3.63e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L354 · S-10 · Full key · 2 · Gaze LR, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L354 · S-10 · Full key · 2 · Gaze LR, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L355 · S-10 · Full key · 3 · Paired gaze minus difficulty · Raw p: old  →  unique | 1.28e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L355 · S-10 · Full key · 3 · Paired gaze minus difficulty · Raw p: old  →  unique | 6.61e-17 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L356 · S-10 · Full key · 4 · Gaze LR, item grouped · Raw p: old  →  unique | 0.008 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L356 · S-10 · Full key · 4 · Gaze LR, item grouped · Raw p: old  →  unique | 0.0006 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L356 · S-10 · Full key · 4 · Gaze LR, item grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L356 · S-10 · Full key · 4 · Gaze LR, item grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L357 · S-10 · Level pooled · 5 · Difficulty, reader grouped · Raw p: old  →  unique | 4.57e-21 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L357 · S-10 · Level pooled · 5 · Difficulty, reader grouped · Raw p: old  →  unique | 7.23e-30 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L357 · S-10 · Level pooled · 5 · Difficulty, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L357 · S-10 · Level pooled · 5 · Difficulty, reader grouped · 0.60 class | ≥0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L358 · S-10 · Level pooled · 6 · Gaze LR, reader grouped · Raw p: old  →  unique | 3.63e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L358 · S-10 · Level pooled · 6 · Gaze LR, reader grouped · Raw p: old  →  unique | 3.63e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L358 · S-10 · Level pooled · 6 · Gaze LR, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L358 · S-10 · Level pooled · 6 · Gaze LR, reader grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L359 · S-10 · Level pooled · 7 · Paired gaze minus difficulty · Raw p: old  →  unique | 1.28e-5 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L359 · S-10 · Level pooled · 7 · Paired gaze minus difficulty · Raw p: old  →  unique | 7.00e-22 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L360 · S-10 · Level pooled · 8 · Gaze LR, item grouped · Raw p: old  →  unique | 0.008 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L360 · S-10 · Level pooled · 8 · Gaze LR, item grouped · Raw p: old  →  unique | 0.0495 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L360 · S-10 · Level pooled · 8 · Gaze LR, item grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L360 · S-10 · Level pooled · 8 · Gaze LR, item grouped · 0.60 class | 0.60 | [report_tables.py][d1] | [S-10.tsv][d90] |
| S L378 · S-11 · With level · 1 · Identities per label | 2 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L378 · S-11 · With level · 1 · Number of labels | 8 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L379 · S-11 · With level · 2 · Identities per label | 3 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L379 · S-11 · With level · 2 · Number of labels | 2 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L380 · S-11 · With level · 3 · Identities per label | 4 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L380 · S-11 · With level · 3 · Number of labels | 11 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L381 · S-11 · With level · 4 · Identities per label | 6 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L381 · S-11 · With level · 4 · Number of labels | 44 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L382 · S-11 · Without level · 5 · Identities per label | 1 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L382 · S-11 · Without level · 5 · Number of labels | 8 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L383 · S-11 · Without level · 6 · Identities per label | 2 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L383 · S-11 · Without level · 6 · Number of labels | 11 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L384 · S-11 · Without level · 7 · Identities per label | 3 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L384 · S-11 · Without level · 7 · Number of labels | 46 | [report_tables.py][d1] | [S-11.tsv][d91] |
| S L394 · Table S-12 description | one | [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L402 · S-12 · 1 · 1 · Fold | 1 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L402 · S-12 · 1 · 1 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L402 · S-12 · 1 · 1 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L402 · S-12 · 1 · 1 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L402 · S-12 · 1 · 1 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L403 · S-12 · 2 · 2 · Fold | 2 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L403 · S-12 · 2 · 2 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L403 · S-12 · 2 · 2 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L403 · S-12 · 2 · 2 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L403 · S-12 · 2 · 2 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L404 · S-12 · 3 · 3 · Fold | 3 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L404 · S-12 · 3 · 3 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L404 · S-12 · 3 · 3 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L404 · S-12 · 3 · 3 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L404 · S-12 · 3 · 3 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L405 · S-12 · 4 · 4 · Fold | 4 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L405 · S-12 · 4 · 4 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L405 · S-12 · 4 · 4 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L405 · S-12 · 4 · 4 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L405 · S-12 · 4 · 4 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L406 · S-12 · 5 · 5 · Fold | 5 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L406 · S-12 · 5 · 5 · Training trials | 9059 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L406 · S-12 · 5 · 5 · Held-out trials | 1019 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L406 · S-12 · 5 · 5 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L406 · S-12 · 5 · 5 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L407 · S-12 · 6 · 6 · Fold | 6 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L407 · S-12 · 6 · 6 · Training trials | 9059 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L407 · S-12 · 6 · 6 · Held-out trials | 1019 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L407 · S-12 · 6 · 6 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L407 · S-12 · 6 · 6 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L408 · S-12 · 7 · 7 · Fold | 7 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L408 · S-12 · 7 · 7 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L408 · S-12 · 7 · 7 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L408 · S-12 · 7 · 7 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L408 · S-12 · 7 · 7 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L409 · S-12 · 8 · 8 · Fold | 8 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L409 · S-12 · 8 · 8 · Training trials | 9058 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L409 · S-12 · 8 · 8 · Held-out trials | 1020 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L409 · S-12 · 8 · 8 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L409 · S-12 · 8 · 8 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L410 · S-12 · 9 · 9 · Fold | 9 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L410 · S-12 · 9 · 9 · Training trials | 9118 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L410 · S-12 · 9 · 9 · Held-out trials | 960 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L410 · S-12 · 9 · 9 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L410 · S-12 · 9 · 9 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L411 · S-12 · 10 · 10 · Fold | 10 | [report_tables.py][d1], [onestop_item_keys.py][d31], [onestop_replay.py][d32] | [S-12.tsv][d92], [item_keys.json][d33], [onestop_short_key.json][d74] |
| S L411 · S-12 · 10 · 10 · Training trials | 9118 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L411 · S-12 · 10 · 10 · Held-out trials | 960 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L411 · S-12 · 10 · 10 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L411 · S-12 · 10 · 10 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L412 · S-12 · Total · 11 · Held-out trials | 10078 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L412 · S-12 · Total · 11 · Same full key | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L412 · S-12 · Total · 11 · Same key without level | 0 | [report_tables.py][d1] | [S-12.tsv][d92] |
| S L419 · Short and revised item keys | zero | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | 10,078 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | 8,939 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | 10,078 | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | 88.7% | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | one | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L419 · Short and revised item keys | one | [onestop_item_keys.py][d31], [onestop_replay.py][d32], [check_results.py][d3] | [item_keys.json][d33], [onestop_short_key.json][d74], [overlap.json][d75], [version_counts.json][d76] |
| S L425 · Ordinary-reading practice sensitivity | 360 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L425 · Ordinary-reading practice sensitivity | 0 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L425 · Ordinary-reading practice sensitivity | two | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L425 · Ordinary-reading practice sensitivity | 180 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L425 · Ordinary-reading practice sensitivity | 9,718 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L425 · Ordinary-reading practice sensitivity | 324 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | first | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | ten | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | four | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | 100 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | 3 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L427 · Ordinary-reading practice sensitivity | 42 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.526 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.511 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.542 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.0006 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.516 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.499 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.533 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.115 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L429 · Ordinary-reading practice sensitivity | 0.004 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L434 · Table S-13 description | 360 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L434 · Table S-13 description | 95% | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L434 · Table S-13 description | two | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L434 · Table S-13 description | 0.50 | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L434 · Table S-13 description | zero | [onestop_practice.py][d36], [onestop_replay.py][d32] | [practice.json][d37], [practice_reader_auc.json][d38] |
| S L440 · S-13 · column headings · Estimate [95% CI] | 95% | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-13.tsv][d93], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L440 · S-13 · column headings · 0.60 class | 0.60 | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-13.tsv][d93], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L442 · S-13 · Pooled LR, reader grouped · 1 · Practice retained · Estimate [95% CI] | 0.533 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L442 · S-13 · Pooled LR, reader grouped · 1 · Practice retained · Estimate [95% CI] | 0.518 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L442 · S-13 · Pooled LR, reader grouped · 1 · Practice retained · Estimate [95% CI] | 0.549 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L442 · S-13 · Pooled LR, reader grouped · 1 · Practice retained · Raw p | 3.63e-5 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L442 · S-13 · Pooled LR, reader grouped · 1 · Practice retained · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L443 · S-13 · Pooled LR, reader grouped · 2 · Practice excluded · Estimate [95% CI] | 0.530 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L443 · S-13 · Pooled LR, reader grouped · 2 · Practice excluded · Estimate [95% CI] | 0.513 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L443 · S-13 · Pooled LR, reader grouped · 2 · Practice excluded · Estimate [95% CI] | 0.546 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L443 · S-13 · Pooled LR, reader grouped · 2 · Practice excluded · Raw p | 0.0008 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L443 · S-13 · Pooled LR, reader grouped · 2 · Practice excluded · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L444 · S-13 · Pooled GB, reader grouped · 3 · Practice retained · Estimate [95% CI] | 0.511 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L444 · S-13 · Pooled GB, reader grouped · 3 · Practice retained · Estimate [95% CI] | 0.497 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L444 · S-13 · Pooled GB, reader grouped · 3 · Practice retained · Estimate [95% CI] | 0.526 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L444 · S-13 · Pooled GB, reader grouped · 3 · Practice retained · Raw p | 0.178 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L444 · S-13 · Pooled GB, reader grouped · 3 · Practice retained · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L445 · S-13 · Pooled GB, reader grouped · 4 · Practice excluded · Estimate [95% CI] | 0.511 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L445 · S-13 · Pooled GB, reader grouped · 4 · Practice excluded · Estimate [95% CI] | 0.495 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L445 · S-13 · Pooled GB, reader grouped · 4 · Practice excluded · Estimate [95% CI] | 0.526 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L445 · S-13 · Pooled GB, reader grouped · 4 · Practice excluded · Raw p | 0.104 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L445 · S-13 · Pooled GB, reader grouped · 4 · Practice excluded · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · Analysis | single | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-13.tsv][d93], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · Estimate [95% CI] | 0.528 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · Estimate [95% CI] | 0.512 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · Estimate [95% CI] | 0.543 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · Raw p | 0.001 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L446 · S-13 · Temporal GRU (single seed) · 5 · Practice retained · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L447 · S-13 · Temporal GRU (single seed) · 6 · Practice excluded · Analysis | single | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-13.tsv][d93], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L448 · S-13 · Difficulty, reader grouped · 7 · Practice retained · Estimate [95% CI] | 0.644 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L448 · S-13 · Difficulty, reader grouped · 7 · Practice retained · Estimate [95% CI] | 0.628 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L448 · S-13 · Difficulty, reader grouped · 7 · Practice retained · Estimate [95% CI] | 0.660 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L448 · S-13 · Difficulty, reader grouped · 7 · Practice retained · Raw p | 1.37e-28 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L448 · S-13 · Difficulty, reader grouped · 7 · Practice retained · 0.60 class | ≥0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L449 · S-13 · Difficulty, reader grouped · 8 · Practice excluded · Estimate [95% CI] | 0.642 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L449 · S-13 · Difficulty, reader grouped · 8 · Practice excluded · Estimate [95% CI] | 0.625 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L449 · S-13 · Difficulty, reader grouped · 8 · Practice excluded · Estimate [95% CI] | 0.659 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L449 · S-13 · Difficulty, reader grouped · 8 · Practice excluded · Raw p | 2.01e-27 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L449 · S-13 · Difficulty, reader grouped · 8 · Practice excluded · 0.60 class | ≥0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L450 · S-13 · Gaze LR, reader grouped · 9 · Practice retained · Estimate [95% CI] | 0.533 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L450 · S-13 · Gaze LR, reader grouped · 9 · Practice retained · Estimate [95% CI] | 0.518 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L450 · S-13 · Gaze LR, reader grouped · 9 · Practice retained · Estimate [95% CI] | 0.549 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L450 · S-13 · Gaze LR, reader grouped · 9 · Practice retained · Raw p | 3.63e-5 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L450 · S-13 · Gaze LR, reader grouped · 9 · Practice retained · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L451 · S-13 · Gaze LR, reader grouped · 10 · Practice excluded · Estimate [95% CI] | 0.530 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L451 · S-13 · Gaze LR, reader grouped · 10 · Practice excluded · Estimate [95% CI] | 0.513 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L451 · S-13 · Gaze LR, reader grouped · 10 · Practice excluded · Estimate [95% CI] | 0.546 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L451 · S-13 · Gaze LR, reader grouped · 10 · Practice excluded · Raw p | 0.0008 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L451 · S-13 · Gaze LR, reader grouped · 10 · Practice excluded · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L452 · S-13 · Paired gaze minus difficulty · 11 · Practice retained · Estimate [95% CI] | -0.111 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L452 · S-13 · Paired gaze minus difficulty · 11 · Practice retained · Estimate [95% CI] | -0.132 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L452 · S-13 · Paired gaze minus difficulty · 11 · Practice retained · Estimate [95% CI] | -0.090 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L452 · S-13 · Paired gaze minus difficulty · 11 · Practice retained · Raw p | 6.61e-17 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L453 · S-13 · Paired gaze minus difficulty · 12 · Practice excluded · Estimate [95% CI] | -0.112 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L453 · S-13 · Paired gaze minus difficulty · 12 · Practice excluded · Estimate [95% CI] | -0.135 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L453 · S-13 · Paired gaze minus difficulty · 12 · Practice excluded · Estimate [95% CI] | -0.090 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L453 · S-13 · Paired gaze minus difficulty · 12 · Practice excluded · Raw p | 4.43e-16 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L454 · S-13 · Gaze LR, item grouped · 13 · Practice retained · Estimate [95% CI] | 0.526 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L454 · S-13 · Gaze LR, item grouped · 13 · Practice retained · Estimate [95% CI] | 0.511 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L454 · S-13 · Gaze LR, item grouped · 13 · Practice retained · Estimate [95% CI] | 0.542 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L454 · S-13 · Gaze LR, item grouped · 13 · Practice retained · Raw p | 0.0006 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L454 · S-13 · Gaze LR, item grouped · 13 · Practice retained · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L455 · S-13 · Gaze LR, item grouped · 14 · Practice excluded · Estimate [95% CI] | 0.516 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L455 · S-13 · Gaze LR, item grouped · 14 · Practice excluded · Estimate [95% CI] | 0.499 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L455 · S-13 · Gaze LR, item grouped · 14 · Practice excluded · Estimate [95% CI] | 0.533 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L455 · S-13 · Gaze LR, item grouped · 14 · Practice excluded · Raw p | 0.115 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L455 · S-13 · Gaze LR, item grouped · 14 · Practice excluded · 0.60 class | 0.60 | [report_tables.py][d1] | [S-13.tsv][d93] |
| S L471 · S-14 · column headings · 0.60 class | 0.60 | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-14.tsv][d94], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L473 · S-14 · Pooled LR, reader grouped · 1 · Shift | -0.004 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L474 · S-14 · Pooled GB, reader grouped · 2 · Shift | -0.0004 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L475 · S-14 · Temporal GRU (single seed) · 3 · Analysis | single | [report_tables.py][d1], [onestop_practice.py][d36], [onestop_replay.py][d32] | [S-14.tsv][d94], [practice.json][d37], [practice_reader_auc.json][d38] |
| S L476 · S-14 · Difficulty, reader grouped · 4 · Shift | -0.002 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L477 · S-14 · Gaze LR, reader grouped · 5 · Shift | -0.004 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L478 · S-14 · Paired gaze minus difficulty · 6 · Shift | -0.002 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L479 · S-14 · Gaze LR, item grouped · 7 · Shift | -0.010 | [report_tables.py][d1] | [S-14.tsv][d94] |
| S L490 · Word-level interval replay | 18 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.499 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.630 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 42 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.628 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.634 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.60 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L490 · Word-level interval replay | 0.65 | [reader_sensitivity.py][d10], [interval_checks.py][d11] | [five_seed_summary.json][d12], [interval_replay.json][d13] |
| S L492 · Independent selection intervals | 0.011 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | zero | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | zero | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0.10 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | zero | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0.022 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0.033 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0.445 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0.456 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 16 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |
| S L492 · Independent selection intervals | 0 | [interval_checks.py][d11], [reader_sensitivity.py][d10] | [independent_intervals.json][d78], [online_burden.json][d29], [reader_sensitivity.json][d47], [chance_tests.json][d58] |

### Values inside the figures

| Paper location and quantity | As reported | Script | Result |
|---|---:|---|---|
| Figure 1 · printed label 1 | Three | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 1 | three | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 4 | 18 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 4 | 46 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 5 | 828 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 10 | 44 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 10 | 50 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 11 | 2,200 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 16 | 180 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 16 | 330 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 17 | 10,078 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 17 | 360 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 21 | one | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 24 | 330 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 25 | 0.526 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 25 | 0.511 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 25 | 0.542 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 25 | = 0.0006 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 25 | 360 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 26 | 0.516 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 26 | 0.499 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 26 | 0.533 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 1 · printed label 26 | = 0.115 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 1 | 0.4 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 2 | 0.6 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 3 | 0.8 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 10 | 5 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 11 | 0.4 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 12 | 0.6 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 13 | 0.8 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 25 | 0.4 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 26 | 0.6 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 27 | 0.8 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 32 | −0.2 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 33 | −0.1 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 34 | 0.0 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 35 | 0.1 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 46 | 95 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 57 | 0.60 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 57 | Single | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .526 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .511 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .542 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | = .0006 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | 360 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .516 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .499 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | .533 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 59 | = .115 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 60 | .644 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 60 | .628 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 60 | .660 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 60 | .60 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 61 | 95 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 62 | +.039 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 62 | .014 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 62 | .064 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 63 | +.048 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 63 | .004 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 63 | .094 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 64 | -.046 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 64 | -.069 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 64 | -.023 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 65 | -.036 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 65 | -.063 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 65 | -.010 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 66 | -.045 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 66 | -.069 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 66 | -.020 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 67 | -.001 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 67 | -.014 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 67 | .010 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 68 | -.002 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 68 | -.014 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 68 | .009 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 69 | +.043 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 69 | .017 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 69 | .068 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 70 | -.111 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 70 | -.132 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 70 | -.090 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 71 | -.136 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 71 | -.193 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 71 | -.082 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 72 | 95 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · printed label 74 | +0.03 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 7 | 0.0 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 8 | 0.5 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 9 | 1.0 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 15 | = 1.000 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 16 | third | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 16 | two | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 16 | = 0.640 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 17 | = 0.919 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · printed label 18 | one | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 4 · printed label 3 | 0.0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 4 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 5 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 6 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 8 | 0.382 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 9 | 0.136 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 13 | 0.0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 14 | 0.5 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 15 | 1.0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 23 | 10 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · printed label 24 | 95 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 2 · zuco · Difficulty · mean  | 0.69929574 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Difficulty · interval 1 | 0.64836549 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Difficulty · interval 2 | 0.74807555 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Length · mean  | 0.61747981 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Length · interval 1 | 0.5398201 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Length · interval 2 | 0.69671603 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze LR · mean  | 0.52156342 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze LR · interval 1 | 0.4907767 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze LR · interval 2 | 0.55507002 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · EEG LR · mean  | 0.52438763 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · EEG LR · interval 1 | 0.43744113 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · EEG LR · interval 2 | 0.62286648 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion LR · mean  | 0.52179831 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion LR · interval 1 | 0.42988502 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion LR · interval 2 | 0.61604807 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion GB · mean  | 0.54890837 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion GB · interval 1 | 0.48799857 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Fusion GB · interval 2 | 0.60972403 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze GRU (5 seeds) · mean  | 0.56296862 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze GRU (5 seeds) · interval 1 | 0.49859328 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · zuco · Gaze GRU (5 seeds) · interval 2 | 0.63040907 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Difficulty · mean  | 0.53084364 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Difficulty · interval 1 | 0.50090709 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Difficulty · interval 2 | 0.56196148 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze LR · mean  | 0.57924877 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze LR · interval 1 | 0.55060543 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze LR · interval 2 | 0.60869688 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · EEG LR · mean  | 0.49743139 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · EEG LR · interval 1 | 0.47006511 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · EEG LR · interval 2 | 0.52446013 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Fusion LR · mean  | 0.53330053 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Fusion LR · interval 1 | 0.50434539 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Fusion LR · interval 2 | 0.56227191 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze LR · mean  | 0.57915848 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze LR · interval 1 | 0.55012726 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze LR · interval 2 | 0.60900378 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion LR · mean  | 0.54327893 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion LR · interval 1 | 0.50858249 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion LR · interval 2 | 0.57799378 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Low-dim. fusion · mean  | 0.57813958 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Low-dim. fusion · interval 1 | 0.54637572 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Low-dim. fusion · interval 2 | 0.60949471 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned low-dim. · mean  | 0.57710052 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned low-dim. · interval 1 | 0.54514833 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned low-dim. · interval 2 | 0.60871633 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze GB · mean  | 0.58183135 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze GB · interval 1 | 0.55424339 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned gaze GB · interval 2 | 0.61059458 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion GB · mean  | 0.53690413 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion GB · interval 1 | 0.50659107 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Tuned fusion GB · interval 2 | 0.56695169 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze GRU† · mean  | 0.55829223 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze GRU† · interval 1 | 0.52795362 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · roamm · Gaze GRU† · interval 2 | 0.58791833 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Difficulty · mean  | 0.64410123 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Difficulty · interval 1 | 0.6284202 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Difficulty · interval 2 | 0.65994023 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze LR · mean  | 0.5334858 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze LR · interval 1 | 0.51784268 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze LR · interval 2 | 0.54874034 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Full-key item gaze‡ · mean  | 0.52642446 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Full-key item gaze‡ · interval 1 | 0.51069881 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Full-key item gaze‡ · interval 2 | 0.54190989 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze GRU† · mean  | 0.52769459 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze GRU† · interval 1 | 0.51198815 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · onestop · Gaze GRU† · interval 2 | 0.54326138 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze + difficulty − difficulty · mean  | 0.038942841 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze + difficulty − difficulty · interval 1 | 0.014275791 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze + difficulty − difficulty · interval 2 | 0.063555205 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze − difficulty · mean  | 0.048405125 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze − difficulty · interval 1 | 0.0039040407 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: gaze − difficulty · interval 2 | 0.093999915 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: fixed fusion LR − gaze LR · mean  | -0.045948243 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: fixed fusion LR − gaze LR · interval 1 | -0.068771013 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: fixed fusion LR − gaze LR · interval 2 | -0.023066831 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion LR − tuned gaze LR · mean  | -0.035879554 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion LR − tuned gaze LR · interval 1 | -0.062664679 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion LR − tuned gaze LR · interval 2 | -0.01010695 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion GB − tuned gaze GB · mean  | -0.044927218 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion GB − tuned gaze GB · interval 1 | -0.069100202 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned fusion GB − tuned gaze GB · interval 2 | -0.019839968 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: low-dim. fusion − gaze · mean  | -0.0011091893 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: low-dim. fusion − gaze · interval 1 | -0.013640105 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: low-dim. fusion − gaze · interval 2 | 0.010176459 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned low-dim. − tuned gaze LR · mean  | -0.0020579684 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned low-dim. − tuned gaze LR · interval 1 | -0.014456832 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: tuned low-dim. − tuned gaze LR · interval 2 | 0.0091531219 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: demeaned gaze + difficulty − difficulty · mean  | 0.042564844 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: demeaned gaze + difficulty − difficulty · interval 1 | 0.017159396 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ROAMM: demeaned gaze + difficulty − difficulty · interval 2 | 0.067887016 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · OneStop: gaze − difficulty · mean  | -0.11061542 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · OneStop: gaze − difficulty · interval 1 | -0.1321014 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · OneStop: gaze − difficulty · interval 2 | -0.089820314 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ZuCo: best sensing (gaze GRU) − difficulty · mean  | -0.13632713 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ZuCo: best sensing (gaze GRU) − difficulty · interval 1 | -0.19309563 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 2 · effects · ZuCo: best sensing (gaze GRU) − difficulty · interval 2 | -0.082250868 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Tempered PoE · r_mean_by_rung · 1 | 0.81114252 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Tempered PoE · r_mean_by_rung · 2 | 0.54492263 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Tempered PoE · r_mean_by_rung · 3 | 0.62824391 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Vanilla PoE · r_mean_by_rung · 1 | 0.82674395 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Vanilla PoE · r_mean_by_rung · 2 | 0.52084559 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Masked MLP · r_mean_by_rung · 1 | 0.94644895 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Masked MLP · r_mean_by_rung · 2 | 0.61328034 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Masked MLP · r_mean_by_rung · 3 | 0.79479023 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Reconstruction references · r_reference_by_rung · 1 | 0.99999988 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Reconstruction references · r_reference_by_rung · 2 | 0.99999988 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Reconstruction references · r_reference_by_rung · 3 | 0.64010837 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 3 · Reconstruction references · pooled_footnote_only · 1 | 0.91901755 | [generate_figures.py][d68] | [figure_values.json][d69] |
| Figure 4 · roamm · difficulty · precision | 0.34545455 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · lower | 0.27272727 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · upper | 0.41818182 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10014 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10052 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10059 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10073 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10081 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10084 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10085 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10089 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10094 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10100 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10103 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10110 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10111 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10115 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10117 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10121 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10125 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10138 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10139 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10141 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10144 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10145 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10148 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10153 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10156 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10158 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10159 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10160 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10165 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10173 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10177 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10178 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10180 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10181 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10183 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10185 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10186 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10188 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10192 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10195 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10196 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10197 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10200 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · difficulty · s10202 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · precision | 0.51818182 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · lower | 0.45454545 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · upper | 0.58636364 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10014 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10052 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10059 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10073 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10081 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10084 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10085 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10089 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10094 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10100 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10103 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10110 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10111 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10115 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10117 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10121 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10125 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10138 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10139 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10141 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10144 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10145 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10148 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10153 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10156 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10158 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10159 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10160 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10165 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10173 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10177 | 1 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10178 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10180 | 1 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10181 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10183 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10185 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10186 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10188 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10192 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10195 | 1 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10196 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10197 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10200 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze · s10202 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · precision | 0.50454545 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · lower | 0.44545455 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · upper | 0.56818182 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10014 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10052 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10059 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10073 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10081 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10084 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10085 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10089 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10094 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10100 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10103 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10110 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10111 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10115 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10117 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10121 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10125 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10138 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10139 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10141 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10144 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10145 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10148 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10153 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10156 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10158 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10159 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10160 | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10165 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10173 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10177 | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10178 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10180 | 1 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10181 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10183 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10185 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10186 | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10188 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10192 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10195 | 1 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10196 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10197 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10200 | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · roamm · gaze_plus_difficulty · s10202 | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · precision | 0.33333333 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · lower | 0.22222222 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · upper | 0.44472222 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YAC | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YAG | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YAK | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YDG | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YDR | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YFR | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YFS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YHS | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YIS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YLS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YMD | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YMS | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YRH | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YRK | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YRP | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YSD | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YSL | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · difficulty · YTL | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · precision | 0.077777778 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · lower | 0.022222222 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · upper | 0.13333333 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YAC | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YAG | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YAK | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YDG | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YDR | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YFR | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YFS | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YHS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YIS | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YLS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YMD | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YMS | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YRH | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YRK | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YRP | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YSD | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YSL | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze · YTL | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · precision | 0.28888889 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · lower | 0.17777778 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · upper | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YAC | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YAG | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YAK | 0.8 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YDG | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YDR | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YFR | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YFS | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YHS | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YIS | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YLS | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YMD | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YMS | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YRH | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YRK | 0 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YRP | 0.4 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YSD | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YSL | 0.2 | [generate_figures.py][d68] | [prompting_values.json][d79] |
| Figure 4 · zuco · gaze_plus_difficulty · YTL | 0.6 | [generate_figures.py][d68] | [prompting_values.json][d79] |

[d1]: scripts/report_tables.py
[d2]: results/superseded/roamm_position_key/protocol/design.json
[d3]: scripts/check_results.py
[d4]: results/superseded/roamm_position_key/tables/1.tsv
[d5]: scripts/audit_r4_equivalence.py
[d6]: results/superseded/roamm_position_key/r4/equivalence.json
[d7]: scripts/audit_r2_content_item.py
[d8]: results/superseded/roamm_position_key/r2/r2_results.json
[d9]: results/superseded/roamm_position_key/tables/4.tsv
[d10]: scripts/reader_sensitivity.py
[d11]: scripts/interval_checks.py
[d12]: results/e6_wordgru_corrected/five_seed_summary.json
[d13]: results/zuco/interval_replay.json
[d14]: results/superseded/roamm_position_key/protocol/glossary.json
[d15]: results/superseded/roamm_position_key/tables/3.tsv
[d16]: results/superseded/roamm_position_key/tables/S-1.tsv
[d17]: scripts/roamm_controls.py
[d18]: results/superseded/roamm_position_key/roamm/controls.json
[d19]: scripts/workload_ladder.py
[d20]: scripts/audit_l5_trivial_baseline.py
[d21]: scripts/audit_e1_circularity_strong.py
[d22]: scripts/audit_l3_channel_disjoint.py
[d23]: results/workload/ladder.json
[d24]: results/workload/tempered.json
[d25]: results/workload/vanilla.json
[d26]: results/workload/masked_mlp.json
[d27]: results/l5_trivial/l5_results.json
[d28]: scripts/audit_r5_online_burden.py
[d29]: results/superseded/roamm_position_key/r5/online_burden.json
[d30]: results/superseded/roamm_position_key/tables/10.tsv
[d31]: scripts/onestop_item_keys.py
[d32]: scripts/onestop_replay.py
[d33]: results/onestop/item_keys.json
[d34]: scripts/audit_roamm_assemble.py
[d35]: scripts/audit_common.py
[d36]: scripts/onestop_practice.py
[d37]: results/onestop/practice.json
[d38]: results/onestop/practice_reader_auc.json
[d39]: scripts/participant_characteristics.py
[d40]: results/cohorts/derived.json
[d41]: results/cohorts/release.json
[d42]: results/superseded/roamm_position_key/tables/cohorts.tsv
[d43]: scripts/audit_labels_corrected.py
[d44]: results/labels_corrected/corrected_labels.json
[d45]: results/labels_corrected/accuracy_gate.json
[d46]: results/roamm/label_audit.json
[d47]: results/superseded/roamm_position_key/zuco/reader_sensitivity.json
[d48]: scripts/worked_examples.py
[d49]: scripts/audit_r1_sklearn.py
[d50]: scripts/audit_r1_neural.py
[d51]: results/r1/sklearn.json
[d52]: results/superseded/roamm_position_key/tables/S-5.tsv
[d53]: results/roamm/feature_census.json
[d54]: scripts/roamm_fixed_refit.py
[d55]: results/roamm/float_parse.json
[d56]: results/roamm/fixed_gb_refit.json
[d57]: results/zuco/gaze_coverage.json
[d58]: results/zuco/chance_tests.json
[d59]: scripts/roamm_ratio_sensitivity.py
[d60]: results/superseded/roamm_position_key/roamm/ratio_floor.json
[d61]: scripts/audit_roamm_temporal.py
[d62]: scripts/audit_onestop.py
[d63]: results/superseded/roamm_position_key/tables/8.tsv
[d64]: results/superseded/roamm_position_key/tables/2.tsv
[d65]: results/superseded/roamm_position_key/tables/11.tsv
[d66]: scripts/audit_roamm_loso.py
[d67]: results/roamm/roamm_loso_results.json
[d68]: scripts/generate_figures.py
[d69]: results/superseded/roamm_position_key/plots/figure_values.json
[d70]: results/zuco/variability.json
[d71]: results/superseded/roamm_position_key/tables/5.tsv
[d72]: results/superseded/roamm_position_key/tables/6.tsv
[d73]: results/superseded/roamm_position_key/tables/7.tsv
[d74]: results/superseded/onestop_short_key.json
[d75]: results/onestop/overlap.json
[d76]: results/onestop/version_counts.json
[d77]: results/superseded/roamm_position_key/tables/9.tsv
[d78]: results/superseded/roamm_position_key/r5/independent_intervals.json
[d79]: results/superseded/roamm_position_key/plots/prompting_values.json
[d80]: scripts/audit_diagnostics_corrected.py
[d81]: results/diagnostics_corrected/diagnostics.json
[d82]: results/diagnostics_corrected/paired_tests.json
[d83]: results/superseded/roamm_position_key/tables/S-2.tsv
[d84]: results/superseded/roamm_position_key/tables/S-3.tsv
[d85]: results/superseded/roamm_position_key/tables/S-4.tsv
[d86]: results/superseded/roamm_position_key/tables/S-6.tsv
[d87]: results/superseded/roamm_position_key/tables/S-7.tsv
[d88]: results/superseded/roamm_position_key/tables/S-8.tsv
[d89]: results/superseded/roamm_position_key/tables/S-9.tsv
[d90]: results/superseded/roamm_position_key/tables/S-10.tsv
[d91]: results/superseded/roamm_position_key/tables/S-11.tsv
[d92]: results/superseded/roamm_position_key/tables/S-12.tsv
[d93]: results/superseded/roamm_position_key/tables/S-13.tsv
[d94]: results/superseded/roamm_position_key/tables/S-14.tsv
