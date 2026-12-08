"""The registration file: read it, clean each row, write the clean file.

The organiser's specification, section F (files):

F1. The registration file is comma-separated, UTF-8, with or without a byte-order mark, with the
    columns reg_code, name, birth_date, event, bib.
F2. The clean file is UTF-8 without a byte-order mark, with the columns reg_code, name, name_key,
    birth_date, category, event, bib, in the order the rows were read.
F3. A row that cannot be cleaned is not written; it is reported with its reg_code and the reason.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .dates import age_category, parse_date
from .names import name_key, normalise_name

IN_COLUMNS = ["reg_code", "name", "birth_date", "event", "bib"]
OUT_COLUMNS = ["reg_code", "name", "name_key", "birth_date", "category", "event", "bib"]


@dataclass
class CleanReport:
    """What clean_file did: rows read, rows written, and (reg_code, reason) for each
    rejected row (rule F3)."""

    read: int = 0
    written: int = 0
    rejected: list[tuple[str, str]] = field(default_factory=list)


def read_registrations(path: str | Path) -> list[dict[str, str]]:
    """Read the registration file into a list of rows (rule F1)."""
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [column.strip().lower() for column in reader.fieldnames or []]
        return list(reader)


def _required(row: dict[str, str], column: str) -> str:
    value = row.get(column)
    if value is None or not value.strip():
        raise ValueError(f"the {column} is missing")
    return value.strip()


def clean_registration(row: dict[str, str], event_day: date) -> dict[str, str]:
    """One clean row, or ValueError with the reason."""
    name = normalise_name(row.get("name"))
    if name is None:
        raise ValueError("the name is missing")
    birth = parse_date(row.get("birth_date"))
    return {
        "reg_code": _required(row, "reg_code"),
        "name": name,
        "name_key": name_key(name),
        "birth_date": birth.isoformat(),
        "category": age_category(birth, event_day),
        "event": _required(row, "event"),
        "bib": _required(row, "bib"),
    }


def write_clean(rows: list[dict[str, str]], path: str | Path) -> None:
    """Write clean rows (rule F2)."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def clean_file(source: str | Path, target: str | Path, event_day: date) -> CleanReport:
    """Clean a registration file into a clean file and report what was rejected (rule F3)."""
    report = CleanReport()
    clean = []
    for row in read_registrations(source):
        report.read += 1
        try:
            clean.append(clean_registration(row, event_day))
        except ValueError as problem:
            report.rejected.append((row.get("reg_code", "?"), str(problem)))
    write_clean(clean, target)
    report.written = len(clean)
    return report


def dedupe_registrations(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Drop repeated registrations of one runner in one race: the same name key (rule N7), birth
    date and event. Rows whose name or birth date cannot be read are kept, so that cleaning
    reports them.
    """
    seen = set()
    kept = []
    for row in rows:
        try:
            key = (name_key(row.get("name")), parse_date(row.get("birth_date")), (row.get("event") or "").strip())
        except ValueError:
            kept.append(row)
            continue
        if key[0] is not None and key in seen:
            continue
        seen.add(key)
        kept.append(row)
    return kept
