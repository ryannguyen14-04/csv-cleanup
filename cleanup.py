"""Combine CSV batches. Keep the last valid score for each lab ID."""
import csv
import sys
from pathlib import Path


def merge(paths):
    records, rejected = {}, []
    for path in paths:
        with Path(path).open(encoding="utf-8-sig", newline="") as data:
            for line, row in enumerate(csv.DictReader(data), 2):
                key = (row.get("id") or "").strip().upper()
                score = (row.get("score") or "").strip()
                if not key.isalnum() or not score.isdecimal() or len(score)>3 or int(score)>100:
                    rejected.append((str(path), line))
                else:
                    records[key] = int(score)
    return sorted(records.items()), rejected


if __name__ == "__main__":
    rows, errors = merge(sys.argv[1:] or ["batch1.csv", "batch2.csv"])
    csv.writer(sys.stdout).writerows([("id", "score"), *rows])
    for path, line in errors:
        print(f"Rejected {path} line {line}", file=sys.stderr)
