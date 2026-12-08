"""Age categories on race day as one table of cases (lab 2.3). Rules A1, A3 and A4."""

from datetime import date

import pytest

from regtidy.dates import age_category, age_on

RACE_DAY = date(2026, 11, 20)


def born_years_before(years: int) -> date:
    return date(RACE_DAY.year - years, RACE_DAY.month, RACE_DAY.day)


@pytest.mark.parametrize(
    "age, category",
    [
        pytest.param(12, "J", id="A4-lowest-age-12-J"),
        pytest.param(17, "J", id="A3-top-of-J-17"),
        pytest.param(18, "O", id="A3-bottom-of-O-18"),
        pytest.param(39, "O", id="A3-top-of-O-39"),
        pytest.param(40, "M40", id="A3-bottom-of-M40-40"),
        pytest.param(49, "M40", id="A3-top-of-M40-49"),
        pytest.param(50, "M50", id="A3-bottom-of-M50-50"),
        pytest.param(80, "M50", id="A3-inside-M50-80"),
    ],
)
def test_category_on_race_day(age, category):
    assert age_category(born_years_before(age), RACE_DAY) == category


def test_eleven_is_refused():  # A4
    with pytest.raises(ValueError):
        age_category(born_years_before(11), RACE_DAY)


@pytest.mark.parametrize(
    "birth, age",
    [
        pytest.param(date(1986, 11, 20), 40, id="A1-birthday-on-race-day"),
        pytest.param(date(1986, 11, 21), 39, id="A1-birthday-the-day-after"),
        pytest.param(date(1988, 2, 29), 38, id="A2-born-29-february"),
    ],
)
def test_age_on_race_day(birth, age):
    assert age_on(birth, RACE_DAY) == age
