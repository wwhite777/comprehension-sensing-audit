"""CHI 2027 Phase-1 REPRODUCTION GATE.

Must pass before any new experiment (root-cause before proceeding).

Part A (strict, deterministic): load the 54 frozen per-fold checkpoints from
result/v5_corrected/, run the paper's unified deterministic inference (z = posterior
mean, implemented by patching reparameterize -> mu), evaluate QA AUC + workload r
under both / eeg_only / gaze_only, and diff against the frozen unified_eval.json
(the authoritative source of manuscript Tables 1 & 3).

Part B (sklearn): rerun LR / GB (+ EEG-only variants) with the identical protocol
from rerun_v5_corrected.py and diff against v5_corrected_results.json.

Output: result/chi2027/repro_gate/gate_report.json + PASS/FAIL per line.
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
sys.path.insert(0, f'{REPO_ROOT}/src')
sys.path.insert(0, f'{SCRIPTS_ROOT}')

import json
import numpy as np
import torch
from pathlib import Path
from scipy.stats import pearsonr
from sklearn.metrics import roc_auc_score
from torch.utils.data import DataLoader

from neurobelief.data.zuco_loader import load_all_subjects, ZuCoDataset
from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline

DATA_DIR = Path(f"{DATA_ROOT}/raw/zuco_raw/NR")
ANSWER_DIR = Path(f"{DATA_ROOT}/raw/zuco_raw/answers")
GAZE_FEAT_DIR = f"{DATA_ROOT}/raw/zuco_data/features/features"
V5 = Path(f"{RESULTS_ROOT}/v5_corrected")
OUT = Path(f"{RESULTS_ROOT}/repro_gate")
OUT.mkdir(parents=True, exist_ok=True)

AUC_ATOL = 5e-4   # deterministic path: expect exact-to-float; flag anything above
EEG_DIM, GAZE_DIM = 315, 9


def deterministic(model):
    """Paper protocol: replace z ~ q(z|x) with z = mu at inference."""
    if hasattr(model, 'reparameterize'):
        model.reparameterize = lambda mu, logvar: mu
    return model


def eval_fold(model, loader, dev, condition):
    logits, labels, wl_preds, wl_true = [], [], [], []
    with torch.no_grad():
        for batch in loader:
            eeg = batch['eeg_features'].to(dev)
            gaze = batch['gaze_features'].to(dev)
            ga = batch['gaze_available'].to(dev)
            bs = eeg.shape[0]
            if condition == 'both':
                em = torch.ones(bs, 1, device=dev, dtype=torch.bool)
                gm = ga.unsqueeze(-1)
            elif condition == 'eeg_only':
                em = torch.ones(bs, 1, device=dev, dtype=torch.bool)
                gm = torch.zeros(bs, 1, device=dev, dtype=torch.bool)
            else:  # gaze_only
                em = torch.zeros(bs, 1, device=dev, dtype=torch.bool)
                gm = ga.unsqueeze(-1)
            out = model.forward_sentence(eeg, gaze, em, gm)
            logits.append(out['qa_logit'].cpu())
            labels.append(batch['qa_correct'])
            wl = out['cognitive_preds'][0] if isinstance(out.get('cognitive_preds'), list) \
                else out.get('workload_pred')
            wl_preds.append(wl.cpu())
            wl_true.append(batch['workload_mean'])
    logits = torch.cat(logits); labels = torch.cat(labels)
    wl_preds = torch.cat(wl_preds); wl_true = torch.cat(wl_true)
    valid = labels >= 0
    auc = 0.5
    if valid.sum() >= 3 and len(set(labels[valid].tolist())) > 1:
        auc = float(roc_auc_score(labels[valid].numpy(),
                                  torch.sigmoid(logits[valid]).numpy()))
    r = 0.0
    if wl_preds.std() > 1e-8:
        r = float(pearsonr(wl_preds.numpy(), wl_true.numpy())[0])
    return auc, r


def main():
    dev = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
    print("Loading ZuCo (raw mats + answers + gaze features)...", flush=True)
    all_data = load_all_subjects(DATA_DIR, ANSWER_DIR, task="NR")
    all_sentences = [s for sents in all_data.values() for s in sents]
    subjects = sorted(all_data.keys())
    print(f"{len(subjects)} subjects, {len(all_sentences)} sentences", flush=True)

    # cache parsed sentences so later experiment scripts skip the h5 parse.
    # raw_eeg (500 Hz stream, ~1 MB/sentence) is NOT consumed by any model here
    # (they use band-power means) — strip it so the cache stays ~MBs, not GBs.
    import pickle
    for s in all_sentences:
        s.raw_eeg = None
    cache = Path(f"{DATA_ROOT}/processed/sentences_cache.pkl")
    cache.parent.mkdir(parents=True, exist_ok=True)
    with open(cache, 'wb') as f:
        pickle.dump(all_sentences, f)
    print(f"cached parsed sentences (raw_eeg stripped) -> {cache}", flush=True)

    ref_unified = json.load(open(V5 / "unified_eval.json"))
    ref_v5 = json.load(open(V5 / "v5_corrected_results.json"))
    report = {"n_subjects": len(subjects), "n_sentences": len(all_sentences),
              "checks": [], "part_a": {}, "part_b": {}}

    def check(name, got, want, atol):
        ok = abs(got - want) <= atol
        report["checks"].append({"name": name, "got": round(got, 6),
                                 "want": round(want, 6), "pass": bool(ok)})
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: got {got:.4f} want {want:.4f}",
              flush=True)
        return ok

    # -------- sanity: dataset counts --------
    ds_full = ZuCoDataset(all_sentences, gaze_feat_dir=GAZE_FEAT_DIR)
    n_qa = sum(1 for i in range(len(ds_full)) if ds_full[i]['qa_correct'].item() >= 0)
    n_gaze = sum(1 for i in range(len(ds_full))
                 if ds_full[i]['gaze_available'].item() > 0)
    report["n_qa_labeled"] = n_qa
    report["gaze_match_rate"] = round(n_gaze / len(ds_full), 4)
    print(f"QA-labeled: {n_qa} (paper: ~720); gaze match {n_gaze/len(ds_full):.3f} "
          f"(paper: 0.868)", flush=True)

    # -------- Part A: frozen checkpoints + deterministic eval --------
    model_specs = {
        'neurobelief_tempered': (NeuroBelief, {}),
        'neurobelief_vanilla': (NeuroBelief, {'vanilla': True}),
        'masked_mlp': (MaskedMLPBaseline, {}),
    }
    for name, (cls, flags) in model_specs.items():
        conds = {'both': [], 'eeg_only': [], 'gaze_only': []}
        wl = {'both': [], 'eeg_only': [], 'gaze_only': []}
        for subj in subjects:
            ckpt = V5 / name / f"model_{subj}.pt"
            if not ckpt.exists():
                print(f"MISSING checkpoint {ckpt}", flush=True)
                continue
            model = cls(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM, latent_dim=64)
            if flags.get('vanilla'):
                with torch.no_grad():
                    model.poe.beta_logits.fill_(10.0)
            model.load_state_dict(torch.load(ckpt, map_location=dev,
                                             weights_only=True))
            model = deterministic(model.to(dev).eval())
            test_ds = ZuCoDataset(all_sentences, include_subjects=[subj],
                                  gaze_feat_dir=GAZE_FEAT_DIR)
            loader = DataLoader(test_ds, batch_size=64, num_workers=0)
            for c in conds:
                auc, r = eval_fold(model, loader, dev, c)
                conds[c].append(auc); wl[c].append(r)
        report["part_a"][name] = {
            c: {"auc_mean": float(np.mean(conds[c])),
                "auc_per_fold": conds[c],
                "wl_mean": float(np.mean(wl[c]))} for c in conds}
        for c in conds:
            check(f"A:{name}/{c}/auc", float(np.mean(conds[c])),
                  ref_unified[name][c]['mean'], AUC_ATOL)
            check(f"A:{name}/{c}/wl_r", float(np.mean(wl[c])),
                  ref_unified[name][c]['wl_mean'], 5e-3)

    # -------- Part B: sklearn rerun --------
    from rerun_v5_corrected import run_sklearn_loso
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import GradientBoostingClassifier
    for key, label, mk, use_gaze in [
        ('logreg', 'LR', lambda: LogisticRegression(max_iter=1000, C=1.0), True),
        ('gradient_boosting', 'GB',
         lambda: GradientBoostingClassifier(n_estimators=100, max_depth=3,
                                            random_state=42), True),
        ('logreg_eeg_only', 'LR-eeg',
         lambda: LogisticRegression(max_iter=1000, C=1.0), False),
        ('gb_eeg_only', 'GB-eeg',
         lambda: GradientBoostingClassifier(n_estimators=100, max_depth=3,
                                            random_state=42), False),
    ]:
        res = run_sklearn_loso(all_sentences, label, mk, use_gaze=use_gaze)
        report["part_b"][key] = res
        check(f"B:{key}/auc", res['qa_auc_mean'],
              ref_v5[key]['qa_auc_mean'], 2e-3)

    n_fail = sum(1 for c in report["checks"] if not c["pass"])
    report["gate"] = "PASS" if n_fail == 0 else f"FAIL ({n_fail} checks)"
    json.dump(report, open(OUT / "gate_report.json", 'w'), indent=2)
    print(f"\n=== GATE: {report['gate']} === -> {OUT/'gate_report.json'}", flush=True)


if __name__ == "__main__":
    main()
