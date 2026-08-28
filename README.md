# Before Building Comprehension-Adaptive Readers

**A multi-dataset audit of prediction, target validity, and intervention burden**

![Dataset x evidence-contract matrix](fig1.png)

**Across three public reading corpora and 242 readers, no EEG or eye-tracking
model reliably told us whether a reader had understood what they just read. A
free, sensor-free baseline — *how hard is this passage?* — beat every sensing
model at sentence level (AUC 0.699 vs 0.563). And the EEG "cognitive workload"
target this literature routinely trains against turned out to be reconstructible
from the model's own inputs by arithmetic, with no learning at all.**

---

## The short version

Adaptive reading interfaces are an old dream: the e-reader notices you did not
follow that paragraph and offers a definition or a re-read prompt. EEG and gaze
are attractive because they are measured continuously, without asking the reader
anything. Before building such an interface, we asked whether the sensing layer
can carry the weight. Three public datasets, whole readers held out
(leave-one-subject-out), four questions in order: can any model **beat chance**;
does it **beat the free text-only baseline**; is the **target** it is trained on
independent of its own inputs; and at a fixed budget does it **put help in front
of the right readers**?

Answers: barely; no, at sentence level; **no — the standard EEG workload target
fails outright**; and yes, but only at page granularity, and only for gaze.

| level | best sensing | free content baseline | winner |
|---|---|---|---|
| ZuCo 2.0, sentence (18 readers, 828 trials) | 0.563 word-level gaze GRU, *p* = .108 | **0.699** item difficulty, *p* < .001 | content |
| OneStop, paragraph (180 readers, 10,078 trials) | 0.5335 pooled gaze LR, *p* = 3.6e-05 | **0.588** item difficulty, *p* < .001 | content |
| ROAMM, page (44 readers, 2,200 trials) | **0.579** gaze LR, *p* < .001 | 0.531 item difficulty, *p* = .078 | sensing |

Pooled spectral EEG adds nothing anywhere. The one place sensing earns a
CI-backed advantage is the coarsest one.

## The bug that ate our headline result

An earlier version of this work reported a word-level gaze GRU predicting
comprehension failure at AUC 0.616 — replicated at 0.637 and 0.653, positive in
17 of 18 readers, *p* < 0.001. It survived a full reproduction gate.

It was a **label bug**. The loader scored comprehension answers against the wrong
column of the released answer key and attached them by a colliding key. The tell
was visible the whole time: the pipeline claimed **34.9% correct on 3-option
questions** — human readers at chance — from only 720 labels.

We rebuilt correctness from the released answer keys and matched each question's
target-sentence text into the cached sentence stream. The corrected extraction
gives **828 labels (46 items x 18 readers)**, and per-subject accuracy now
reproduces the **published ZuCo 2.0 table exactly for 17 of 18 participants**
(the exception, YAK, is 73.91 vs 74.07 — one item). Pipeline positive rate 0.8635
against a published 0.8636. Label mean moved 0.35 -> 0.86; failure base rate
0.651 -> 0.136.

The headline did not survive. Same model, same code, corrected labels:

> **AUC 0.563, hierarchical 95% CI [0.499, 0.630], *p* = .108. Claim retracted.**
> The prior effect was substantially a label artifact.

**The transferable lesson:** the reproduction gate passed because it proved the
pipeline was *consistent with itself* and with the previous submission.
Consistency is not correctness. The only check that could have caught this was
**external ground truth** — the dataset's own published per-subject accuracy
table, available to us the whole time. Studies that derive labels from raw
released materials should gate them against an externally published summary
before gating anything else.

Every number below is from the corrected era.

## What we measured

A **sensing-to-action evidence contract**: four layers, each able to fail
independently; a system is justified only if all four hold.

| layer | question | test | pre-specified threshold |
|---|---|---|---|
| L1 prediction | above chance, reader-held-out? | Wilcoxon signed-rank on per-reader AUC, Holm-corrected within stated families | — |
| L2 sufficiency | above the deployment bar? | hierarchical bootstrap over readers x seeds | AUC >= **0.60** |
| L3 increment | adds over the free baseline? | paired per-reader deltas + equivalence bounds | delta >= **+0.03** |
| L4 action | better precision at a matched budget? | per-reader top-*k*, bootstrap CI | precision lift >= **+0.10** |

