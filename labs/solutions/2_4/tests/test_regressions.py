"""Regression tests from three bug reports (lab 2.4). Each failed before its fix and stays."""

from datetime import date

from regtidy.names import normalise_name
from regtidy.records import clean_file, read_registrations

RACE_DAY = date(2026, 11, 20)


def test_header_names_are_read_whatever_their_case_and_spaces(tmp_path):  # BR-1, rule F1
    source = tmp_path / "desk.csv"
    source.write_text("Reg_Code, Name ,Birth_Date,Event,Bib\nREG-K00905,Zindrup Mobrexa,1990-01-01,EV-26B,BIB-B0905\n",
                      encoding="utf-8")
    assert read_registrations(source)[0]["name"] == "Zindrup Mobrexa"


def test_a_name_of_only_tatweel_and_spaces_is_missing():  # BR-2, rules N1 and N3
    assert normalise_name("ـ ") is None


def test_a_short_row_is_rejected_and_the_rest_is_written(tmp_path):  # BR-3, rule F3
    source = tmp_path / "short.csv"
    source.write_text("reg_code,name,birth_date,event,bib\n"
                      "REG-K00906,Quarvel Tazmirk,1990-01-01\n"
                      "REG-K00907,Tazmirk Quarvel,1991-02-02,EV-26B,BIB-B0907\n", encoding="utf-8")
    report = clean_file(source, tmp_path / "clean.csv", RACE_DAY)
    assert report.written == 1
    assert report.rejected == [("REG-K00906", "the event is missing")]
