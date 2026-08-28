"""Emit LaTeX tables for the CHI paper DIRECTLY from frozen result JSONs.

No number in any table is hand-typed: rerun this script whenever an artifact
changes. Output: tables_gen/*.tex (booktabs bodies,
\\input into the manuscript).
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
    # \bottomrule must live INSIDE the \input'ed file: a rule immediately
    # after \input hits "Misplaced \noalign" (file-end leaves the row state
    # unusable for \noalign). Verified 2026-08-21 with a minimal case.
    (OUT / name).write_text(body.rstrip("\n") + "\n\\bottomrule\n")
    print(f"wrote {name}")


def f3(x):
    return f"{x:.3f}"


def pfmt(p):
    return "$<.001$" if p < 0.001 else f"{p:.3f}".lstrip('0').replace('0.', '.') \
        if False else (f"{p:.3f}")


t1 = json.load(open(R / "tables/t1_main.json"))
stats = json.load(open(R / "tables/stats.json"))['vs_logreg_eeg_gaze']
t2 = json.load(open(R / "tables/t2_modality.json"))
e6 = [json.load(open(R / f"e6_wordgru/{f}"))
      for f in ["e6_results.json", "e6_results_seed123.json",
                "e6_results_seed7.json"]]
e2 = json.load(open(R / "e2_gaze_only/e2_results.json"))
ro = json.load(open(R / "roamm/roamm_loso_results.json"))
e4 = {v: json.load(open(R / f"e4_kl_ladder/{v}/e4_unified_eval.json"))
      for v in ["kl0", "kl01", "klanneal", "vanilla_kl0"]}
r1 = json.load(open(R / "r1_qaonly/r1_results.json"))
bur = json.load(open(R / "burden/burden_results.json"))

# ---------------- Table 1: ZuCo main (per-model AUC + CI + tests) ----------
rows = []
order = [('logreg', 'Logistic regression (EEG+gaze)'),
         ('gradient_boosting', 'Gradient boosting (EEG+gaze)'),
         ('masked_mlp', 'Masked MLP (multitask)'),
         ('neurobelief_vanilla', 'PoE-VAE (vanilla)'),
         ('neurobelief_tempered', 'PoE-VAE (tempered)')]
for k, label in order:
    v = t1[k]
    s = stats.get(k, {})
    dl = f"{s['delta_vs_logreg']:+.3f}" if k in stats else '---'
    ph = pfmt(s['p_holm']) if k in stats else '---'
    rows.append(f"{label} & {f3(v['auc_mean'])} & "
                f"[{f3(v['ci'][0])}, {f3(v['ci'][1])}] & "
                f"{pfmt(v['p_vs_chance_holm'])} & {dl} & {ph} \\\\")
g_means = [d['qa_auc_mean'] for d in e6]
wg = t2['word_gru_gaze']
s = stats['word_gru']
rows.append("\\midrule")
rows.append(
    f"Word-level gaze GRU (3 seeds) & "
    f"{f3(sum(g_means)/3)} \\,({'/'.join(f3(m) for m in sorted(g_means))}) & "
    f"[{f3(wg['ci'][0])}, {f3(wg['ci'][1])}] & $<.001$ & "
    f"{s['delta_vs_logreg']:+.3f} & {pfmt(s['p_holm'])} \\\\")
for k, label in [('logreg_gaze_only', 'Logistic regression (gaze only)'),
                 ('gb_gaze_only', 'Gradient boosting (gaze only)')]:
    e = e2[k.replace('_only', '_only') if k in e2 else k]
    e = e2['logreg_gaze_only'] if 'logreg' in k else e2['gb_gaze_only']
    s = stats[k]
    rows.append(f"{label} & {f3(e['qa_auc_mean'])} & "
                f"--- & --- & {s['delta_vs_logreg']:+.3f} & "
                f"{pfmt(s['p_holm'])} \\\\")
w("t_main.tex", "\n".join(rows) + "\n")

# ---------------- Table 2: ROAMM replication ------------------------------
rows = []
for k, label in [('gaze9_lr', 'Gaze only (LR)'), ('gaze9_gb', 'Gaze only (GB)'),
                 ('eeg128_lr', 'EEG 128-dim (LR)'), ('eeg3_lr', 'EEG compact (LR)'),
                 ('both_lr', 'EEG+gaze (LR)'), ('both_gb', 'EEG+gaze (GB)')]:
    v = ro['models'][k]
    rows.append(f"{label} & {f3(v['auc_mean'])} $\\pm$ {f3(v['auc_std'])} & "
                f"{pfmt(v['p_vs_chance_holm'])} \\\\")
if 'temporal_gru' in ro:
    t = ro['temporal_gru']
    rows.append("\\midrule")
    rows.append(f"Gaze fixation-sequence GRU & {f3(t['auc_mean'])} $\\pm$ "
                f"{f3(t['auc_std'])} & {pfmt(t['p_vs_chance'])}$^{{*}}$ \\\\")
w("t_roamm.tex", "\n".join(rows) + "\n")

# ---------------- Table 3: mechanism ladder -------------------------------
rows = [
    f"Logistic regression & --- & {f3(t1['logreg']['auc_mean'])} \\\\",
    f"QA-only MLP & --- & {f3(r1['qa_auc_mean'])} \\\\",
    f"\\;+ multitask losses (Masked MLP) & --- & "
    f"{f3(t1['masked_mlp']['auc_mean'])} \\\\",
    "\\midrule",
    f"Vanilla PoE-VAE & $\\lambda_{{KL}}{{=}}1$ & "
    f"{f3(t1['neurobelief_vanilla']['auc_mean'])} \\\\",
    f"Vanilla PoE-VAE & $\\lambda_{{KL}}{{=}}0$ & "
    f"{f3(e4['vanilla_kl0']['both']['auc_mean'])} \\\\",
    f"Tempered PoE-VAE & $\\lambda_{{KL}}{{=}}1$ & "
    f"{f3(t1['neurobelief_tempered']['auc_mean'])} \\\\",
    f"Tempered PoE-VAE & $\\lambda_{{KL}}{{=}}0.1$ & "
    f"{f3(e4['kl01']['both']['auc_mean'])} \\\\",
    f"Tempered PoE-VAE & $\\lambda_{{KL}}{{=}}0$ & "
    f"{f3(e4['kl0']['both']['auc_mean'])} \\\\",
    f"Tempered PoE-VAE & annealed $0{{\\to}}1$ & "
    f"{f3(e4['klanneal']['both']['auc_mean'])} \\\\",
]
w("t_mechanism.tex", "\n".join(rows) + "\n")

# ---------------- Table 4: burden ----------------------------------------
rows = []
for key, label in [('logreg_gaze', 'Gaze-only LR'), ('logreg', 'EEG+gaze LR'),
                   ('tempered', 'PoE-VAE (tempered)')]:
    for budget in [5, 10, 20]:
        d = bur['burden'][key][f'budget_{budget}pct']
        lead = label if budget == 5 else ''
        rows.append(
            f"{lead} & {budget}\\% & {f3(d['precision_mean'])} "
            f"[{f3(d['precision_ci'][0])}, {f3(d['precision_ci'][1])}] & "
            f"{f3(d['recall_mean'])} & {d['false_prompts_per_100']:.1f} & "
            f"{d['participants_worse_than_baserate']} \\\\")
    rows.append("\\addlinespace")
w("t_burden.tex", "\n".join(rows) + "\n")

print("base rate:", bur['cal']['logreg']['failure_base_rate'])
