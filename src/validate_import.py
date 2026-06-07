from __future__ import annotations

import csv
import sys


REQUIRED = {"company", "website", "email"}


def validate(path: str) -> int:
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    missing = REQUIRED - set(rows[0].keys())
    if missing:
        raise SystemExit(f"missing columns: {sorted(missing)}")
    return len(rows)


if __name__ == "__main__":
    print(f"dry-run valid rows: {validate(sys.argv[1])}")
