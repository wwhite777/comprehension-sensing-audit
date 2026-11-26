"""N-E7a: assemble ROAMM page-level features from synced pickles.

RUN IN the ROAMM venv (py3.12 + pandas 3 — the pickles require it).

Per page (44 subj x 5 runs x 10 pages ~ 2,200):
  EEG:  per-channel theta (4-8 Hz) and alpha (8-12 Hz) band power via Welch
        over the page's 256 Hz window (64 ch x 2 = 128 dims) + global means
        (mean_theta, mean_alpha, theta_alpha_ratio) for the compact variant
        and the leakage companion.
  Gaze: n_fix, mean_fix_dur, mean_pupil, n_sacc, mean_sacc_amp,
        mean_sacc_vpeak, n_blink, page_dur, fix_per_sec  (9 dims).
  Label: is_correct[page] from reading_metadata.csv (page i <-> question i,
        the dataset's one-question-per-page design). SANITY: recomputed
        per-run accuracy must equal the metadata's story_accuracy column.

Resumable: skips (sub, run) already in the output CSV.
Output: results/roamm/roamm_page_features.csv
Usage: python audit_roamm_assemble.py [--subjects sub-10014 ...]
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

import ast
import csv
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.signal import welch

ROAMM = Path(f"{DATA_ROOT}/raw/roamm")
SYNCED = ROAMM / "synced"
META = ROAMM / "reading_metadata.csv"
OUT_DIR = Path(f"{RESULTS_ROOT}/roamm")
OUT = OUT_DIR / "roamm_page_features.csv"
N_CH = 64
SFREQ = 256.0


def parse_correct(s):
    s = s.strip()
    try:
        v = ast.literal_eval(s.replace(' ', ','))
        return [int(x) for x in np.atleast_1d(v)]
    except (ValueError, SyntaxError):
        return [int(float(x)) for x in s.strip('[]').split()]


def load_labels():
    meta = pd.read_csv(META)
    labels = {}
    acc_check = []
    for _, row in meta.iterrows():
        sub = row['sub_id']            # e.g. s10014
        run = int(row['run'])
        corr = parse_correct(row['is_correct'])
        labels[(sub, run)] = corr
        acc_check.append((sub, run, float(np.mean(corr)),
                          float(row['story_accuracy'])))
    bad = [(s, r, a, b) for s, r, a, b in acc_check if abs(a - b) > 1e-6]
    print(f"labels: {len(labels)} runs; accuracy-recompute mismatches: {len(bad)}")
    if bad:
        print("  first mismatches:", bad[:3])
    return labels, len(bad)


def page_features(df, ch_cols):
    """Yield (page_num, feature_dict) for each page in one run's DataFrame."""
    for p in sorted(df['page_num'].dropna().unique()):
        pg = df[df['page_num'] == p]
        if len(pg) < int(SFREQ):
            continue
        feats = {}
        # --- EEG band powers (Welch) ---
        sig = pg[ch_cols].to_numpy(dtype=float)
        sig = sig[~np.isnan(sig).any(axis=1)]
        if len(sig) < int(SFREQ):
            continue
        f, pxx = welch(sig, fs=SFREQ, nperseg=min(512, len(sig)), axis=0)
        th = (f >= 4) & (f < 8)
        al = (f >= 8) & (f < 12)
        theta = pxx[th].mean(axis=0)
        alpha = pxx[al].mean(axis=0)
        for i in range(N_CH):
            feats[f'theta_{i}'] = float(theta[i])
            feats[f'alpha_{i}'] = float(alpha[i])
        feats['mean_theta'] = float(theta.mean())
        feats['mean_alpha'] = float(alpha.mean())
        feats['theta_alpha_ratio'] = float(theta.mean() / max(alpha.mean(), 1e-12))
        # --- gaze events (single-eye subjects lack fix_L_* or fix_R_* cols) ---
        def cols(frame, names):
            present = [n for n in names if n in frame.columns]
            if not present:
                return pd.Series(dtype=float)
            return pd.concat([frame[n] for n in present]).dropna()

        def n_events(frame, names):
            present = [n for n in names if n in frame.columns]
            return int(max((frame[n].nunique() for n in present), default=0))

        fix = pg[pg['is_fix'] == True]  # noqa: E712
        sac = pg[pg['is_sacc'] == True]  # noqa: E712
        blk = pg[pg['is_blink'] == True]  # noqa: E712
        dur = float(pg['page_dur'].dropna().iloc[0]) if pg['page_dur'].notna().any() \
            else float(len(pg) / SFREQ)
        fix_dur = cols(fix, ['fix_L_duration', 'fix_R_duration'])
        pupil = cols(fix, ['fix_L_pupilAvg', 'fix_R_pupilAvg'])
        samp = cols(sac, ['sacc_L_ampDeg', 'sacc_R_ampDeg'])
        svel = cols(sac, ['sacc_L_vPeak', 'sacc_R_vPeak'])
        n_fix_events = n_events(fix, ['fix_L_tStart', 'fix_R_tStart']) or len(fix_dur)
        feats.update({
            'n_fix': n_fix_events,
            'mean_fix_dur': float(fix_dur.mean()) if len(fix_dur) else 0.0,
            'mean_pupil': float(pupil.mean()) if len(pupil) else 0.0,
            'n_sacc': n_events(sac, ['sacc_L_tStart', 'sacc_R_tStart']),
            'mean_sacc_amp': float(samp.mean()) if len(samp) else 0.0,
            'mean_sacc_vpeak': float(svel.mean()) if len(svel) else 0.0,
            'n_blink': n_events(blk, ['blink_L_tStart', 'blink_R_tStart']),
            'page_dur': dur,
            'fix_per_sec': n_fix_events / max(dur, 1e-9),
        })
        yield int(p), feats


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    subjects_filter = None
    if '--subjects' in sys.argv:
        subjects_filter = set(sys.argv[sys.argv.index('--subjects') + 1:])
    labels, n_bad = load_labels()

    done = set()
    if OUT.exists():
        with open(OUT) as fh:
            for row in csv.DictReader(fh):
                done.add((row['sub'], int(row['run'])))

    header = None
    mode = 'a' if OUT.exists() else 'w'
    with open(OUT, mode, newline='') as fh:
        writer = None
        for subdir in sorted(SYNCED.iterdir()):
            if not subdir.is_dir():
                continue
            sub_bids = subdir.name              # sub-10014
            sub_meta = 's' + sub_bids.split('-')[1]   # s10014
            if subjects_filter and sub_bids not in subjects_filter:
                continue
            for pklf in sorted(subdir.glob('*.pkl')):
                run = int(pklf.stem.split('run-')[1].split('_')[0])
                if (sub_meta, run) in done:
                    continue
                if (sub_meta, run) not in labels:
                    print(f"  no labels for {sub_meta} r{run} — skip", flush=True)
                    continue
                try:
                    with open(pklf, 'rb') as f:
                        df = pickle.load(f)
                except Exception as e:
                    print(f"  LOAD FAIL {pklf.name}: {e}", flush=True)
                    continue
                ch_cols = list(df.columns[:N_CH])
                corr = labels[(sub_meta, run)]
                n_rows = 0
                for p, feats in page_features(df, ch_cols):
                    if p >= len(corr):
                        continue
                    rec = {'sub': sub_meta, 'run': run, 'page': p,
                           'label': corr[p], **feats}
                    if writer is None:
                        header = list(rec.keys())
                        writer = csv.DictWriter(fh, fieldnames=header)
                        if mode == 'w':
                            writer.writeheader()
                    writer.writerow(rec)
                    n_rows += 1
                fh.flush()
                print(f"{sub_meta} r{run}: {n_rows} pages", flush=True)
    print(f"DONE -> {OUT}", flush=True)


if __name__ == "__main__":
    main()
