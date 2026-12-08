"""First tests for parse_finish_time: rules T1, T3 and T4 of the specification (lab 1.1)."""

from regtidy.times import parse_finish_time


def test_hours_minutes_seconds_is_read_as_seconds():  # T1
    assert parse_finish_time("1:02:03") == 3723


def test_minutes_and_seconds_without_hours():  # T1
    assert parse_finish_time("41:07") == 2467


def test_spaces_around_the_time_are_ignored():  # T1
    assert parse_finish_time("  41:07 ") == 2467


def test_two_digit_hours():  # T2
    assert parse_finish_time("10:00:01") == 36001


def test_arabic_indic_digits_count_as_digits():  # T3
    assert parse_finish_time("٤١:٠٧") == 2467


def test_dnf_gives_none():  # T4
    assert parse_finish_time("DNF") is None


def test_dns_in_small_letters_gives_none():  # T4
    assert parse_finish_time("dns") is None
