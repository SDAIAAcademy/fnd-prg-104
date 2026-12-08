"""Tests for dedupe_registrations."""

from pathlib import Path

from regtidy.records import dedupe_registrations, read_registrations

# sample taken from last season's export of the sign-up form, so the test sees real-looking rows
SAMPLE = Path(__file__).parent / "data" / "export_sample.csv"


def test_dedupe_runs_on_the_export():
    rows = read_registrations(SAMPLE)
    kept = dedupe_registrations(rows)
    assert len(kept) <= len(rows)


def test_dedupe_drops_an_exact_repeat():
    row = {"reg_code": "REG-K00801", "name": "Vorquel Mobrexa", "birth_date": "1990-01-02",
           "event": "EV-26A", "bib": "BIB-A0801"}
    assert dedupe_registrations([row, dict(row)]) == [row]
