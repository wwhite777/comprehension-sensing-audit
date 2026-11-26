"""N6: β + KL/active-dims diagnostics on CORRECTED-ERA checkpoints
(results/r1/neural/<config>_seed<seed>/model_*.pt — 5 seeds × 18 folds
per config; VAE configs only, Masked MLP has no PoE).

β is read from state dicts (no data). KL/active-dims use a forward pass over
each held-out fold with corrected labels irrelevant (posterior stats are
label-free). Output: results/diagnostics_corrected/diagnostics.json
"""

# --- repository-relative paths -------------------------------------------
# Override either with an environment variable, e.g.
#   REPO_ROOT=/path/to/repo DATA_ROOT=/mnt/corpora python scripts/<this>.py
import os as _os
from pathlib import Path as _Path

REPO_ROOT = _os.environ.get("REPO_ROOT", str(_Path(__file__).resolve().parents[1]))
DATA_ROOT = _os.environ.get("DATA_ROOT", f"{REPO_ROOT}/data")
RESULTS_ROOT = _os.environ.get("RESULTS_ROOT", f"{REPO_ROOT}/results")
FIGURES_ROOT = f"{REPO_ROOT}/figures"
SCRIPTS_ROOT = f"{REPO_ROOT}/scripts"
# -------------------------------------------------------------------------

import json
import sys
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader

sys.path.insert(0, f'{REPO_ROOT}/src')
sys.path.insert(0, f'{SCRIPTS_ROOT}')

from neurobelief.models.neurobelief import NeuroBelief
from audit_common import (load_sentences, GAZE_FEAT_DIR, RESULT_ROOT)

D = RESULT_ROOT / "r1/neural"
OUT = RESULT_ROOT / "diagnostics_corrected"
OUT.mkdir(parents=True, exist_ok=True)
SEEDS = [42, 123, 7, 2026, 31415]
VAE_CONFIGS = ['tempered', 'vanilla', 'tempered_kl0', 'vanilla_kl0',
               'tempered_kl01', 'tempered_klanneal']
EEG_DIM, GAZE_DIM = 315, 9


def kl_per_dim(qmu, qlv, pmu, plv):
    return 0.5 * (plv - qlv + (qlv.exp() + (qmu - pmu) ** 2) / plv.exp() - 1)


def main():
    sents = load_sentences()
    subjects = sorted(set(s.subject_id for s in sents))
    from neurobelief.data.zuco_loader import ZuCoDataset
    loaders = {}
    for subj in subjects:
        te = ZuCoDataset(sents, include_subjects=[subj],
                         gaze_feat_dir=GAZE_FEAT_DIR)
        loaders[subj] = DataLoader(te, batch_size=256, num_workers=0)

    res = {}
    for cfg in VAE_CONFIGS:
        betas, actives, kls, pvars = [], [], [], []
        n_ck = 0
        for seed in SEEDS:
            d = D / f"{cfg}_seed{seed}"
            for subj in subjects:
                ck = d / f"model_{subj}.pt"
                if not ck.exists():
                    continue
                model = NeuroBelief(eeg_input_dim=EEG_DIM,
                                    gaze_input_dim=GAZE_DIM, latent_dim=64)
                model.load_state_dict(torch.load(ck, map_location='cpu',
                                                 weights_only=True))
                model.eval()
                betas.append([float(b) for b in model.poe.betas.detach()])
                fold_kl, fold_var = [], []
                with torch.no_grad():
                    for batch in loaders[subj]:
                        bs = batch['eeg_features'].shape[0]
                        em = torch.ones(bs, 1, dtype=torch.bool)
                        gm = batch['gaze_available'].unsqueeze(-1)
                        eeg_emb = model.eeg_encoder(batch['eeg_features'])
                        gaze_emb = model.gaze_encoder(batch['gaze_features'])
                        prior = model.prior_net(
                            torch.zeros(bs, model.latent_dim))
                        pmu, plv = prior.chunk(2, dim=-1)
                        (emu, elv), (gmu, glv) = model.get_expert_params(
                            eeg_emb, gaze_emb)
                        qmu, qlv = model.poe(pmu, plv, [emu, gmu],
                                             [elv, glv], [em, gm])
                        fold_kl.append(kl_per_dim(qmu, qlv, pmu, plv))
                        fold_var.append(qlv.exp())
                kd = torch.cat(fold_kl).mean(0)
                actives.append(int((kd > 0.01).sum()))
                kls.append(float(kd.mean()))
                pvars.append(float(torch.cat(fold_var).mean()))
                n_ck += 1
        res[cfg] = {
            'n_checkpoints': n_ck,
            'beta_E_range': [float(np.min([b[0] for b in betas])),
                             float(np.max([b[0] for b in betas]))],
            'beta_G_range': [float(np.min([b[1] for b in betas])),
                             float(np.max([b[1] for b in betas]))],
            'beta_mean': [float(np.mean([b[0] for b in betas])),
                          float(np.mean([b[1] for b in betas]))],
            'active_dims_mean': float(np.mean(actives)),
            'active_dims_range': [int(np.min(actives)), int(np.max(actives))],
            'kl_per_dim_mean': float(np.mean(kls)),
            'posterior_var_mean': float(np.mean(pvars)),
        }
        print(f"{cfg}: n={n_ck} betaE[{res[cfg]['beta_E_range'][0]:.3f},"
              f"{res[cfg]['beta_E_range'][1]:.3f}] "
              f"active {res[cfg]['active_dims_mean']:.1f} "
              f"({res[cfg]['active_dims_range']}) "
              f"var {res[cfg]['posterior_var_mean']:.2f}", flush=True)
    # cross-config summaries for the appendix sentence
    all_bmeans = [v for c in res.values() for v in c['beta_mean']
                  if 'kl' not in ''] # placeholder no-op
    tempered_family = [c for c in VAE_CONFIGS if c.startswith('tempered')]
    tb = [res[c]['beta_mean'] for c in tempered_family]
    res['_summary'] = {
        'tempered_family_beta_min': float(np.min(tb)),
        'tempered_family_beta_max': float(np.max(tb)),
        'active_dims_config_means': {c: res[c]['active_dims_mean']
                                     for c in VAE_CONFIGS},
    }
    json.dump(res, open(OUT / "diagnostics.json", 'w'), indent=1)
    print(f"-> {OUT/'diagnostics.json'}", flush=True)


if __name__ == '__main__':
    main()
