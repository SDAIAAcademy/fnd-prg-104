"""parse_date: partitions of rules D1 to D5 (lab 2.2). Each test names its rule."""

from datetime import date

import pytest

from regtidy.dates import MissingValue, parse_date


def test_iso_date():  # D1
    assert parse_date("1990-04-30") == date(1990, 4, 30)


def test_day_first_date():  # D1, the day comes first
    assert parse_date("05/03/1990") == date(1990, 3, 5)


def test_single_digit_day_and_month_day_first():  # D1
    assert parse_date("5/3/1990") == date(1990, 3, 5)


def test_spaces_around_are_ignored():  # D2
    assert parse_date("  1990-04-30 ") == date(1990, 4, 30)


def test_arabic_indic_digits():  # D2
    assert parse_date("٠٥/٠٣/١٩٩٠") == date(1990, 3, 5)


def test_thirty_first_of_april_is_refused():  # D3, a day that does not exist
    with pytest.raises(ValueError):
        parse_date("31/04/1990")


def test_thirtieth_of_april_is_accepted():  # D3, the boundary on the other side
    assert parse_date("30/04/1990") == date(1990, 4, 30)


def test_thirty_first_of_december_is_accepted():  # D3, the last day of a 31-day month: the seeded defect
    assert parse_date("31/12/1990") == date(1990, 12, 31)


def test_twenty_ninth_of_february_in_a_leap_year():  # D3
    assert parse_date("2000-02-29") == date(2000, 2, 29)


def test_twenty_ninth_of_february_outside_a_leap_year_is_refused():  # D3
    with pytest.raises(ValueError):
        parse_date("2001-02-29")


def test_month_thirteen_is_refused():  # D3
    with pytest.raises(ValueError):
        parse_date("13/13/1990")


def test_year_1899_is_refused():  # D4, below the boundary
    with pytest.raises(ValueError):
        parse_date("1899-12-31")


def test_year_1900_is_accepted():  # D4, the boundary
    assert parse_date("1900-01-01") == date(1900, 1, 1)


def test_hijri_looking_year_names_the_limit():  # D4, a known limit
    with pytest.raises(ValueError, match="Hijri"):
        parse_date("1404-07-15")


def test_iso_date_needs_two_digit_month():  # D1, not one of the two forms
    with pytest.raises(ValueError):
        parse_date("2001-3-14")


@pytest.mark.parametrize("missing", [None, "", "   "])
def test_missing_date_raises_missing_value(missing):  # D5
    with pytest.raises(MissingValue):
        parse_date(missing)
