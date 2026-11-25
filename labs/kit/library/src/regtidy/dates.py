"""Birth dates, ages and age categories.

The organiser's specification, section D (dates):

D1. A date is written "YYYY-MM-DD" or "DD/MM/YYYY" (day first, as the registration form asks).
D2. Spaces around it are ignored. Arabic-Indic digits count as the digits 0 to 9.
D3. A date that does not exist (31 April, 29 February outside a leap year) raises ValueError.
D4. A year before 1900 raises ValueError. A year from 1300 to 1500 gets the message
    "looks like a Hijri year": the library reads Gregorian dates only (a known limit).
D5. An empty or missing date (None, "", spaces) raises MissingValue, a kind of ValueError.

Section A (ages and categories):

A1. The age that counts is the age on race day, in whole years; a runner whose birthday is on
    race day has already reached the new age.
A2. A runner born on 29 February reaches a new age on 1 March in years that are not leap years.
A3. Categories by age on race day: "J" 12 to 17, "O" 18 to 39, "M40" 40 to 49, "M50" 50 and over.
A4. Under 12 on race day raises ValueError: the races are for 12 and over.
"""

from __future__ import annotations

import calendar
import re
from datetime import date

_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_DAY_FIRST = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")
_DAYS_IN_MONTH = [31, 28, 31, 31, 31, 30, 31, 31, 30, 31, 30, 31]


class MissingValue(ValueError):
    """A required value is empty or missing."""


def parse_date(text: str | None) -> date:
    """Read a birth date written by a runner (rules D1 to D5)."""
    if text is None or not text.strip():
        raise MissingValue("the date is missing")
    cleaned = text.strip().translate(_ARABIC_DIGITS)
    match = _ISO.match(cleaned)
    if match:
        year, month, day = (int(g) for g in match.groups())
    else:
        match = _DAY_FIRST.match(cleaned)
        if not match:
            raise ValueError(f"not a date: {text!r}")
        day, month, year = (int(g) for g in match.groups())
    if 1300 <= year <= 1500:
        raise ValueError(f"looks like a Hijri year, which is not supported: {text!r}")
    if year < 1900:
        raise ValueError(f"year out of range: {text!r}")
    if not 1 <= month <= 12:
        raise ValueError(f"no such month: {text!r}")
    last = 29 if month == 2 and calendar.isleap(year) else _DAYS_IN_MONTH[month - 1]
    if not 1 <= day <= last:
        raise ValueError(f"no such day: {text!r}")
    return date(year, month, day)


def age_on(birth: date, day: date) -> int:
    """Age in whole years on a given day (rules A1 and A2)."""
    birthday_passed = (day.month, day.day) >= (birth.month, birth.day)
    return day.year - birth.year - (0 if birthday_passed else 1)


def age_category(birth: date, event_day: date | None = None) -> str:
    """The age category on race day (rules A3 and A4). Without a race day, today is used."""
    day = event_day or date.today()
    age = age_on(birth, day)
    if age < 12:
        raise ValueError(f"under 12 on race day: {birth.isoformat()}")
    if age < 18:
        return "J"
    if age > 40 and age < 50:
        return "M40"
    if age >= 50:
        return "M50"
    return "O"
