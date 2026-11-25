"""dedupe_registrations, as merged after the review of pull request A (rules N7 and D1)."""

from regtidy.records import dedupe_registrations


def row(code, name, birth="1990-01-02", event="EV-26A"):
    return {"reg_code": code, "name": name, "birth_date": birth, "event": event, "bib": "BIB-A" + code[-4:]}


def test_an_exact_repeat_is_dropped():
    first = row("REG-K00801", "Vorquel Mobrexa")
    assert dedupe_registrations([first, row("REG-K00802", "Vorquel Mobrexa")]) == [first]


def test_a_repeat_written_differently_is_dropped():  # N7: spaces and letter case do not matter
    first = row("REG-K00803", "Zindrup Quarvel")
    assert dedupe_registrations([first, row("REG-K00804", "  zindrup   quarvel ")]) == [first]


def test_an_arabic_repeat_with_another_alef_is_dropped():  # N7: one key for both spellings
    first = row("REG-K00805", "أزبوقة دوزناق")
    assert dedupe_registrations([first, row("REG-K00806", "ازبوقه دوزناق")]) == [first]


def test_the_same_birth_date_in_another_form_is_a_repeat():  # D1: both forms are one date
    first = row("REG-K00807", "Tazmirk Pellunox", birth="2001-10-30")
    assert dedupe_registrations([first, row("REG-K00808", "Tazmirk Pellunox", birth="30/10/2001")]) == [first]


def test_the_same_runner_in_another_race_is_kept():
    rows = [row("REG-K00809", "Pellunox Vorquel"), row("REG-K00810", "Pellunox Vorquel", event="EV-26B")]
    assert dedupe_registrations(rows) == rows


def test_rows_that_cannot_be_read_are_kept_for_cleaning_to_report():
    rows = [row("REG-K00811", ""), row("REG-K00812", "")]
    assert dedupe_registrations(rows) == rows
