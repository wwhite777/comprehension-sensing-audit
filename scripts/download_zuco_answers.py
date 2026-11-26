"""Download ZuCo 2.0 'answers' folder (QA labels) from OSF via API walk.

Target layout (matches zuco_loader.load_answers):
  data/raw/zuco_raw/answers/<SUBJ>/results_NR_<SUBJ>_*.mat
Uses only stdlib (urllib) so it runs outside the venv.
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
import time
import urllib.request
from pathlib import Path

OUT = Path(f"{DATA_ROOT}/raw/zuco_raw/answers")
API = "https://api.osf.io/v2/nodes/2urht/files/osfstorage/{fid}/?page%5Bsize%5D=100"
ANSWERS_FOLDER_ID = "5e567a1d8d876502db81317a"


def api_list(folder_id):
    url = API.format(fid=folder_id)
    items = []
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        items.extend(d["data"])
        url = d.get("links", {}).get("next")
    return items


def download(url, dest, retries=3):
    for attempt in range(retries):
        try:
            urllib.request.urlretrieve(url, dest)
            return True
        except Exception as e:
            print(f"  retry {attempt+1} for {dest.name}: {e}", flush=True)
            time.sleep(5 * (attempt + 1))
    return False


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    subj_folders = api_list(ANSWERS_FOLDER_ID)
    print(f"{len(subj_folders)} entries in answers/", flush=True)
    n_files = 0
    for sf in subj_folders:
        a = sf["attributes"]
        if a["kind"] != "folder":
            continue
        subj = a["name"]
        subdir = OUT / subj
        subdir.mkdir(exist_ok=True)
        for f in api_list(sf["id"].strip("/")):
            fa = f["attributes"]
            if fa["kind"] != "file":
                continue
            dest = subdir / fa["name"]
            if dest.exists() and dest.stat().st_size > 0:
                continue
            dl = f["links"].get("download") or (
                "https://files.de-1.osf.io/v1/resources/2urht/providers/osfstorage"
                + fa["path"] + "?action=download")
            if download(dl, dest):
                n_files += 1
        print(f"  {subj}: done", flush=True)
    print(f"DONE answers: {n_files} new files", flush=True)


if __name__ == "__main__":
    main()
