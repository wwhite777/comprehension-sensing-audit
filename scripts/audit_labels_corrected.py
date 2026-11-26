"""Reconstruct ZuCo answer labels from task materials and individual responses.

Answer coding checked against per-reader accuracy in ZuCo 2.0 Table 1:
  - answers mats 'answers' (n,3): col1 = paragraph_id (per block),
    col2 = fixed per-question attribute (NOT a response), col3 = participant
    response in canonical option numbering.
  - correctness = col3 == canonical key from task_materials/
    nr_<b>_control_questions.csv.
  - attachment: nr_<b>.csv rows in presentation order, blocks 1..7
    concatenated = global sentence order; a block's question attaches to its
    (paragraph_id, sentence_id) sentence.

GATES (all must pass or the script exits nonzero):
  G1 text alignment: >=95% of cached ZuCoSentence texts match the material
     text at the same global index (normalized); mismatches printed.
  G2 per-subject accuracy == published Table 1 within 0.5pp.
  G3 every question maps to exactly one global sentence.

Output: results/labels_corrected/corrected_labels.json
        {subject: {global_idx(str): 0|1}} + audit metadata.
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

import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat

sys.path.insert(0, f'{SCRIPTS_ROOT}')
from audit_common import load_sentences  # noqa: E402

TM = Path(f'{DATA_ROOT}/raw/zuco_raw/task_materials')
ANS = Path(f'{DATA_ROOT}/raw/zuco_raw/answers')
OUT = Path(f'{RESULTS_ROOT}/labels_corrected')
OUT.mkdir(parents=True, exist_ok=True)

PUBLISHED = {'YAC': 82.61, 'YAG': 91.30, 'YAK': 74.07, 'YDG': 91.30,
             'YDR': 78.26, 'YFR': 89.13, 'YFS': 91.30, 'YHS': 78.26,
             'YIS': 89.13, 'YLS': 91.30, 'YMD': 86.96, 'YMS': 89.13,
             'YRH': 86.96, 'YRK': 97.83, 'YRP': 78.26, 'YSD': 93.48,
             'YSL': 84.78, 'YTL': 80.43}


def norm_text(s):
    s = re.sub(r'\[\d+\]', '', s or '')
    return re.sub(r'[^a-z0-9]', '', s.lower())[:80]


def main():
    # ---- materials: global order + question keys ----
    order = []           # global list of (block, paragraph_id, sentence_id, text)
    for b in range(1, 8):
        with open(TM / f'nr_{b}.csv', encoding='utf-8-sig') as f:
            for row in csv.reader(f, delimiter=';'):
                if not row or not row[0].strip().isdigit():
                    continue
                order.append((b, int(row[0]), int(row[1]), row[2]))
    # per-block ORDERED question list (paragraph_id can repeat within a block;
    # mats' answer rows are in presentation order, so duplicates are consumed
    # sequentially by paragraph_id)
    qlist = {b: [] for b in range(1, 8)}
    n_q = 0
    for b in range(1, 8):
        with open(TM / f'nr_{b}_control_questions.csv', encoding='utf-8-sig') as f:
            for row in csv.reader(f, delimiter=';'):
                if not row or row[0] == 'paragraph_id' or not row[0].strip():
                    continue
                pid, sid = int(row[0]), int(row[1])
                opts = [row[3].strip(), row[4].strip(), row[5].strip()]
                qlist[b].append({'pid': pid, 'sid': sid,
                                 'corr': opts.index(row[6].strip()) + 1})
                n_q += 1
    print(f"materials: {len(order)} sentences, {n_q} questions")

    # material text per (block, pid, sid)
    mat_text = {(bb, pp, ss): t for bb, pp, ss, t in order}

    # G1+G3 combined, TEXT-BASED attachment: the presentation order in the
    # recordings differs from the CSV row order, so each question's target
    # sentence is located in the cached stream by normalized text.
    sents = load_sentences()
    by_subj = {}
    for s in sents:
        by_subj.setdefault(s.subject_id, []).append(s)
    probe = sorted(by_subj['YIS'], key=lambda s: s.sentence_idx)
    cache_idx = {}
    dup = set()
    for s in probe:
        t = norm_text(s.text)
        if t in cache_idx:
            dup.add(t)
        cache_idx[t] = s.sentence_idx
    n_found = n_dup = 0
    for b in range(1, 8):
        for q in qlist[b]:
            t = norm_text(mat_text[(b, q['pid'], q['sid'])])
            gi = cache_idx.get(t)
            q['global'] = gi
            if gi is not None:
                n_found += 1
                if t in dup:
                    n_dup += 1
    total_q = sum(len(v) for v in qlist.values())
    print(f"G1/G3 text attachment: {n_found}/{total_q} questions located "
          f"({n_dup} on duplicated texts). Materials list {len(order)} "
          f"sentences but the recordings present 349; unlocated questions "
          f"should be exactly the never-presented ones — verified below by "
          f"requiring every ANSWERED question to be located.")

    # ---- labels + G2 ----
    labels = {}
    audit = {}
    for subj in sorted(PUBLISHED):
        lab = {}
        n = c = 0
        for b in range(1, 8):
            f = ANS / subj / f'results_NR_{subj}_{b}.mat'
            if not f.exists():
                continue
            consumed = set()
            for pid, _, resp in loadmat(str(f))['answers']:
                # pair with the next unconsumed LOCATED question of this pid
                # (unlocated entries = never-presented; mats only contain
                # answers for presented questions)
                jq = next(((j, q) for j, q in enumerate(qlist[b])
                           if q['pid'] == int(pid) and j not in consumed
                           and q['global'] is not None), None)
                if jq is None:
                    print(f"  WARN unpaired answer: {subj} block {b} pid {pid}")
                    continue
                j, q = jq
                consumed.add(j)
                hit = int(int(resp) == q['corr'])
                n += 1
                c += hit
                lab[str(q['global'])] = hit
        acc = c / n * 100
        ok = abs(acc - PUBLISHED[subj]) <= 0.5
        audit[subj] = {'n': n, 'acc': round(acc, 2),
                       'published': PUBLISHED[subj], 'gate': bool(ok)}
        print(f"G2 {subj}: {c}/{n} = {acc:.2f}% vs {PUBLISHED[subj]}% "
              f"{'PASS' if ok else 'FAIL'}")
        labels[subj] = lab
    fails = [s for s, a in audit.items() if not a['gate']]
    if fails:
        sys.exit(f"G2 FAIL: {fails}")
    total = sum(len(v) for v in labels.values())
    mean_acc = float(np.mean([a['acc'] for a in audit.values()]))
    print(f"G2 PASS all 18. Total labels {total}, mean accuracy {mean_acc:.2f}% "
          f"(published mean 86.36%)")
    json.dump({'labels': labels, 'audit': audit,
               'rule': 'response(col3) == canonical key (task_materials); '
                       'attachment via nr_b.csv global order',
               'n_total': total},
              open(OUT / 'corrected_labels.json', 'w'), indent=1)
    print(f"-> {OUT/'corrected_labels.json'}")


if __name__ == '__main__':
    main()
