"""Age categories on race day: one case per partition and each side of every boundary (lab 2.1).

Partitions of the age on race day (rules A3 and A4):
  under 12 (refused) | 12 to 17 "J" | 18 to 39 "O" | 40 to 49 "M40" | 50 and over "M50"
"""

from datetime import date

import pytest

from regtidy.dates import age_category, age_on

RACE_DAY = date(2026, 11, 20)


def born_years_before(years: int) -> date:
    """A birth date whose birthday falls on race day, `years` years earlier."""
    return date(RACE_DAY.year - years, RACE_DAY.month, RACE_DAY.day)


def test_eleven_is_refused():  # A4, below the lowest boundary
    with pytest.raises(ValueError):
        age_category(born_years_before(11), RACE_DAY)


def test_twelve_is_junior():  # A3/A4 boundary, lowest age allowed
    assert age_category(born_years_before(12), RACE_DAY) == "J"


def test_seventeen_is_junior():  # A3, top of J
    assert age_category(born_years_before(17), RACE_DAY) == "J"


def test_eighteen_is_open():  # A3, bottom of O
    assert age_category(born_years_before(18), RACE_DAY) == "O"


def test_thirty_nine_is_open():  # A3, top of O
    assert age_category(born_years_before(39), RACE_DAY) == "O"


def test_forty_is_m40():  # A3, bottom of M40: the seeded defect
    assert age_category(born_years_before(40), RACE_DAY) == "M40"


def test_forty_nine_is_m40():  # A3, top of M40
    assert age_category(born_years_before(49), RACE_DAY) == "M40"


def test_fifty_is_m50():  # A3, bottom of M50
    assert age_category(born_years_before(50), RACE_DAY) == "M50"


def test_eighty_is_m50():  # A3, inside the open-ended partition
    assert age_category(born_years_before(80), RACE_DAY) == "M50"


def test_birthday_on_race_day_counts():  # A1, the day itself
    assert age_on(date(1986, 11, 20), RACE_DAY) == 40


def test_birthday_the_day_after_race_day_does_not_count():  # A1, one day later
    assert age_on(date(1986, 11, 21), RACE_DAY) == 39
