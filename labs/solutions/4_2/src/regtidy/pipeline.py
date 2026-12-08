"""The nightly results pipeline: registrations and timing results in, a results table out.

    python -m regtidy.pipeline --registrations data/registrations_EV-26A.csv \
        --event EV-26A --race-day 2026-11-20 --km 10 --base-url <service> --out results.csv

Steps: clean the registration file, read the results of the race from the results service, join
them on the bib, rank the finishers within each category by time, and write the table.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path

from .records import clean_registration, read_registrations
from .results import DEFAULT_BASE, fetch_results
from .times import format_time, pace_per_km

TABLE_COLUMNS = ["category", "rank", "bib", "name", "time", "pace"]


def build_table(clean_rows: list[dict], results: list[dict], km: float) -> list[dict]:
    """Join clean registrations with results on the bib and rank finishers within categories."""
    by_bib = {row["bib"]: row for row in clean_rows}
    finishers = [r for r in results if r["seconds"] is not None and r["bib"] in by_bib]
    finishers.sort(key=lambda r: (by_bib[r["bib"]]["category"], r["seconds"], r["bib"]))
    table, rank, last_category = [], 0, None
    for result in finishers:
        row = by_bib[result["bib"]]
        rank = rank + 1 if row["category"] == last_category else 1
        last_category = row["category"]
        table.append({
            "category": row["category"],
            "rank": rank,
            "bib": row["bib"],
            "name": row["name"],
            "time": format_time(result["seconds"]),
            "pace": pace_per_km(result["seconds"], km),
        })
    return table


def run(registrations: Path, event: str, race_day: date, km: float, base_url: str, out: Path, opener=None) -> int:
    """Run the pipeline and return the number of rows written."""
    clean_rows = []
    for row in read_registrations(registrations):
        if row["event"].strip() != event:
            continue
        try:
            clean_rows.append(clean_registration(row, race_day))
        except ValueError:
            continue
    results = fetch_results(event, base_url, opener=opener)
    table = build_table(clean_rows, results, km)
    with open(out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=TABLE_COLUMNS)
        writer.writeheader()
        writer.writerows(table)
    return len(table)


def main(argv: list[str] | None = None) -> int:
    """The command line: python -m regtidy.pipeline --help lists the arguments. Returns 0."""
    parser = argparse.ArgumentParser(description="Build the results table of one race.")
    parser.add_argument("--registrations", type=Path, required=True)
    parser.add_argument("--event", required=True)
    parser.add_argument("--race-day", type=date.fromisoformat, required=True)
    parser.add_argument("--km", type=float, required=True)
    parser.add_argument("--base-url", default=DEFAULT_BASE)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    written = run(args.registrations, args.event, args.race_day, args.km, args.base_url, args.out)
    print(f"{written} rows written to {args.out.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