Thresholds were fixed during analysis planning — **after** the label correction,
**before** the bounds they gate. They are **pre-specified**, not pre-registered;
no timestamped registry backs them. CIs are hierarchical bootstraps over readers
x seeds, so seed noise and reader noise are both inside the interval.

The multimodal model under audit is a **Product-of-Experts VAE** over
sentence-level EEG + gaze. `x_E` in R^315 = per-channel theta band power (105) ||
alpha (105) || theta/alpha ratio (105) over 105 channels; `x_G` in R^9 pooled
gaze. Latent `z` in R^64, learned global Gaussian prior. Encoders: 3-layer MLPs
(input -> 128 -> 128 -> 64, GELU) emitting diagonal-Gaussian experts. Tempered
fusion `q(z|.) ∝ p(z) · Π_m q_m(z|x_m)^{β_m}`, closed form for diagonal
Gaussians, learned per-expert temperatures (sigmoid mapped to [0.1, 1.0], init
0.8). Loss = EEG recon + gaze recon + λ_KL·KL + λ_label·MSE(workload) +
λ_QA·BCE(y), free bits 0.1 nats/dim. AdamW lr 3e-4, wd 1e-5, cosine, batch 32,
<= 50 epochs, patience 10, modality dropout 0.3, grad clip 1.0, 5 seeds
{42, 123, 7, 2026, 31415}, deterministic posterior-mean inference.

## Results

**ZuCo 2.0, sentence, 18-fold LOSO, 828 labels, 13.6% incorrect. No model
rejects chance.**

| model | inputs | AUC | 95% CI | *p* |
|---|---|---|---|---|
| Logistic regression | EEG + gaze | 0.522 | [0.430, 0.616] | 1.000 |
| Gradient boosting | EEG + gaze | 0.549 | [0.488, 0.610] | 0.557 |
| Logistic regression / gradient boosting | EEG | 0.524 / 0.546 | | |
| Logistic regression / gradient boosting | gaze | 0.522 / 0.501 | | |
| Masked MLP | EEG + gaze | 0.513 | [0.461, 0.561] | |
| PoE-VAE, vanilla | EEG + gaze | 0.541 | [0.495, 0.589] | 0.060 |
| PoE-VAE, tempered | EEG + gaze | 0.536 | [0.484, 0.589] | 0.108 |
| PoE-VAE, KL-annealed | EEG + gaze | 0.545 | [0.503, 0.589] | |
| Word-level gaze GRU | gaze sequence | 0.563 | [0.499, 0.630] | 0.108 |
| **Item difficulty (no sensors)** | text only | **0.699** | | **< .001** |
| Sentence length alone (no sensors) | text only | 0.617 | | 0.018 |

**9 of 14 configurations have upper CI bounds below the 0.60 bar.** Seed
variability (0.01-0.03) is dwarfed by reader variability (0.08-0.10) — more
seeds cannot rescue these models.

**ROAMM, page, 44-fold LOSO, 2,200 pages.** Label validation: 220/220 runs match
the distributed `story_accuracy`.

| model | AUC | *p* |
|---|---|---|
| Gaze, logistic regression | 0.579 ± 0.098 | < .001 |
| Gaze, gradient boosting | 0.576 ± 0.086 | < .001 |
| EEG 128-dim / EEG compact | 0.497 / 0.504 | |
| EEG + gaze, logistic regression | 0.533 | 0.189 |
| Item difficulty (no sensors) | 0.531 | 0.078 |
| Gaze + difficulty *minus* difficulty | **+0.039** | 0.002 |

**OneStop, paragraph, 180 readers, 10,078 trials.** Pooled gaze LR 0.5335
(*p* = 3.63e-05); 63.9% of participants above chance. A temporal GRU over the
fixation sequence reaches 0.5277 (*p* = 0.00114) — **no advantage over pooling**,
and that is a fair fight: at a mismatched 4-epoch budget the GRU read 0.506
(n.s.); given the same 15-epoch budget as the pooled model it reads 0.528
(*p* = .001). Real signal, still no advantage.

