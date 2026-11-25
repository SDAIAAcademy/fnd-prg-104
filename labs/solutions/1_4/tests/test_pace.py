"""format_time and pace_per_km: what full line coverage still missed (lab 1.4)."""

from regtidy.times import format_time, pace_per_km


def test_format_time_under_an_hour_has_no_hours():  # the branch line coverage did not ask for
    assert format_time(2467) == "41:07"


def test_pace_of_a_round_time():  # this test alone gives times.py full line coverage
    assert pace_per_km(3000, 10) == "5:00"


def test_pace_that_rounds_up_to_a_whole_minute():  # the boundary: 299.6 seconds per km
    assert pace_per_km(2996, 10) == "5:00"


def test_pace_just_below_the_boundary():
    assert pace_per_km(2994, 10) == "4:59"
