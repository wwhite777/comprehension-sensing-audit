![Figure 1. Reading trials, outcomes, and retrospective selection.](fig1.png)

# Can Sensors Predict Reading Errors Better Than Other Readers’ Answers on the Same Text?

Earlier readers’ answers tell us which texts tend to cause errors. On shared sentences and article pages, those answers ranked errors more accurately than the evaluated sensor models. Only the page analysis tested whether gaze added information once text difficulty was known. It found little change in ranking. Selecting likely errors in hindsight leaves open whether giving a reader help would improve comprehension.

## Findings

The analyses cover 242 adult readers of English. Area under the receiver operating characteristic curve (AUC) gives the probability that an error receives a higher risk score than a correct answer from the same reader, with half credit for ties. Readers receive equal weight. The study used 0.60 as a reference for sentence ranking and 0.03 as a reference for added AUC. Intervals describe variation across readers on the texts studied.

- **ZuCo sentences.** Answer-history difficulty reached AUC 0.699. The highest sensor mean was 0.563 for a word-level gaze gated recurrent unit. In the original 18 readers, none of the sensor configurations rejected chance on the reader-level Wilcoxon signed-rank tests. The classical tests used Holm adjustment. Nine of 14 configurations had pointwise 95% bootstrap upper bounds below 0.60. Two readers with missing pooled gaze had zero-filled features. The historical gaze-only logistic regression assigned YMS an AUC of 0.524, inconsistent with the tied-input value of 0.500. Restricting reporting to the 16 readers with pooled gaze gave 0.523 [0.488, 0.559] with the original fits.
- **ROAMM article pages.** Earlier readers’ answers on the same article page reached AUC 0.725 [0.707, 0.743]. Gaze alone reached 0.579. Adding gaze to difficulty in fixed logistic regression changed AUC by −0.002 [−0.014, 0.008]. The paired reader-level Wilcoxon signed-rank test gave Holm-adjusted *p* = 1.0000. The upper interval limit stayed below 0.03 across training encodings. Gaze after subtracting the mean gaze for each article page reached AUC 0.557 (Holm-adjusted *p* = 0.0079 against chance). Its addition to page difficulty gave no reliable gain. Adding high-dimensional electroencephalography (EEG) features to tuned gaze lowered AUC. Compact fusion showed no clear gain.
- **OneStop paragraphs.** With readers held out and practice trials included, paragraph-version difficulty reached AUC 0.644 [0.628, 0.660]. Gaze minus difficulty was −0.111 [−0.132, −0.090]. Holding out paragraph versions while retaining readers in training gave gaze AUC 0.526 [0.511, 0.542]. The version at the other difficulty level appeared in training for 88.7% of held-out trials. Excluding practice trials gave 0.516 [0.499, 0.533] on that split (two-sided Wilcoxon *p* = 0.115). The gaze features included word count and reading speed. Neither the paragraph nor the sentence comparison estimated an added-gaze AUC.
- **Workload.** The ZuCo workload index can be calculated from the EEG ratios or their component powers using the original numerical safeguards. Both arithmetic controls gave pooled Pearson *r* = 1.000. When input and target used disjoint channels, the target changed and the recorded correlation measured association across channels.
- **Retrospective selection.** Precision is the fraction of flagged trials with a wrong answer. At five flags per reader, gaze minus difficulty gave a paired precision difference of −0.256 [−0.378, −0.144] on sentences and −0.136 [−0.218, −0.050] on article pages. On pages, combined gaze and difficulty minus difficulty alone gave +0.041 [−0.009, 0.091]. This interval spans zero, so the combined advantage remains unresolved. Only the own-answer training encoding gave a wholly positive interval for the combined policy, +0.045 [0.005, 0.091]. These are paired reader-bootstrap intervals. No reader received a prompt.

## Item keys

ROAMM randomized article order. Run and page position can therefore identify different texts for different readers. Joining on reader, run and page linked all 2,200 trials to the public behavioral file. The analysis then grouped by article (`reading`) and page (`page`) to estimate difficulty and subtract page-mean gaze. The earlier position-key estimates are indexed separately. [Earlier analysis](results/superseded/roamm_position_key/README.md)

Training difficulty differed across three encodings. **A** includes the training reader’s own answer in the mean. **B** leaves that reader out. **C**, the primary encoding, splits training readers into five groups and gives each row the mean among readers outside its group. The primary partition used seed 0, with seeds 1 through 4 as sensitivities. Every validation or test row uses only readers in its fitting partition. ZuCo and OneStop retained their original own-answer training encoding.

To obtain the identity file, open the ROAMM snapshot below and download `derivatives/behavioral/roamm_page_level_reading_data.csv` from the file tree. The release identifies the dataset as CC0. This archive includes the derived linkage of reader, run, page and article. From the repository root, run `./scripts/roamm_rekey/item_keys.py path/to/roamm_page_level_reading_data.csv` to verify the snapshot checksum and rebuild the linkage. [OpenNeuro ds007629, snapshot 1.3.0](https://openneuro.org/datasets/ds007629/versions/1.3.0) · [Derived key map](results/roamm/keymap.csv)

## Corrected answer labels

The initial ZuCo extraction misread answer fields and attached responses to the wrong sentences. The reconstruction uses the released answer key and presentation order. It gives 113 errors among 828 answers. Mean accuracy was 86.35% against the published 86.36%. Accuracy matches the published two-decimal value for 17 of 18 readers. The ranking and selection analyses use the corrected labels. Learned workload probes used the earlier answer labels in joint training. ROAMM’s released accuracy fields agree across all 220 runs. OneStop uses the official correctness field and keys paragraph versions by batch, article, paragraph and difficulty level.

## Run

From the repository root, run the following standard-library check.

```sh
./scripts/check_results.py
```

The check reconstructs article-page difficulty from labels and the key map, compares the paired reader scores and policy precisions, and checks their reported intervals. The map links each paper table and figure to its code and records, with commands for a full page-model refit and for regenerating the plot data. [Map of paper elements](MAP.md)

The archive contains derived reader scores, label checks, page features and policy summaries. Rebuilding the initial features requires the original corpora. The OneStop provider controls access to the interest-area report. [ZuCo release](https://osf.io/2urht/) · [OneStop release](https://osf.io/2prdq/) · [OneStop access documentation](https://doi.org/10.1038/s41597-025-06272-2)

## Limitations

Shared-item difficulty requires answer histories from other readers of the same text. The corpora differ in reading units, questions and sensors. The OneStop paragraph-version holdout lacks a matched material comparator on unseen items. The original ZuCo gaze-only trial scores for YMS, fitted checkpoints, some historical tuning records and the corresponding within-reader disjoint-channel arithmetic estimate are unavailable. The article-page refit supplies reader-specific transferred cutoffs and flagged/error counts for the two policies using difficulty. The historical gaze-only transfer record gives aggregate results. Retrospective precision does not measure the effect of an intervention.

## Citation and license

Woncheol Jeong and Hayoung Oh. *Can Sensors Predict Reading Errors Better Than Other Readers’ Answers on the Same Text?*

The analysis code is distributed under the [MIT License](LICENSE).
