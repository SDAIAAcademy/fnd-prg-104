"""Tests for two of the five reported defects (lab 1.3): one unit test, one integration test.

Both fail on the version of the library the defects were reported against, and pass once each
defect is fixed.
"""

import csv
from datetime import date

from regtidy.dates import age_on
from regtidy.records import write_clean
from regtidy.times import format_time


def test_format_time_keeps_two_digit_minutes_over_an_hour():  # R1, unit
    assert format_time(4025) == "1:07:05"


def test_age_on_race_day_before_the_birthday():  # R2, unit
    assert age_on(date(1986, 11, 25), date(2026, 11, 20)) == 39


def test_clean_file_reads_back_as_utf8(tmp_path):  # R4, integration with the file system
    row = {"reg_code": "REG-K00999", "name": "أزبوقة إندريب", "name_key": "ازبوقه اندريب",
           "birth_date": "1990-01-02", "category": "O", "event": "EV-26A", "bib": "BIB-A0999"}
    target = tmp_path / "clean.csv"
    write_clean([row], target)
    with open(target, encoding="utf-8", newline="") as handle:
        assert list(csv.DictReader(handle))[0]["name"] == "أزبوقة إندريب"
