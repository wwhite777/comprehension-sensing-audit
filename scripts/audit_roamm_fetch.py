"""N-ROAMM fetch: download ROAMM processed data from OSF (node kmvgb).

Recursive OSF API walk. Usage:
  python audit_roamm_fetch.py meta              # metadata + chanlocs + stories
  python audit_roamm_fetch.py subjects s10188 s10117 s10202   # named subjects
  python audit_roamm_fetch.py all               # every subject (check disk first)
Target: test/neurobelief/data/raw/roamm/
Stdlib-only (urllib), CPU/network — allowed in the Aug 20-29 window.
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

import json
import sys
import time
import urllib.request
from pathlib import Path

NODE = "kmvgb"
API = "https://api.osf.io/v2/nodes/{node}/files/osfstorage/{fid}?page%5Bsize%5D=100"
ROOT_API = "https://api.osf.io/v2/nodes/{node}/files/osfstorage/?page%5Bsize%5D=100"
OUT = Path(f"{DATA_ROOT}/raw/roamm")


def api_list(fid=None):
    url = (ROOT_API.format(node=NODE) if fid is None
           else API.format(node=NODE, fid=fid + "/"))
    items = []
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        items.extend(d["data"])
        url = d.get("links", {}).get("next")
    return items


def download(url, dest, retries=3):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return True
    for attempt in range(retries):
        try:
            urllib.request.urlretrieve(url, dest)
            return True
        except Exception as e:
            print(f"  retry {attempt+1} {dest.name}: {e}", flush=True)
            time.sleep(5 * (attempt + 1))
    return False


def walk_download(fid, dest_dir):
    n = 0
    for it in api_list(fid):
        a = it["attributes"]
        if a["kind"] == "folder":
            n += walk_download(it["id"].strip("/"), dest_dir / a["name"])
        else:
            url = it["links"].get("download")
            if download(url, dest_dir / a["name"]):
                n += 1
                print(f"  {dest_dir.name}/{a['name']} "
                      f"({(a.get('size') or 0)/1e6:.1f} MB)", flush=True)
    return n


def main():
    mode = sys.argv[1]
    root = {it["attributes"]["name"]: it["id"].strip("/") for it in api_list()}
    if mode == "meta":
        for name in ["reading_metadata.csv", "chanlocs.mat",
                     "subject_demographics_information.csv"]:
            for it in api_list():
                if it["attributes"]["name"] == name:
                    download(it["links"]["download"], OUT / name)
                    print(f"{name} ok", flush=True)
        walk_download(root["wiki_stories"], OUT / "wiki_stories")
    elif mode == "subjects":
        subj_root = root["subject_ml_data"]
        wanted = set(sys.argv[2:])
        for it in api_list(subj_root):
            a = it["attributes"]
            if a["name"] in wanted:
                n = walk_download(it["id"].strip("/"),
                                  OUT / "subject_ml_data" / a["name"])
                print(f"{a['name']}: {n} files", flush=True)
    elif mode == "all":
        walk_download(root["subject_ml_data"], OUT / "subject_ml_data")
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
