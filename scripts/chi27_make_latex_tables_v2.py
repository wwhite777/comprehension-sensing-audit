"""Emit LaTeX tables for the POST-RECOVERY manuscript (v4) from frozen
corrected-label artifacts. Never hand-edit the outputs.

Outputs (chi2027/tables_gen/):
  t_harmonization.tex  dataset x estimand table (constants maintained here,
                       cross-checked against artifacts by the audit passes)
  t_zuco_main.tex      ZuCo corrected: models, hierarchical CIs, T1 bounds
  t_contracts.tex      content/item baselines + generalization contracts
  t_burden_online.tex  matched-budget prompting @10% (primary)
  t_burden_transfer.tex threshold-transfer prompting (secondary)
  t_all_configs.tex    all fourteen configurations with designations
  t_roamm.tex          ROAMM LOSO models (validated artifacts)
"""

# --- repository-relative paths -------------------------------------------
# Override either with an environment variable, e.g.
#   REPO_ROOT=/path/to/repo DATA_ROOT=/mnt/corpora python scripts/<this>.py
import os as _os
from pathlib import Path as _Path

REPO_ROOT = _os.environ.get("REPO_ROOT", str(_Path(__file__).resolve().parents[1]))
DATA_ROOT = _os.environ.get("DATA_ROOT", f"{REPO_ROOT}/data")
RESULTS_ROOT = f"{REPO_ROOT}/results"
FIGURES_ROOT = f"{REPO_ROOT}/figures"
SCRIPTS_ROOT = f"{REPO_ROOT}/scripts"
# -------------------------------------------------------------------------

import json
from pathlib import Path

R = Path(f"{RESULTS_ROOT}")
OUT = Path(f"{REPO_ROOT}/tables_gen")
OUT.mkdir(parents=True, exist_ok=True)


def w(name, body):
    (OUT / name).write_text(body.rstrip("\n") + "\n\\bottomrule\n")
    print(f"wrote {name}")


def f3(x):
    return f"{x:.3f}"


def pfmt(p):
    return "$<.001$" if p < 0.001 else f"{p:.3f}"


# ---------------- harmonization table ----------------
rows = [
    "ZuCo 2.0 & sentence & EEG+gaze & 18 & 46 & 828 & 86.4\\% & LOSO (18) & "
    "reconstructed from released keys; gated on published per-subject "
    "scores \\\\",
    "ROAMM & page & EEG+gaze & 44 & 50 & 2{,}200 & 61.8\\% & LOSO (44) & "
    "released scores; recomputed accuracies match 220/220 runs \\\\",
    "OneStop (ordinary) & paragraph & gaze & 180 & 65 & 10{,}078 & 80.7\\% & "
    "reader-grouped 10-fold & official \\texttt{is\\_correct} field \\\\",
]
w("t_harmonization.tex", "\n".join(rows))

# ---------------- ZuCo main (corrected) ----------------
sk = json.load(open(R / "r1/sklearn.json"))
asm = json.load(open(R / "r1/r1_neural_assembly.json"))
gru = json.load(open(R / "e6_wordgru_corrected/five_seed_summary.json"))
r4 = json.load(open(R / "r4/equivalence.json"))
zb = r4['zuco_upper_bounds']
rows = []
for k, label in [('lr_both', 'Logistic regression (EEG+gaze)'),
                 ('gb_both', 'Gradient boosting (EEG+gaze)'),
                 ('lr_eeg', 'Logistic regression (EEG)'),
                 ('gb_eeg', 'Gradient boosting (EEG)'),
                 ('lr_gaze', 'Logistic regression (gaze)'),
                 ('gb_gaze', 'Gradient boosting (gaze)')]:
    v, b = sk[k], zb[k]
    rows.append(f"{label} & 1 & {f3(v['qa_auc_mean'])} & "
                f"[{f3(b['ci95'][0])}, {f3(b['ci95'][1])}] & "
                f"{pfmt(v['p_vs_chance_holm'])} \\\\")
