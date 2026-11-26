"""Build the sentence cache used by ZuCo preprocessing."""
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

from pathlib import Path
from neurobelief.data.zuco_loader import load_all_subjects

DATA_DIR = Path(DATA_ROOT) / 'raw/zuco_raw/NR'
ANSWER_DIR = Path(DATA_ROOT) / 'raw/zuco_raw/answers'

def main():
    all_data = load_all_subjects(DATA_DIR, ANSWER_DIR, task="NR")
    if not all_data:
        raise FileNotFoundError(f"No natural-reading matrices under {DATA_DIR}")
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

if __name__ == '__main__':
    main()
