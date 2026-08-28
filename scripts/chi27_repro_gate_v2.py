"""Corrected-era reproduction gate (v2): aggregates the label-integrity
checks that anchor every analysis.

Checks:
  1. ZuCo label reconstruction reproduces the dataset publication's
     per-participant control scores (from labels_corrected audit block).
  2. Pipeline label sanity: the dataset layer's positive rate matches the
     published mean accuracy (from the r1 sklearn artifact).
  3. ROAMM 220-run reconciliation (from roamm/label_audit.json).
Output: result/chi2027/repro_gate_v2/gate_report.json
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
from pathlib import Path

R = Path(f'{RESULTS_ROOT}')
OUT = R / 'repro_gate_v2'
OUT.mkdir(exist_ok=True)


def main():
    lab = json.load(open(R / 'labels_corrected/corrected_labels.json'))
    sk = json.load(open(R / 'r1/sklearn.json'))
    audit = json.load(open(R / 'roamm/label_audit.json'))
    gate = {
        'gate_version': 'v2 (corrected-label era, 2026-08-26)',
        'supersedes': 'repro_gate/gate_report.json (720-era; INVALIDATED '
                      'marker present)',
        'n_qa_labeled': lab['n_total'],
        'checks': [
            {'name': 'zuco_label_reconstruction_vs_published_table1',
             'detail': {s: a for s, a in lab['audit'].items()},
             'pass': all(a['gate'] for a in lab['audit'].values())},
            {'name': 'pipeline_label_sanity_pos_rate',
             'got': sk['_labels']['pos_rate'], 'want': 0.8636,
             'tolerance': 0.005,
             'pass': abs(sk['_labels']['pos_rate'] - 0.8636) < 0.005},
            {'name': 'roamm_220_run_reconciliation',
             'got': f"{audit['n_match']}/{audit['n_runs']}",
             'pass': audit['n_match'] == audit['n_runs']},
        ],
    }
    gate['gate'] = 'PASS' if all(c['pass'] for c in gate['checks']) else 'FAIL'
    json.dump(gate, open(OUT / 'gate_report.json', 'w'), indent=1)
    print(f"gate v2: {gate['gate']} (n_qa_labeled={gate['n_qa_labeled']}) "
          f"-> {OUT/'gate_report.json'}")


if __name__ == '__main__':
    main()
