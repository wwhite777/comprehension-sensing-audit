![Figure 1. Reading units, material baselines, workload reconstruction and retrospective prompting across the three corpora.](fig1.png)

# Auditing EEG and gaze decoders of reading outcomes

Can eye movements or scalp electrical activity help identify a reading passage that someone will misunderstand? A useful comparison is what we already know about the passage from earlier readers’ answers. This study compares those sources of information on sentences, pages and paragraphs. It also asks whether a model can recover a workload score simply because its inputs contain the ingredients of that score, and which incorrect answers different prompting rules would have selected in hindsight.

## Findings

The analyses cover 242 adult readers of English. Area under the receiver operating characteristic curve (AUC) measures how well a score ranks trials within a reader. The study averages these AUCs across readers. The authors chose 0.60 as an AUC threshold and 0.03 as an added-AUC threshold for interpreting these analyses.

- **ZuCo sentences.** Difficulty estimated from training readers’ answers reached AUC 0.699 on shared sentences. The highest mean among the evaluated sensor models was 0.563 for a word-level gaze gated recurrent unit. In the original 18 readers, no sensor configuration rejected chance on the reader-level Wilcoxon signed-rank tests. Classical tests used Holm adjustment within their family. Nine of 14 configurations had pointwise 95% bootstrap upper bounds below 0.60. The other five remained unresolved. Two readers had no recorded pooled gaze and remained in the primary analysis with zero-filled features. Omitting them from reporting gave two unadjusted neural rejections, neither of which survived Holm adjustment.
- **ROAMM pages.** In fixed logistic regression, adding gaze to training-reader page difficulty raised mean AUC by 0.039 (95% paired reader-bootstrap interval [0.014, 0.064], Holm-adjusted signed-rank *p* = 0.0089). Difficulty alone reached 0.531 and did not reject chance. The interval leaves the 0.03 increment threshold unresolved. After subtracting each page’s training-reader mean gaze, the fixed control retained an increment (Holm *p* = 0.0057). The tuned control did not reject in the same eight-contrast family (*p* = 0.1226). Tuned high-dimensional spectral EEG plus gaze scored below tuned gaze alone. Compact fusion showed no demonstrated increment.
- **OneStop paragraphs.** With readers held out and practice trials retained, full-key material difficulty reached AUC 0.644 [0.628, 0.660]. Gaze minus difficulty was −0.111 [−0.132, −0.090] in the paired reader comparison. In a different split, holding out paragraph versions while retaining readers in training gave 0.526 [0.511, 0.542]. The same paragraph at the other difficulty level occurred in training for 88.7% of held-out trials. Excluding practice trials gave 0.516 [0.499, 0.533] for that version-held-out split (two-sided Wilcoxon *p* = 0.115). Intervals resample readers. The feature set includes word count and reading speed.
- **Workload.** Applying the defining theta/alpha formula to the ZuCo inputs reproduced the workload target at pooled Pearson *r* = 1.000 when either the ratios or their components were available. This was an arithmetic calculation. With disjoint input and target channels the target changed, and the stored pooled correlation measured cross-channel association. There is no matching within-reader arithmetic estimate for that rung.
- **Retrospective prompting.** At a nominal 10% selection budget, the paired difference in precision for gaze minus material was −0.256 [−0.378, −0.144] on ZuCo and +0.173 [+0.091, +0.259] on ROAMM (retained 95% reader-bootstrap intervals). Precision is the fraction of selected trials with incorrect answers. The policies selected equal counts within each reader after rounding, using that reader’s full set of held-out scores.

## Corrected answer labels

Our initial ZuCo extraction misread the answer fields and attached responses to the wrong sentences. Its near-chance accuracy conflicted with the corpus publication. The reconstruction matches the recorded response against the released answer key and links the question to its sentence in presentation order. Across 828 answers there are 113 errors. Mean accuracy is 86.35% against the published 86.36%. Accuracy matches the published two-decimal value for 17 of 18 readers. The remaining difference is within 0.2 percentage points.

The ZuCo answer-ranking and selection analyses use the corrected labels. The learned workload probes used the earlier answer labels in joint training. The formula for workload is independent of the answers, but the joint training can affect the fitted parameters. ROAMM’s released accuracy fields agree across 220 of 220 runs. OneStop uses the official correctness field. Its primary material key combines batch, article, paragraph and difficulty level.

## Run

From the archive root, run the following command with system Python available. It uses the standard library and the shipped derived files.

```sh
./scripts/check_results.py
```

The check recomputes label counts, run accuracies, paired differences and cross-level overlap. Use the table and figure index to find individual estimates, their generating scripts and their replay limits. The source-line concordance includes protocol settings and worked examples. [Map of paper elements](MAP.md)

## What this archive can and cannot reproduce

- **From the archive alone.** The reader AUCs, seed-by-reader results, policy summaries, corrected ZuCo labels, derived ROAMM page features and OneStop grouping records support the checks above. With NumPy, pandas, SciPy and scikit-learn, the control and sensitivity scripts can replay inference on saved reader scores. The ROAMM controls can also refit on the archived page features. The plotting script redraws the figures from archived plot values with Matplotlib, NumPy and PyMuPDF. See the analysis commands and input conventions in the map.
- **After obtaining the corpora.** Rebuilding the ZuCo sentence cache and matching labels needs the natural-reading matrices, subject answers, task materials and released gaze features. Rebuilding ROAMM page or fixation features needs the synchronized recordings and metadata. Refitting OneStop requires the ordinary-reading interest-area report. The neural training code also requires PyTorch. The corpus providers control access and licensing. [ZuCo release](https://osf.io/2urht/) · [ROAMM release](https://openneuro.org/datasets/ds007629/versions/1.3.0) · [OneStop release](https://osf.io/2prdq/) · [OneStop access documentation](https://doi.org/10.1038/s41597-025-06272-2)
- **Limits of exact replay.** The archive has no fitted checkpoints or individual latent-diagnostic measurements. The original ZuCo YMS gaze-only trial scores, older tuned-fold records, matching disjoint-channel reader correlations, and prompted-reader identities and precision records for transferred thresholds are unavailable. A new training run cannot recover those historical records. The named word-level gaze interval replays from the saved seeds. The original matched-selection intervals are retained because their shared bootstrap stream cannot be reconstructed exactly. The fixed ROAMM gradient-boosting refit differs slightly from its saved scores. No corrected-label workload removal ladder or practice-excluded OneStop temporal fit was reported.

## Limitations

Shared-item material estimates need answer histories from earlier readers. In ROAMM the analysis treats a run and page number as the same page across readers, an assumption about assignment. The corpora differ in reading unit, participants, questions and available sensors. OneStop’s paragraph-version split has no matched unseen-item material comparator. Pointwise intervals apply to the named configurations. The thresholds have no independent deployment validation. The policies selected trials retrospectively. No prompts were delivered, and the analyses provide no estimate of clinical or educational benefit.

## Citation and license

Woncheol Jeong and Hayoung Oh. *Auditing EEG and Gaze Decoders of Reading Outcomes: Material Baselines, Target Derivability, and Retrospective Prompting*. Manuscript in preparation.

The analysis code is available under the [MIT License](LICENSE).
