"""Download ZuCo 2.0 NR task materials (sentence lists + control-question
answer keys) from the dataset's OSF project. Stdlib-only.

Target: test/neurobelief/data/raw/zuco_raw/task_materials/
These files define the canonical answer key used by the label
reconstruction (audit_labels_corrected.py).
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

import time
import urllib.request
from pathlib import Path

OUT = Path(f'{DATA_ROOT}/raw/zuco_raw/task_materials')

FILES = {
    'nr_1.csv': 't6v58', 'nr_2.csv': 'rz5fa', 'nr_3.csv': 'j46q7',
    'nr_4.csv': '7dsgx', 'nr_5.csv': 'p3ejh', 'nr_6.csv': '9vg2r',
    'nr_7.csv': 'zkux3',
    'nr_1_control_questions.csv': '2bzpa',
    'nr_2_control_questions.csv': 'gdb6k',
    'nr_3_control_questions.csv': 'vqm52',
    'nr_4_control_questions.csv': 'phc3a',
    'nr_5_control_questions.csv': 'kps2g',
    'nr_6_control_questions.csv': '6dnr2',
    'nr_7_control_questions.csv': 'fehr9',
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fid in FILES.items():
        dest = OUT / name
        if dest.exists() and dest.stat().st_size > 0:
            continue
        for attempt in range(3):
            try:
                urllib.request.urlretrieve(
                    f'https://osf.io/download/{fid}/', dest)
                print(f'{name} ok', flush=True)
                break
            except Exception as e:
                print(f'retry {attempt + 1} {name}: {e}', flush=True)
                time.sleep(5)
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
