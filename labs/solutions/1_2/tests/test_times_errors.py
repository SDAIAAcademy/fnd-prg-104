"""Error cases of parse_finish_time: rules T2, T5 and T6 (lab 1.2). One reason per test."""

import pytest

from regtidy.times import parse_finish_time


def test_sixty_seconds_is_out_of_range():  # T2: the defect this lab found
    with pytest.raises(ValueError):
        parse_finish_time("41:60")


def test_sixty_minutes_is_out_of_range():  # T2
    with pytest.raises(ValueError):
        parse_finish_time("1:60:00")


def test_a_single_digit_for_minutes_is_refused():  # T2
    with pytest.raises(ValueError):
        parse_finish_time("1:2:03")


def test_a_dot_instead_of_a_colon_is_refused():  # T5
    with pytest.raises(ValueError):
        parse_finish_time("41.07")


def test_the_message_repeats_the_text():  # T5
    with pytest.raises(ValueError, match="'fast'"):
        parse_finish_time("fast")


def test_an_empty_text_is_refused():  # T5
    with pytest.raises(ValueError):
        parse_finish_time("")


def test_zero_is_refused():  # T6
    with pytest.raises(ValueError):
        parse_finish_time("0:00:00")
