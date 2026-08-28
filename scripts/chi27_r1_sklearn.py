"""R1a: sklearn baselines on CORRECTED labels (P0 fix).

LR/GB x {eeg+gaze, eeg-only, gaze-only}, 18-fold LOSO, per-fold AUCs,
one-sample Wilcoxon vs chance (Holm within this 6-model family).
Output: result/chi2027/r1/sklearn.json
"""
import json
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

from chi27_common import (CorrectedZuCoDataset, load_sentences, sklearn_loso,
                          feat_eeg_gaze, feat_eeg, feat_gaze, RESULT_ROOT)

OUT = RESULT_ROOT / "r1"
OUT.mkdir(parents=True, exist_ok=True)


def holm(pd_):
    ks = sorted(pd_, key=lambda k: pd_[k])
    m, prev, out = len(ks), 0.0, {}
    for i, k in enumerate(ks):
        adj = min(1.0, (m - i) * pd_[k])
        prev = max(prev, adj)
        out[k] = prev
    return out


def main():
    sents = load_sentences()
    res = {}
    for name, feat, mk in [
        ('lr_both', feat_eeg_gaze, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        ('gb_both', feat_eeg_gaze, lambda: GradientBoostingClassifier(
            n_estimators=100, max_depth=3, random_state=42)),
        ('lr_eeg', feat_eeg, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        ('gb_eeg', feat_eeg, lambda: GradientBoostingClassifier(
            n_estimators=100, max_depth=3, random_state=42)),
        ('lr_gaze', feat_gaze, lambda: LogisticRegression(max_iter=1000, C=1.0)),
        ('gb_gaze', feat_gaze, lambda: GradientBoostingClassifier(
            n_estimators=100, max_depth=3, random_state=42)),
    ]:
        r = sklearn_loso(sents, mk, feat, dataset_cls=CorrectedZuCoDataset)
        try:
            r['p_vs_chance_raw'] = float(
                wilcoxon(np.array(r['per_fold_qa_auc']) - 0.5)[1])
        except ValueError:
            r['p_vs_chance_raw'] = 1.0
        res[name] = r
        print(f"{name}: {r['qa_auc_mean']:.4f} ± {r['qa_auc_std']:.4f} "
              f"p_raw={r['p_vs_chance_raw']:.4f}", flush=True)
    hp = holm({k: v['p_vs_chance_raw'] for k, v in res.items()})
    for k in res:
        res[k]['p_vs_chance_holm'] = hp[k]
    # label sanity block
    ds = CorrectedZuCoDataset(sents, gaze_feat_dir=None)
    labs = [ds[i]['qa_correct'].item() for i in range(len(ds))]
    n_pos = sum(1 for v in labs if v == 1)
    n_lab = sum(1 for v in labs if v >= 0)
    res['_labels'] = {'n_labeled': n_lab, 'pos_rate': round(n_pos / n_lab, 4)}
    print(f"labels: {n_lab} (pos rate {n_pos/n_lab:.3f} — expect ~.864)",
          flush=True)
    json.dump(res, open(OUT / "sklearn.json", 'w'), indent=2)
    print(f"-> {OUT/'sklearn.json'}", flush=True)


if __name__ == '__main__':
    main()
