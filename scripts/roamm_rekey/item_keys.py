#!/usr/bin/env python3
"""Verify the OpenNeuro item file and rebuild the derived linkage in feature-row order."""
import argparse
import csv
import hashlib
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))
from archive_paths import RESULTS, OUTPUT

SOURCE_HASH = "650b740e86ee4cd67d71d59e06727da49c3bef523847434f0c3a44fa9c38055e"
FEATURE_HASH = "acaff395af37ae5a83b4a93d13e9b2406d3c143e69a75a7f626118bc11863dd0"
MAP_HASH = "82ef3c535fd89a8c33c9cce18f93ee4921ebb5b885f0c38eb788154a5dd6a1ae"


def require_hash(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"Unexpected SHA-256 for {path.name}: {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="roamm_page_level_reading_data.csv from ds007629, snapshot 1.3.0")
    args = parser.parse_args()
    require_hash(args.source, SOURCE_HASH)
    features = RESULTS / "roamm/roamm_page_features.csv"
    require_hash(features, FEATURE_HASH)
    keys = {}
    with args.source.open(newline="") as f:
        for row in csv.DictReader(f):
            key = row["sub_id"], row["run"], row["page"]
            if key in keys or not all((*key, row["reading"])):
                raise ValueError(f"Missing or duplicate public key: {key}")
            keys[key] = row["reading"]
    ordered = []
    with features.open(newline="") as f:
        for row in csv.DictReader(f):
            key = row["sub"], row["run"], row["page"]
            ordered.append((*key, keys.pop(key)))
    if keys or len(ordered) != 2200:
        raise ValueError("Expected a one-to-one match on all 2,200 rows")
    import io
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["sub", "run", "page", "reading"])
    writer.writerows(ordered)
    data = buffer.getvalue().encode("utf-8")
    if hashlib.sha256(data).hexdigest() != MAP_HASH:
        raise ValueError("The reconstructed key map differs from the release")
    dest = OUTPUT / "roamm/keymap.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"{len(ordered)} unique rows matched. Wrote {dest} ({MAP_HASH}).")


if __name__ == "__main__":
    main()
