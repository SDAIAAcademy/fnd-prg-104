"""The race day is passed in, never read from the clock (lab 3.1). Rules A1 and A3.

Each test uses a race day far from the day the suite runs, so a version that quietly reads
today's date gives a different category and the test fails, on any day it is run.
"""

import inspect
from datetime import date

import pytest

from regtidy.dates import age_category
from regtidy.records import clean_registration

PAST_RACE_DAY = date(2001, 6, 1)
FUTURE_RACE_DAY = date(2061, 6, 1)


def test_category_is_taken_on_a_past_race_day():  # A1, A3: 18 on 1 June 2001, so O
    assert age_category(date(1983, 5, 31), PAST_RACE_DAY) == "O"


def test_category_is_taken_on_a_future_race_day():  # A1, A3: 49 on 1 June 2061, so M40
    assert age_category(date(2012, 1, 15), FUTURE_RACE_DAY) == "M40"


def test_a_row_is_cleaned_on_the_race_day_it_is_given():  # A3 through the cleaning of one row
    row = {"reg_code": "REG-K00991", "name": "Mobrexa Zindrup", "birth_date": "1960-03-01",
           "event": "EV-26A", "bib": "BIB-A0991"}
    assert clean_registration(row, PAST_RACE_DAY)["category"] == "M40"


@pytest.mark.parametrize("function", [age_category, clean_registration])
def test_the_race_day_has_no_default(function):  # no hidden clock: the caller must say which day
    assert inspect.signature(function).parameters["event_day"].default is inspect.Parameter.empty
