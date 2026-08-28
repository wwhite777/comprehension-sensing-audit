"""Assemble ALL CHI 2027 result tables from frozen + new result files.

Single source of truth for every number in the paper. Reads:
  frozen: result/v5_corrected/{v5_corrected_results.json, unified_eval.json}
  new:    result/chi2027/{e1_noratio,e2_gaze_only,e3_class_balance,
                          e4_kl_ladder,e5_loss_weights,e6_wordgru}
Writes result/chi2027/tables/ :
  t1_main.json        RQ1 ladder (per-model AUC + bootstrap CI + one-sample tests)
  t2_modality.json    RQ2 modality matrix incl. gaze-only sklearn + E6 GRU
  t3_circularity.json RQ3 315-dim vs 210-dim workload r + QA AUC
  t4_mechanism.json   E4 KL ladder + E5 weight grid
  stats.json          all paired Wilcoxon + Holm within comparison families
Run AFTER the relevant experiments finish; missing files are reported, never
invented. Rerun any time — idempotent.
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

import sys
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
from pathlib import Path
from scipy.stats import wilcoxon

R = Path(f"{RESULTS_ROOT}")
NEW = R / "chi2027"
OUT = NEW / "tables"
OUT.mkdir(parents=True, exist_ok=True)


def boot_ci(folds, n=10000, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.array(folds)
    means = [arr[rng.integers(0, len(arr), len(arr))].mean() for _ in range(n)]
    return [float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))]


def one_sample_vs_chance(folds):
    try:
        return float(wilcoxon(np.array(folds) - 0.5)[1])
    except ValueError:
        return 1.0


def holm(pdict):
    ks = sorted(pdict, key=lambda k: pdict[k])
    m, prev, out = len(ks), 0.0, {}
    for i, k in enumerate(ks):
        adj = min(1.0, (m - i) * pdict[k])
        prev = max(prev, adj)
        out[k] = prev
    return out


def load(p):
    p = Path(p)
    if not p.exists():
        print(f"  MISSING: {p}")
        return None
    return json.load(open(p))


def main():
    v5 = load(R / "v5_corrected/v5_corrected_results.json")
    uni = load(R / "v5_corrected/unified_eval.json")
    e1 = {m: load(NEW / f"e1_noratio/{m}/e1_unified_eval.json")
          for m in ['tempered', 'vanilla', 'masked_mlp']}
    e2 = load(NEW / "e2_gaze_only/e2_results.json")
    e6 = load(NEW / "e6_wordgru/e6_results.json")

    # ---- T1: RQ1 main ladder (deterministic 'both' for neural; sklearn direct)
    t1, fold_map = {}, {}
    for key, label, src in [
        ('logreg', 'Logistic Regression (EEG+gaze)', v5['logreg']),
        ('gradient_boosting', 'Gradient Boosting (EEG+gaze)', v5['gradient_boosting']),
    ]:
        folds = src['per_fold_qa_auc']
        fold_map[key] = folds
        t1[key] = {'label': label, 'auc_mean': float(np.mean(folds)),
                   'auc_std': float(np.std(folds)), 'ci': boot_ci(folds),
                   'p_vs_chance_raw': one_sample_vs_chance(folds)}
    if uni:
        for key, label in [('masked_mlp', 'Masked MLP'),
                           ('neurobelief_vanilla', 'PoE-VAE (vanilla)'),
                           ('neurobelief_tempered', 'PoE-VAE (tempered)')]:
            gate = load(NEW / "repro_gate/gate_report.json")
            folds = gate['part_a'][key]['both']['auc_per_fold'] if gate else None
            if folds is None:
                continue
            fold_map[key] = folds
            t1[key] = {'label': label, 'auc_mean': float(np.mean(folds)),
                       'auc_std': float(np.std(folds)), 'ci': boot_ci(folds),
                       'p_vs_chance_raw': one_sample_vs_chance(folds)}
    t1_holm = holm({k: v['p_vs_chance_raw'] for k, v in t1.items()})
    for k in t1:
        t1[k]['p_vs_chance_holm'] = t1_holm[k]
    json.dump(t1, open(OUT / "t1_main.json", 'w'), indent=2)

    # ---- T2: RQ2 modality matrix
    t2 = {}
    if v5:
        t2['sklearn'] = {
            'logreg': {'eeg_gaze': v5['logreg']['qa_auc_mean'],
                       'eeg_only': v5['logreg_eeg_only']['qa_auc_mean'],
                       'gaze_only': e2 and e2['logreg_gaze_only']['qa_auc_mean']},
            'gb': {'eeg_gaze': v5['gradient_boosting']['qa_auc_mean'],
                   'eeg_only': v5['gb_eeg_only']['qa_auc_mean'],
                   'gaze_only': e2 and e2['gb_gaze_only']['qa_auc_mean']},
        }
    if uni:
        t2['neural_unified'] = {m: {c: uni[m][c]['mean']
                                    for c in ['both', 'eeg_only', 'gaze_only']}
                                for m in uni}
    if e6:
        t2['word_gru_gaze'] = {'auc_mean': e6['qa_auc_mean'],
                               'auc_std': e6['qa_auc_std'],
                               'ci': boot_ci(e6['per_fold_qa_auc']),
                               'p_vs_chance_raw': one_sample_vs_chance(
                                   e6['per_fold_qa_auc'])}
        fold_map['word_gru'] = e6['per_fold_qa_auc']
    if e2:
        fold_map['logreg_gaze_only'] = e2['logreg_gaze_only']['per_fold_qa_auc']
        fold_map['gb_gaze_only'] = e2['gb_gaze_only']['per_fold_qa_auc']
        t2['gaze_only_ci'] = {
            'logreg': boot_ci(fold_map['logreg_gaze_only']),
            'gb': boot_ci(fold_map['gb_gaze_only']),
            'p_vs_chance_raw': {
                'logreg': one_sample_vs_chance(fold_map['logreg_gaze_only']),
                'gb': one_sample_vs_chance(fold_map['gb_gaze_only'])},
        }
    json.dump(t2, open(OUT / "t2_modality.json", 'w'), indent=2)

    # ---- T3: RQ3 circularity (315 vs 210 input)
    t3 = {}
    for m, d in e1.items():
        if d is None:
            continue
        t3[m] = {'noratio_210': {c: {'auc': d[c]['auc_mean'],
                                     'wl_r': d[c]['wl_r_mean']}
                                 for c in ['both', 'eeg_only', 'gaze_only']},
                 'full_315_ref': d['reference_315dim']}
    json.dump(t3, open(OUT / "t3_circularity.json", 'w'), indent=2)

    # ---- T4: mechanism (E4 KL ladder + E5 grid)
    t4 = {'kl_ladder': {}, 'weight_grid': {}}
    for v in ['kl0', 'kl01', 'klanneal']:
        d = load(NEW / f"e4_kl_ladder/{v}/e4_unified_eval.json")
        if d:
            t4['kl_ladder'][v] = {'both_auc': d['both']['auc_mean'],
                                  'ref_kl1': d['reference_kl1']['both']}
            fold_map[f'e4_{v}'] = d['both']['auc_per_fold']
    for cell in sorted((NEW / "e5_loss_weights").glob("*/e5_unified_eval.json")) \
            if (NEW / "e5_loss_weights").exists() else []:
        d = json.load(open(cell))
        t4['weight_grid'][cell.parent.name] = {'auc': d['auc_mean']}
    json.dump(t4, open(OUT / "t4_mechanism.json", 'w'), indent=2)

    # ---- paired stats within families (vs LR eeg+gaze reference)
    stats = {}
    if 'logreg' in fold_map:
        fam = {}
        ref = np.array(fold_map['logreg'])
        for k, folds in fold_map.items():
            if k == 'logreg' or len(folds) != len(ref):
                continue
            arr = np.array(folds)
            try:
                p = float(wilcoxon(arr, ref)[1])
            except ValueError:
                p = 1.0
            fam[k] = {'delta_vs_logreg': float((arr - ref).mean()), 'p_raw': p,
                      'cohens_d': float((arr - ref).mean() /
                                        ((arr - ref).std() + 1e-12))}
        fam_holm = holm({k: v['p_raw'] for k, v in fam.items()})
        for k in fam:
            fam[k]['p_holm'] = fam_holm[k]
        stats['vs_logreg_eeg_gaze'] = fam
    json.dump(stats, open(OUT / "stats.json", 'w'), indent=2)

    print(f"tables -> {OUT}")
    for k, v in t1.items():
        print(f"  T1 {v['label']}: {v['auc_mean']:.4f} CI {v['ci']} "
              f"p_chance(Holm) {v['p_vs_chance_holm']:.3f}")


if __name__ == "__main__":
    main()
