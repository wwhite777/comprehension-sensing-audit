"""Paths for the archived inputs and new analysis outputs."""
import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("REPO_ROOT", Path(__file__).resolve().parents[1])).resolve()
RESULTS = ROOT / "results"
DATA = Path(os.environ.get("DATA_ROOT", ROOT / "data")).resolve()
OUTPUT = Path(os.environ.get("ANALYSIS_OUTPUT", ROOT / "recomputed")).resolve()


HISTORICAL = RESULTS / "superseded/roamm_position_key"


def read_archived_result(name):
    """Resolve a record in the earlier index, including unchanged shared files."""
    archived = HISTORICAL / name
    path = archived if archived.is_file() else RESULTS / name
    return json.loads(path.read_text(encoding="utf-8"))


def read_result(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def write_result(name, result):
    path = OUTPUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(path)
