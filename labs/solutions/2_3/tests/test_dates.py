"""parse_date as tables of cases (lab 2.3). Rules D1 to D5."""

from datetime import date

import pytest

from regtidy.dates import MissingValue, parse_date


@pytest.mark.parametrize(
    "text, expected",
    [
        pytest.param("1990-04-30", date(1990, 4, 30), id="D1-iso"),
        pytest.param("05/03/1990", date(1990, 3, 5), id="D1-day-first"),
        pytest.param("5/3/1990", date(1990, 3, 5), id="D1-day-first-one-digit"),
        pytest.param("  1990-04-30 ", date(1990, 4, 30), id="D2-spaces"),
        pytest.param("٠٥/٠٣/١٩٩٠", date(1990, 3, 5), id="D2-arabic-indic-digits"),
        pytest.param("30/04/1990", date(1990, 4, 30), id="D3-last-day-of-april"),
        pytest.param("31/12/1990", date(1990, 12, 31), id="D3-last-day-of-december"),
        pytest.param("2000-02-29", date(2000, 2, 29), id="D3-leap-day"),
        pytest.param("1900-01-01", date(1900, 1, 1), id="D4-lowest-year"),
    ],
)
def test_dates_that_are_read(text, expected):
    assert parse_date(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("31/04/1990", id="D3-no-31-april"),
        pytest.param("2001-02-29", id="D3-no-leap-day-in-2001"),
        pytest.param("13/13/1990", id="D3-no-month-13"),
        pytest.param("1899-12-31", id="D4-before-1900"),
        pytest.param("2001-3-14", id="D1-one-digit-month-in-iso"),
    ],
)
def test_dates_that_are_refused(text):
    with pytest.raises(ValueError):
        parse_date(text)


def test_hijri_looking_year_names_the_limit():  # D4
    with pytest.raises(ValueError, match="Hijri"):
        parse_date("1404-07-15")


@pytest.mark.parametrize("missing", [None, "", "   "], ids=["D5-none", "D5-empty", "D5-spaces"])
def test_missing_date_raises_missing_value(missing):
    with pytest.raises(MissingValue):
        parse_date(missing)