**Equivalence bounds.** ROAMM gaze minus difficulty = +0.048, CI [0.004, 0.094]:
exceeds zero, but its lower bound does **not** reach the pre-specified +0.03. The
ROAMM EEG increment over gaze = -0.046, CI [-0.069, -0.023], entirely below zero.
Threshold sensitivity: at bars of 0.55 / 0.60 / 0.65, **0 / 9 / 14** of 14 models
are excluded — at 0.55 nothing is excluded, and we say so.

## The target-validity finding

![Leakage ladder](figures/fig3_leakage_ladder.png)

Much of this literature lacks comprehension labels, so it trains against an
**EEG-derived "cognitive workload" index** — typically a theta/alpha ratio — often
computed from the same channels and bands fed to the model as input.

We built a leakage ladder: rungs that progressively remove the arithmetic path
from input to target, each compared against a **no-learning arithmetic
reconstruction** of the target from the same inputs (correlation *r*).

| rung | Masked MLP | PoE-VAE vanilla | PoE-VAE tempered | no-learning arithmetic |
|---|---|---|---|---|
| ratio dims **included** | 0.946 | 0.827 | 0.811 | **1.000** |
| ratio dims **removed** (210-dim input) | 0.613 | 0.521 | 0.545 | **1.000** |
| target channels **excluded** (input ch. 0-52, target ch. 53-104) | 0.795 | — | 0.628 | **0.919** |

**A learned model never exceeds the arithmetic baseline on any rung.** Deleting
the ratio dimensions does not help: theta and alpha remain, and a **2-parameter
linear regression** from mean-theta and mean-alpha recovers the target at
*r* = 0.816 under LOSO. Even with input and target on disjoint channel sets,
cross-channel spectral correlation alone reconstructs it at *r* = 0.919.

A high correlation against this target is therefore not evidence that a model
learned anything about a reader's cognitive state — it is evidence that the
target is a function of the input. The ladder is implemented as auditable dataset
subclasses: `NoRatioDataset` (drops the 105 ratio dims, target unchanged) and
`ChannelDisjointDataset` (input = channels 0-52, target = mean theta/alpha over
channels 53-104).

## When does sensing actually pay?

![Intervention burden](figures/fig4_burden.png)

AUC does not tell a designer what to do. The operational question is: **if you
can interrupt on 10% of units, whom do you interrupt?** We match the budget
exactly across arms — per-reader top-*k*, seeded tie-breaking — and read precision.

| corpus | base rate | content difficulty | gaze | gaze + difficulty |
|---|---|---|---|---|
| ROAMM (page) | 0.382 | 0.345 [0.273, 0.418] | **0.518** [0.455, 0.586] | 0.505 |
| ZuCo (sentence) | 0.136 | **0.333** [0.222, 0.445] | 0.078 [0.022, 0.133] | 0.289 |

- **ROAMM, gaze vs content = +0.173, CI [+0.091, +0.259]** — an established
  positive, but the CI lower bound of +0.091 falls *just short* of the
  pre-specified +0.10. Established and below threshold; not a met threshold.
- **ZuCo, gaze vs content = -0.256, CI [-0.378, -0.144]** — a CI-backed
  **negative**. At sentence granularity, routing interventions by gaze is worse
  than routing by how hard the sentence is. Gaze + difficulty gives -0.044, CI
  [-0.100, +0.011]: **inconclusive**, not a win. Content difficulty alone lifts
  precision +0.197 over the ZuCo base rate.

**No mechanism claims are made.** Across 540 corrected-era checkpoints, learned
per-expert temperatures never leave initialisation (0.79-0.83 against an init of
0.80) and there is no posterior collapse (59-63 of 64 latent dims active). The
fusion mechanism never engages, so we draw no conclusions about why tempering did
or did not help.

## Datasets

All public; none redistributed here. `scripts/download_*` and
`scripts/chi27_roamm_fetch.py` fetch them.

