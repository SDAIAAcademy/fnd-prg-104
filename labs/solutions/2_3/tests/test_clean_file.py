"""clean_file with the shared registration_file fixture (lab 2.3). Rules F1 to F3."""

import csv
from datetime import date

from regtidy.records import clean_file

RACE_DAY = date(2026, 11, 20)


def test_clean_file_counts_read_written_and_rejected(registration_file, tmp_path):
    report = clean_file(registration_file, tmp_path / "clean.csv", RACE_DAY)
    assert (report.read, report.written, len(report.rejected)) == (4, 2, 2)


def test_clean_file_writes_normalised_names_and_categories(registration_file, tmp_path):
    target = tmp_path / "clean.csv"
    clean_file(registration_file, target, RACE_DAY)
    with open(target, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert [(r["name"], r["category"]) for r in rows] == [("Vorquel Tazmirk", "M40"), ("أزبوقة إندريب", "O")]
