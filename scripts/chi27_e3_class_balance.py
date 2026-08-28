"""E3: per-fold QA class distribution — reporting only.

Output: result/chi2027/e3_class_balance/e3_results.json
"""
import json
from collections import defaultdict

from chi27_common import load_sentences, RESULT_ROOT

OUT = RESULT_ROOT / "e3_class_balance"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    sents = load_sentences()
    per_subj = defaultdict(lambda: {'pos': 0, 'neg': 0, 'unlabeled': 0, 'total': 0})
    for s in sents:
        d = per_subj[s.subject_id]
        d['total'] += 1
        if s.qa_correct is True:
            d['pos'] += 1
        elif s.qa_correct is False:
            d['neg'] += 1
        else:
            d['unlabeled'] += 1
    table = {}
    tot_pos = tot_neg = 0
    for subj in sorted(per_subj):
        d = per_subj[subj]
        n_lab = d['pos'] + d['neg']
        table[subj] = {**d, 'n_labeled': n_lab,
                       'pos_rate': round(d['pos'] / n_lab, 4) if n_lab else None}
        tot_pos += d['pos']; tot_neg += d['neg']
        print(f"{subj}: {n_lab} labeled, pos_rate="
              f"{table[subj]['pos_rate']}", flush=True)
    summary = {
        'per_subject': table,
        'total_pos': tot_pos, 'total_neg': tot_neg,
        'total_labeled': tot_pos + tot_neg,
        'overall_pos_rate': round(tot_pos / (tot_pos + tot_neg), 4),
    }
    json.dump(summary, open(OUT / "e3_results.json", 'w'), indent=2)
    print(f"overall pos rate {summary['overall_pos_rate']} "
          f"({summary['total_labeled']} labeled) -> {OUT/'e3_results.json'}", flush=True)


if __name__ == "__main__":
    main()