rows.append("\\midrule")
for k, label in [('masked_mlp', 'Masked MLP (multitask)'),
                 ('vanilla', 'PoE-VAE (vanilla)'),
                 ('tempered', 'PoE-VAE (tempered)'),
                 ('tempered_klanneal', 'PoE-VAE (KL-annealed)\\textsuperscript{e}')]:
    v = asm[k]
    rows.append(f"{label} & 5 & {f3(v['mean'])} & "
                f"[{f3(v['hier_ci95'][0])}, {f3(v['hier_ci95'][1])}] & "
                f"{pfmt(v['wilcoxon_p_seedavg'])} \\\\")
rows.append("\\midrule")
rows.append(f"Word-level gaze GRU & 5 & {f3(gru['seed_avg_reader_auc_mean'])} & "
            f"[{f3(gru['hier_ci95'][0])}, {f3(gru['hier_ci95'][1])}] & "
            f"{pfmt(gru['wilcoxon_p_seedavg'])} \\\\")
w("t_zuco_main.tex", "\n".join(rows))

# ---------------- contracts / content baselines ----------------
r2 = json.load(open(R / "r2/r2_results.json"))
z, ro, os_ = r2['zuco'], r2['roamm'], r2['onestop']
rows = [
    f"ZuCo & item difficulty (no sensors) & "
    f"{f3(z['item_difficulty_baseline']['auc_mean'])} & "
    f"{pfmt(z['item_difficulty_baseline']['p_vs_chance'])} \\\\",
    f"ZuCo & sentence length only & "
    f"{f3(z['sentence_length_baseline']['auc_mean'])} & "
    f"{pfmt(z['sentence_length_baseline']['p_vs_chance'])} \\\\",
    f"ZuCo & best sensing model (word-sequence GRU) & "
    f"{f3(gru['seed_avg_reader_auc_mean'])} & "
    f"{pfmt(gru['wilcoxon_p_seedavg'])} \\\\",
    "\\midrule",
    f"ROAMM & item difficulty & {f3(ro['difficulty_baseline']['auc_mean'])} & "
    f"{pfmt(ro['difficulty_baseline']['p_vs_chance'])} \\\\",
    f"ROAMM & gaze & {f3(ro['gaze_lr']['auc_mean'])} & "
    f"{pfmt(ro['gaze_lr']['p_vs_chance'])} \\\\",
    f"ROAMM & gaze+difficulty $-$ difficulty & "
    f"{ro['gaze_plus_difficulty_vs_difficulty']['delta_mean']:+.3f} & "
    f"{pfmt(ro['gaze_plus_difficulty_vs_difficulty']['p_paired'])} \\\\",
    "\\midrule",
    f"OneStop & item difficulty & "
    f"{f3(os_['difficulty_baseline_readerCV']['auc_mean'])} & "
    f"{pfmt(os_['difficulty_baseline_readerCV']['p_vs_chance'])} \\\\",
    f"OneStop & gaze (reader-grouped) & {f3(os_['gaze_readerCV']['auc_mean'])} & "
    f"{pfmt(os_['gaze_readerCV']['p_vs_chance'])} \\\\",
    f"OneStop & gaze (unseen items) & {f3(os_['gaze_itemgrouped']['auc_mean'])} & "
    f"{pfmt(os_['gaze_itemgrouped']['p_vs_chance'])} \\\\",
]
w("t_contracts.tex", "\n".join(rows))

# ---------------- online burden: matched primary + transfer appendix ----
r5 = json.load(open(R / "r5/online_burden.json"))
rows = []
for corpus, tag in [('roamm', 'ROAMM (page)'), ('zuco', 'ZuCo (sentence)')]:
    for pol, plabel in [('difficulty', 'content difficulty'),
                        ('gaze', 'gaze'),
                        ('gaze_plus_difficulty', 'gaze + difficulty')]:
        d = r5[corpus]['matched']['budget_10'][pol]
        lead = tag if pol == 'difficulty' else ''
        lc = d['lift_vs_content_ci']
        lift = ('---' if pol == 'difficulty' else
                f"{d['lift_vs_content_mean']:+.3f} "
                f"[{lc[0]:+.3f}, {lc[1]:+.3f}]")
        rows.append(
            f"{lead} & {plabel} & {f3(d['precision_mean'])} "
            f"[{f3(d['precision_ci'][0])}, {f3(d['precision_ci'][1])}] & "
            f"{d['lift_vs_base_mean']:+.3f} & {f3(d['coverage_mean'])} & "
            f"{lift} \\\\")
    rows.append("\\addlinespace")
