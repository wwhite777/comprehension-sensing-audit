"""Summarize the released ordinary-reading session metadata and ROAMM participant metadata."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter
from statistics import mean, median, stdev

from archive_paths import DATA, write_result


def summarize(directory):
    with (directory / "session_summary.csv").open(newline="") as f:
        sessions = {r["participant_id"]: r for r in csv.DictReader(f)
                    if r["question_preview"].lower() == "false"}
    questionnaire = json.loads((directory / "questionnaire.json").read_text())
    ordinary = [r for r in questionnaire if r["Participant ID"] in sessions]
    if len(ordinary) != len(sessions) or len({r["Participant ID"] for r in ordinary}) != len(sessions):
        raise ValueError("Session and questionnaire records do not match one to one")
    ages = [float(r["Age"]) for r in ordinary]

    def count(key, value):
        return sum(str(r[key]).lower() == value for r in ordinary)

    return {"n": len(ordinary), "mean_age": round(mean(ages), 2), "sd_age": round(stdev(ages), 2),
            "median_age": median(ages), "age_range": [min(ages), max(ages)],
            "gender": dict(Counter(r["Gender"] for r in ordinary)),
            "native_english": count("Native English Speaker", "yes"),
            "english_acquired_after_four": sum(float(r["English AoA"]) > 4 for r in ordinary),
            "site": dict(Counter(s["data_collection_site"] for s in sessions.values())),
            "students": sum(r.get("University Role") in ("undergrad", "grad") for r in ordinary),
            "university_affiliated": count("University Affiliation", "yes"),
            "eye_conditions": count("Eye Conditions", "yes"), "dyslexia": count("Dyslexia", "yes"),
            "language_impairments": count("Language Impairments", "yes")}


def roamm(path):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    ages = [int(r["age"]) for r in rows]
    return {"n": len(rows), "mean_age": round(mean(ages), 1), "sd_age": round(stdev(ages), 1),
            "age_range": [min(ages), max(ages)], **{k: dict(Counter(r[k] for r in rows))
            for k in ["sex", "hand", "adhd", "reading_disability"]}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--onestop", type=Path, default=DATA / "metadata/onestop")
    parser.add_argument("--roamm", type=Path, default=DATA / "metadata/roamm/participants.tsv")
    args = parser.parse_args()
    write_result("cohorts/derived.json", {"onestop_ordinary": summarize(args.onestop),
                                         "roamm": roamm(args.roamm)})
