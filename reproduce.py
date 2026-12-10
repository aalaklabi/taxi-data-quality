"""Reproduce the six-rule NYC taxi audit from the March 2019 seaborn sample."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

SNAPSHOT = "08d6d71784dbaa2651fee37fc03389754194c05d72d2d19cbc2c799dea6ac09d"


def flags(row):
    pickup = datetime.fromisoformat(row["pickup"])
    dropoff = datetime.fromisoformat(row["dropoff"])
    return {
        "zero_passengers": Decimal(row["passengers"]) == 0,
        "zero_distance_with_fare": Decimal(row["distance"]) == 0 and Decimal(row["fare"]) > 0,
        "missing_zone": not row["pickup_zone"].strip() or not row["dropoff_zone"].strip(),
        "missing_payment": not row["payment"].strip(),
        "nonpositive_duration": dropoff <= pickup,
        "out_of_scope_pickup_date": (pickup.year, pickup.month) != (2019, 3),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    if sha256(args.input.read_bytes()).hexdigest() != SNAPSHOT:
        raise SystemExit("Input does not match the pinned dashboard sample.")
    totals = Counter()
    by_cohort = defaultdict(Counter)
    with args.input.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            issues = flags(row)
            summary = dict(trips=1, flagged=any(issues.values()), **issues)
            totals.update(summary)
            by_cohort[(row["color"], row["pickup_borough"] or "Missing")].update(summary)
    if (totals["trips"], totals["flagged"]) != (6433, 214):
        raise SystemExit(f"Snapshot mismatch: {totals}")
    print(json.dumps({
        "totals": dict(totals),
        "ready_pct": round(100 * (1 - totals["flagged"] / totals["trips"]), 4),
        "by_cohort": [dict(color=color, pickup_borough=borough, **counts)
                      for (color, borough), counts in sorted(by_cohort.items())],
    }, indent=2))


if __name__ == "__main__":
    main()