w("t_burden_online.tex", "\n".join(rows))

rows = []
for corpus, tag in [('roamm', 'ROAMM (page)'), ('zuco', 'ZuCo (sentence)')]:
    for pol, plabel in [('difficulty', 'content difficulty'),
                        ('gaze', 'gaze'),
                        ('gaze_plus_difficulty', 'gaze + difficulty')]:
        d = r5[corpus]['transfer']['budget_10'][pol]
        lead = tag if pol == 'difficulty' else ''
        rows.append(
            f"{lead} & {plabel} & {f3(d['achieved_budget_mean'])} & "
            f"{f3(d['precision_mean_prompted'])} & "
            f"{f3(d['base_rate_same_population'])} & "
            f"{d['n_prompted']}/{d['n_eligible']} \\\\")
    rows.append("\\addlinespace")
w("t_burden_transfer.tex", "\n".join(rows))

# ---------------- all-14-configurations appendix table ----------------
rows = []
LB = {'lr_both': ('Logistic regression (EEG+gaze)', 1, 'primary'),
      'gb_both': ('Gradient boosting (EEG+gaze)', 1, 'primary'),
      'lr_eeg': ('Logistic regression (EEG)', 1, 'primary'),
      'gb_eeg': ('Gradient boosting (EEG)', 1, 'primary'),
      'lr_gaze': ('Logistic regression (gaze)', 1, 'primary'),
      'gb_gaze': ('Gradient boosting (gaze)', 1, 'primary'),
      'masked_mlp': ('Masked MLP (multitask)', 5, 'primary'),
      'vanilla': ('PoE-VAE (vanilla)', 5, 'primary'),
      'tempered': ('PoE-VAE (tempered)', 5, 'primary'),
      'vanilla_kl0': ('PoE-VAE (vanilla, no KL)', 5, 'exploratory'),
      'tempered_kl0': ('PoE-VAE (tempered, no KL)', 5, 'exploratory'),
      'tempered_kl01': ('PoE-VAE (tempered, KL 0.1)', 5, 'exploratory'),
      'tempered_klanneal': ('PoE-VAE (KL-annealed)', 5, 'exploratory'),
      'word_gru': ('Word-level gaze GRU', 5, 'primary')}
for k, (label, seeds, tag) in LB.items():
    v = r4['zuco_upper_bounds'][k]
    rows.append(f"{label} & {seeds} & {tag} & {f3(v['mean'])} & "
                f"[{f3(v['ci95'][0])}, {f3(v['ci95'][1])}] & "
                f"{'yes' if v['rules_out_T1'] else 'no'} \\\\")
w("t_all_configs.tex", "\n".join(rows))

# ---------------- ROAMM table (validated artifacts, unchanged) ----------
lo = json.load(open(R / "roamm/roamm_loso_results.json"))
rows = []
for k, label in [('gaze9_lr', 'Gaze only (LR)'), ('gaze9_gb', 'Gaze only (GB)'),
                 ('eeg128_lr', 'EEG 128-dim (LR)'),
                 ('eeg3_lr', 'EEG compact (LR)'),
                 ('both_lr', 'EEG+gaze (LR)'), ('both_gb', 'EEG+gaze (GB)')]:
    v = lo['models'][k]
    rows.append(f"{label} & {f3(v['auc_mean'])} $\\pm$ {f3(v['auc_std'])} & "
                f"{pfmt(v['p_vs_chance_holm'])} \\\\")
t = lo['temporal_gru']
rows.append("\\midrule")
rows.append(f"Gaze fixation-sequence GRU$^{{*}}$ & {f3(t['auc_mean'])} $\\pm$ "
            f"{f3(t['auc_std'])} & {pfmt(t['p_vs_chance'])} \\\\")
w("t_roamm.tex", "\n".join(rows))
print("done")
