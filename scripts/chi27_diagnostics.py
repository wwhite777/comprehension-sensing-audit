"""N-DIAG: post-hoc mechanism diagnostics on frozen + tonight's checkpoints.

Per model/variant, averaged over the 18 fold checkpoints on held-out data:
  - learned per-modality temperatures beta_E, beta_G (tempered only)
  - mean KL per latent dim vs the learned prior (deterministic posterior)
  - active latent dims (KL_d > 0.01 nat threshold, standard usage)
  - mean posterior variance
Gradient-share breakdown is NOT computed post-hoc (would require retraining
instrumentation) — stated as scope limit; nothing retro-fabricated.
Output: result/chi2027/diagnostics/diagnostics.json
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
from torch.utils.data import DataLoader

from neurobelief.data.zuco_loader import ZuCoDataset
from neurobelief.models.neurobelief import NeuroBelief
from chi27_common import load_sentences, GAZE_FEAT_DIR, RESULT_ROOT

V5 = Path(f"{RESULTS_ROOT}/v5_corrected")
E4 = RESULT_ROOT / "e4_kl_ladder"
OUT = RESULT_ROOT / "diagnostics"
OUT.mkdir(parents=True, exist_ok=True)
EEG_DIM, GAZE_DIM = 315, 9

VARIANTS = {
    'tempered_kl1': (V5 / 'neurobelief_tempered', False),
    'vanilla_kl1': (V5 / 'neurobelief_vanilla', True),
    'tempered_kl0': (E4 / 'kl0', False),
    'tempered_kl01': (E4 / 'kl01', False),
    'tempered_klanneal': (E4 / 'klanneal', False),
}


def kl_per_dim(post_mu, post_logvar, prior_mu, prior_logvar):
    return 0.5 * (prior_logvar - post_logvar
                  + (post_logvar.exp() + (post_mu - prior_mu) ** 2)
                  / prior_logvar.exp() - 1)


def main():
    sents = load_sentences()
    subjects = sorted(set(s.subject_id for s in sents))
    dev = torch.device('cpu')
    res = {}
    for name, (ckpt_dir, vanilla) in VARIANTS.items():
        if not ckpt_dir.exists():
            print(f"skip {name} (no dir)", flush=True)
            continue
        betas, kls, actives, pvars = [], [], [], []
        for subj in subjects:
            ck = ckpt_dir / f"model_{subj}.pt"
            if not ck.exists():
                continue
            model = NeuroBelief(eeg_input_dim=EEG_DIM, gaze_input_dim=GAZE_DIM,
                                latent_dim=64)
            if vanilla:
                with torch.no_grad():
                    model.poe.beta_logits.fill_(10.0)
            model.load_state_dict(torch.load(ck, map_location=dev,
                                             weights_only=True))
            model.eval()
            betas.append([float(b) for b in model.poe.betas.detach()])
            te = ZuCoDataset(sents, include_subjects=[subj],
                             gaze_feat_dir=GAZE_FEAT_DIR)
            loader = DataLoader(te, batch_size=128, num_workers=0)
            fold_kl, fold_var = [], []
            with torch.no_grad():
                for batch in loader:
                    bs = batch['eeg_features'].shape[0]
                    em = torch.ones(bs, 1, dtype=torch.bool)
                    gm = batch['gaze_available'].unsqueeze(-1)
                    eeg_emb = model.eeg_encoder(batch['eeg_features'])
                    gaze_emb = model.gaze_encoder(batch['gaze_features'])
                    prior = model.prior_net(torch.zeros(bs, model.latent_dim))
                    pmu, plv = prior.chunk(2, dim=-1)
                    (emu, elv), (gmu, glv) = model.get_expert_params(eeg_emb,
                                                                     gaze_emb)
                    qmu, qlv = model.poe(pmu, plv, [emu, gmu], [elv, glv],
                                         [em, gm])
                    fold_kl.append(kl_per_dim(qmu, qlv, pmu, plv))
                    fold_var.append(qlv.exp())
            kd = torch.cat(fold_kl).mean(0)  # (64,)
            kls.append(kd.numpy())
            actives.append(int((kd > 0.01).sum()))
            pvars.append(float(torch.cat(fold_var).mean()))
        kls = np.stack(kls)
        res[name] = {
            'beta_E_mean': float(np.mean([b[0] for b in betas])),
            'beta_G_mean': float(np.mean([b[1] for b in betas])),
            'kl_per_dim_mean': float(kls.mean()),
            'active_dims_mean': float(np.mean(actives)),
            'active_dims_range': [int(np.min(actives)), int(np.max(actives))],
            'posterior_var_mean': float(np.mean(pvars)),
            'n_checkpoints': len(actives),
        }
        print(f"{name}: beta=({res[name]['beta_E_mean']:.3f},"
              f"{res[name]['beta_G_mean']:.3f}) active {res[name]['active_dims_mean']:.1f}/64 "
              f"KL/dim {res[name]['kl_per_dim_mean']:.4f} "
              f"var {res[name]['posterior_var_mean']:.3f}", flush=True)
    json.dump(res, open(OUT / "diagnostics.json", 'w'), indent=2)
    print(f"-> {OUT/'diagnostics.json'}", flush=True)


if __name__ == "__main__":
    main()