| corpus | readers | granularity | modalities | source |
|---|---|---|---|---|
| ZuCo 2.0 (normal reading) | 18 | sentence | EEG + gaze | OSF `2urht` |
| ROAMM | 44 | page | EEG + gaze | OpenNeuro `ds007629` (CC0) |
| OneStop (ordinary reading) | 180 | paragraph | gaze | OSF `2prdq` |
| **total** | **242** | | | |

## Repository structure

| path | contents |
|---|---|
| `src/neurobelief/` | model package: PoE-VAE, masked-MLP and GRU-D baselines, ZuCo loader, EEG preprocessing, text-complexity features, trainer |
| `scripts/chi27_*.py` | every experiment behind a frozen artifact: repro gate, label correction, LOSO runs, content baselines, leakage ladder, equivalence bounds, burden analysis, ROAMM/OneStop replications |
| `scripts/plot_*.py`, `make_fig1_matrix_standalone.py`, `chi27_make_tables*.py` | figures and tables, reading only from `results/` |
| `results/labels_corrected/` | the corrected ZuCo QA labels (the P0 fix) |
| `results/repro_gate_v2/` | the external-ground-truth gate: per-subject accuracy vs the published ZuCo 2.0 table |
| `results/r1/ r2/ r4/ r5/` | prediction, content baselines, equivalence bounds, intervention burden |
| `results/e6_wordgru_corrected/` | the retracted-and-rerun word-level gaze GRU, 5 seeds |
| `results/e1_noratio/ l3_channel_disjoint/ l5_trivial/` | the leakage ladder (the first two carry `INVALIDATED_720_ERA_LABELS.md`; only their label-independent quantities are used) |
| `results/roamm/ onestop/` | external replications, incl. `roamm_page_features.csv` |
| `results/diagnostics_corrected/` | temperature and posterior-collapse diagnostics over 540 checkpoints |
| `fig1.png`, `figures/` | the four figures |

Scripts resolve paths from `REPO_ROOT` (default: repository root) and `DATA_ROOT`
(default: `./data`); no absolute paths are baked in. A Neural CDE code path
survives in `src/neurobelief/models/neurobelief.py` from an earlier framing and
is **not used by any experiment here**.

```bash
REPO_ROOT=$PWD DATA_ROOT=/path/to/corpora python scripts/chi27_r2_content_item.py
```

## Limitations

- **Secondary analysis only.** No interface was built, no user was studied. These
  are offline audits of public recordings: they bound what a sensing layer could
  supply, not what an adaptive reader would feel like.
- **The comprehension target is a reliability-limited proxy.** Multiple-choice QA
  correctness is noisy, sparse (46 items in ZuCo) and heavily imbalanced (13.6%
  incorrect). A ceiling on the label caps every model above it.
- **Not a direct replication.** The corpora differ in granularity, task, hardware
  and population, so cross-corpus AUCs are **not** comparable to one another.
  Each is an independent test of the same contract, not a meta-analysis.
- **Conclusions cover pooled spectral EEG only.** Word-aligned, event-locked and
  temporal EEG representations are untested; "EEG adds nothing" means "these
  features, pooled this way, added nothing".
- **Lab-grade equipment** (high-density caps, desk-mounted trackers). Consumer
  hardware would be worse, not better. **English corpora**, convenience samples.
- **Effects beneath our bounds are unresolved, not refuted.** An equivalence
  interval excluding +0.03 says the increment is smaller than that, not that it
  is zero.
- Thresholds are **pre-specified**, not pre-registered.

## Status

Prepared for **CHI 2027**. Built and gate-passed; **not yet submitted**. The
manuscript is kept private during anonymous review and is not in this repository.
An earlier version, framed as a proposed model rather than an audit, was
submitted to NeurIPS 2026 and rejected; the label bug above was found afterwards,
and the reframe followed from it. The package name `neurobelief` in `src/` is a
holdover from that framing — **this work proposes no system**.

## Author and license

Woncheol Jeong. MIT — see [LICENSE](LICENSE). The reading corpora analysed here
are covered by their own licenses and are not redistributed.
