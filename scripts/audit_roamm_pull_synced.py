"""Re-pull ROAMM synced pickles from OpenNeuro S3 (resumable; skips existing).

Needed for the OPTIONAL fixation-sequence temporal probe (S2); the derived
page-feature CSV + LOSO results are already frozen and do NOT need this.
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

import pathlib
import re
import time
import urllib.parse
import urllib.request

BASE = 'https://s3.amazonaws.com/openneuro.org'
PREFIX = 'ds007629/derivatives/synced/'
OUT = pathlib.Path(f'{DATA_ROOT}/raw/roamm/synced')


def main():
    xml = urllib.request.urlopen(
        f'{BASE}?list-type=2&prefix={PREFIX}&max-keys=1000', timeout=60
    ).read().decode()
    keys = re.findall(r'<Key>([^<]+)</Key>', xml)
    print(f'{len(keys)} files listed', flush=True)
    n = 0
    for key in keys:
        rel = key[len(PREFIX):]
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size > 1e6:
            continue
        for attempt in range(3):
            try:
                urllib.request.urlretrieve(f'{BASE}/{urllib.parse.quote(key)}',
                                           dest)
                break
            except Exception as e:
                print(f'retry {attempt + 1} {rel}: {e}', flush=True)
                time.sleep(10)
        n += 1
        if n % 20 == 0:
            print(f'{n} fetched', flush=True)
    print(f'DONE ({n} new)', flush=True)


if __name__ == '__main__':
    main()
