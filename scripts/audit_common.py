"""Shared helpers for the target venue experiment scripts (E1–E7).

Every experiment script loads the sentence cache written by audit_repro_gate.py
(single h5 parse), uses the same LOSO protocol as rerun_v5_corrected.py, and
writes one json result file under result/audit/<exp>/.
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

import pickle
import numpy as np
import torch
from pathlib import Path
from sklearn.metrics import roc_auc_score, accuracy_score
from sklearn.preprocessing import StandardScaler

from neurobelief.data.zuco_loader import ZuCoDataset

CACHE = Path(f"{DATA_ROOT}/processed/sentences_cache.pkl")
GAZE_FEAT_DIR = f"{DATA_ROOT}/raw/zuco_data/features/features"
RESULT_ROOT = Path(f"{RESULTS_ROOT}")

# EEG feature layout (zuco_loader.ZuCoDataset.__getitem__):
#   [0:105]   theta band mean per channel
#   [105:210] alpha band mean per channel
#   [210:315] theta/alpha ratio per channel  <- defines the workload target
RATIO_SLICE = slice(210, 315)
NO_RATIO_DIM = 210


def load_sentences():
    if not CACHE.exists():
        raise FileNotFoundError(
            f"{CACHE} missing — run audit_repro_gate.py first (gate before experiments)")
    with open(CACHE, 'rb') as f:
        return pickle.load(f)


# ---------------------------------------------------------------- P0 fix ----
CORRECTED = Path(f"{RESULTS_ROOT}/labels_corrected/"
                 "corrected_labels.json")


def load_corrected_labels():
    """{(subject, sentence_idx): 0|1} — Table-1-gated labels (2026-08-22)."""
    import json
    d = json.load(open(CORRECTED))
    return {(s, int(gi)): int(v)
            for s, m in d['labels'].items() for gi, v in m.items()}


class CorrectedZuCoDataset(ZuCoDataset):
    """ZuCoDataset with the P0-corrected QA labels.

    The cached ZuCoSentence.qa_correct fields are INVALID (wrong columns +
    wrong attachment); this subclass overrides the label lookup only —
    features and protocol are unchanged. Always use this class for any
    QA-dependent analysis after 2026-08-22.
    """
    _LB = None

    @classmethod
    def _labels(cls):
        if cls._LB is None:
            cls._LB = load_corrected_labels()
        return cls._LB

    def __getitem__(self, idx):
        item = super().__getitem__(idx)
        s = self.sentences[idx]
        v = self._labels().get((s.subject_id, s.sentence_idx))
        item['qa_correct'] = torch.tensor(
            float(v) if v is not None else -1.0, dtype=torch.float32)
        return item

    def get_loso_splits(self):
        for held_out in self.get_subject_ids():
            train = type(self)(self.sentences, exclude_subjects=[held_out],
                               gaze_feat_dir=self.gaze_feat_dir)
            test = type(self)(self.sentences, include_subjects=[held_out],
                              gaze_feat_dir=self.gaze_feat_dir)
            yield train, test, held_out


class NoRatioDataset(ZuCoDataset):
    """E1: identical to ZuCoDataset but drops the 105 theta/alpha-ratio input dims.

    The workload TARGET (workload_mean) is unchanged — the point is that the
    input no longer contains the feature that defines the target.
    """

    def __getitem__(self, idx):
        item = super().__getitem__(idx)
        item['eeg_features'] = item['eeg_features'][:NO_RATIO_DIM].clone()
        return item

    def get_loso_splits(self):
        # Parent hard-codes ZuCoDataset(...) so a subclass silently reverts to
        # 315-dim at split time (same bug family as the original gaze_feat_dir
        # propagation bug). Rebuild splits with type(self).
        for held_out in self.get_subject_ids():
            train = type(self)(self.sentences, exclude_subjects=[held_out],
                               gaze_feat_dir=self.gaze_feat_dir)
            test = type(self)(self.sentences, include_subjects=[held_out],
                              gaze_feat_dir=self.gaze_feat_dir)
            yield train, test, held_out


# L3 channel-disjoint split: input channels 0..52, target channels 53..104.
IN_CH = slice(0, 53)
TGT_CH = slice(53, 105)
L3_DIM = 53 * 3  # theta, alpha, ratio of the 53 input channels = 159


class ChannelDisjointDataset(ZuCoDataset):
    """L3: input features from channels 0-52 only; workload target recomputed
    as the mean theta/alpha ratio over channels 53-104 only.

    Tests physiological cross-channel generalization with zero feature overlap
    with the target's channels (removes direct AND functional leakage)."""

    def __getitem__(self, idx):
        item = super().__getitem__(idx)
        eeg = item['eeg_features']  # (315,) = [theta 105 | alpha 105 | ratio 105]
        theta, alpha, ratio = eeg[0:105], eeg[105:210], eeg[210:315]
        item['eeg_features'] = torch.cat(
            [theta[IN_CH], alpha[IN_CH], ratio[IN_CH]]).clone()  # (159,)
        item['workload_mean'] = ratio[TGT_CH].mean().clone()
        return item

    def get_loso_splits(self):
        for held_out in self.get_subject_ids():
            train = type(self)(self.sentences, exclude_subjects=[held_out],
                               gaze_feat_dir=self.gaze_feat_dir)
            test = type(self)(self.sentences, include_subjects=[held_out],
                              gaze_feat_dir=self.gaze_feat_dir)
            yield train, test, held_out


