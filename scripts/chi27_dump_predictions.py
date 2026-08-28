"""N-DUMP: per-sentence predicted probabilities for all main models.

Sources:
  - neural (tempered / vanilla / masked_mlp): frozen v5 checkpoints,
    deterministic inference, 'both' condition
  - logreg / gradient_boosting: refit per LOSO fold with the exact frozen
    protocol (validated by the reproduction gate)
Output: result/chi2027/predictions/predictions.csv with columns
  subject, sentence_idx, label, prob_<model>...
Feeds N-CAL (PR-AUC/Brier/calibration), N-BURD (intervention budgets), N-POW.
CPU-friendly; run any time.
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

import csv
import numpy as np
import torch
from pathlib import Path
from torch.utils.data import DataLoader
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler

from neurobelief.data.zuco_loader import ZuCoDataset
from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline
from chi27_common import load_sentences, GAZE_FEAT_DIR, RESULT_ROOT, deterministic

V5 = Path(f"{RESULTS_ROOT}/v5_corrected")
OUT = RESULT_ROOT / "predictions"
OUT.mkdir(parents=True, exist_ok=True)
EEG_DIM, GAZE_DIM = 315, 9

NEURAL = {
    'tempered': ('neurobelief_tempered', NeuroBelief, False),
    'vanilla': ('neurobelief_vanilla', NeuroBelief, True),
    'masked_mlp': ('masked_mlp', MaskedMLPBaseline, False),
}


def neural_probs(sents, subjects):
    dev = torch.device('cpu')
    rows = {}  # (subj, sent_idx) -> {model: prob}
    for mname, (dirname, cls, vanilla) in NEURAL.items():
        for subj in subjects:
            model = cls(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM,
                        latent_dim=64)
            if vanilla:
                with torch.no_grad():
                    model.poe.beta_logits.fill_(10.0)
            model.load_state_dict(torch.load(V5 / dirname / f"model_{subj}.pt",
                                             map_location=dev, weights_only=True))
            model = deterministic(model.eval())
            te = ZuCoDataset(sents, include_subjects=[subj],
                             gaze_feat_dir=GAZE_FEAT_DIR)
            loader = DataLoader(te, batch_size=64, num_workers=0)
            i = 0
            with torch.no_grad():
                for batch in loader:
                    bs = batch['eeg_features'].shape[0]
                    em = torch.ones(bs, 1, dtype=torch.bool)
                    gm = batch['gaze_available'].unsqueeze(-1)
                    out = model.forward_sentence(batch['eeg_features'],
                                                 batch['gaze_features'], em, gm)
                    probs = torch.sigmoid(out['qa_logit']).numpy()
                    labels = batch['qa_correct'].numpy()
                    for b in range(bs):
                        sent = te.sentences[i + b]
                        key = (subj, sent.sentence_idx)
                        rows.setdefault(key, {'label': float(labels[b])})
                        rows[key][mname] = float(probs[b])
                    i += bs
        print(f"neural {mname} done", flush=True)
    return rows


def sklearn_probs(sents, subjects, rows):
    for mname, mk in [
        ('logreg', lambda: LogisticRegression(max_iter=1000, C=1.0)),
        ('gb', lambda: GradientBoostingClassifier(n_estimators=100, max_depth=3,
                                                  random_state=42)),
        ('logreg_gaze', lambda: LogisticRegression(max_iter=1000, C=1.0)),
    ]:
        gaze_only = mname.endswith('_gaze')
        for subj in subjects:
            tr = ZuCoDataset(sents, exclude_subjects=[subj],
                             gaze_feat_dir=GAZE_FEAT_DIR)
            te = ZuCoDataset(sents, include_subjects=[subj],
                             gaze_feat_dir=GAZE_FEAT_DIR)

            def feats(ds, i):
                it = ds[i]
                if gaze_only:
                    return it['gaze_features'].numpy()
                return torch.cat([it['eeg_features'],
                                  it['gaze_features']]).numpy()

            Xtr = np.array([feats(tr, i) for i in range(len(tr))])
            ytr = np.array([tr[i]['qa_correct'].item() for i in range(len(tr))])
            Xte = np.array([feats(te, i) for i in range(len(te))])
            vtr = ytr >= 0
            if vtr.sum() < 10:
                continue
            scaler = StandardScaler().fit(Xtr[vtr])
            clf = mk()
            clf.fit(scaler.transform(Xtr[vtr]), ytr[vtr].astype(int))
            probs = clf.predict_proba(scaler.transform(Xte))[:, 1]
            for i in range(len(te)):
                key = (subj, te.sentences[i].sentence_idx)
                if key in rows:
                    rows[key][mname] = float(probs[i])
        print(f"sklearn {mname} done", flush=True)
    return rows


def main():
    sents = load_sentences()
    subjects = sorted(set(s.subject_id for s in sents))
    rows = neural_probs(sents, subjects)
    rows = sklearn_probs(sents, subjects, rows)
    models = ['tempered', 'vanilla', 'masked_mlp', 'logreg', 'gb', 'logreg_gaze']
    with open(OUT / "predictions.csv", 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['subject', 'sentence_idx', 'label'] + [f'prob_{m}' for m in models])
        for (subj, sidx), d in sorted(rows.items()):
            w.writerow([subj, sidx, d['label']] +
                       [d.get(m, '') for m in models])
    n_lab = sum(1 for d in rows.values() if d['label'] >= 0)
    print(f"{len(rows)} sentences ({n_lab} labeled) -> {OUT/'predictions.csv'}",
          flush=True)


if __name__ == "__main__":
    main()