def sklearn_loso(all_sentences, make_model, feature_fn, dataset_cls=ZuCoDataset):
    """LOSO for sklearn models; feature_fn(item) -> 1-D np feature vector.

    Protocol identical to rerun_v5_corrected.run_sklearn_loso (min-label guards,
    per-fold StandardScaler, AUC on predict_proba).
    """
    ds = dataset_cls(all_sentences, gaze_feat_dir=GAZE_FEAT_DIR)
    subjects = sorted(set(s.subject_id for s in all_sentences))
    fold_aucs, fold_accs, per_subj = [], [], {}
    for held_out in subjects:
        tr = dataset_cls(all_sentences, exclude_subjects=[held_out],
                         gaze_feat_dir=GAZE_FEAT_DIR)
        te = dataset_cls(all_sentences, include_subjects=[held_out],
                         gaze_feat_dir=GAZE_FEAT_DIR)
        Xtr = np.array([feature_fn(tr[i]) for i in range(len(tr))])
        Xte = np.array([feature_fn(te[i]) for i in range(len(te))])
        ytr = np.array([tr[i]['qa_correct'].item() for i in range(len(tr))])
        yte = np.array([te[i]['qa_correct'].item() for i in range(len(te))])
        vtr, vte = ytr >= 0, yte >= 0
        if vtr.sum() < 10 or vte.sum() < 3:
            fold_aucs.append(0.5); fold_accs.append(0.5)
            per_subj[held_out] = 0.5
            continue
        scaler = StandardScaler().fit(Xtr[vtr])
        clf = make_model()
        clf.fit(scaler.transform(Xtr[vtr]), ytr[vtr].astype(int))
        probs = clf.predict_proba(scaler.transform(Xte[vte]))[:, 1]
        preds = clf.predict(scaler.transform(Xte[vte]))
        try:
            auc = float(roc_auc_score(yte[vte].astype(int), probs))
        except ValueError:
            auc = 0.5
        fold_aucs.append(auc)
        fold_accs.append(float(accuracy_score(yte[vte].astype(int), preds)))
        per_subj[held_out] = auc
    return {
        'qa_auc_mean': float(np.mean(fold_aucs)),
        'qa_auc_std': float(np.std(fold_aucs)),
        'qa_acc_mean': float(np.mean(fold_accs)),
        'per_fold_qa_auc': fold_aucs,
        'per_subject': per_subj,
        'n_folds': len(fold_aucs),
    }


def deterministic(model):
    """Paper's unified inference: replace z ~ q(z|x) with z = mu."""
    if hasattr(model, 'reparameterize'):
        model.reparameterize = lambda mu, logvar: mu
    return model


def eval_fold_unified(model, loader, dev, condition):
    """Deterministic eval of one fold under both / eeg_only / gaze_only.

    Returns (qa_auc, workload_pearson_r). Mirrors the protocol behind
    result/v5_corrected/unified_eval.json.
    """
    from scipy.stats import pearsonr
    from sklearn.metrics import roc_auc_score as _auc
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
            else:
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
        auc = float(_auc(labels[valid].numpy(), torch.sigmoid(logits[valid]).numpy()))
    # degenerate folds (constant preds OR constant targets, e.g. gaze_only for
    # zero-gaze subjects) -> r = 0.0; also nan-guard pearson itself. Verified
    # 2026-08-18: affects only cells never reported in the manuscript.
    r = 0.0
    if wl_preds.std() > 1e-8 and wl_true.std() > 1e-8:
        r = float(pearsonr(wl_preds.numpy(), wl_true.numpy())[0])
        if not np.isfinite(r):
            r = 0.0
    return auc, r


def feat_eeg_gaze(item):
    return torch.cat([item['eeg_features'], item['gaze_features']]).numpy()


def feat_eeg(item):
    return item['eeg_features'].numpy()


def feat_gaze(item):
    return item['gaze_features'].numpy()


def paired_wilcoxon_holm(named_fold_lists, reference_key):
    """Paired Wilcoxon of every model vs reference; Holm-corrected p-values."""
    from scipy.stats import wilcoxon
    ref = np.array(named_fold_lists[reference_key])
    raw = {}
    for k, v in named_fold_lists.items():
        if k == reference_key:
            continue
        arr = np.array(v)
        try:
            stat, p = wilcoxon(arr, ref)
        except ValueError:
            p = 1.0
        d = float((arr - ref).mean() / ((arr - ref).std() + 1e-12))
        raw[k] = {'delta': float((arr - ref).mean()), 'p_raw': float(p), 'cohens_d': d}
    ks = sorted(raw, key=lambda k: raw[k]['p_raw'])
    m = len(ks)
    prev = 0.0
    for i, k in enumerate(ks):
        adj = min(1.0, (m - i) * raw[k]['p_raw'])
        prev = max(prev, adj)
        raw[k]['p_holm'] = prev
    return raw
