# /// script
# requires-python = ">=3.11"
# dependencies = ["pytest>=8.4", "coverage>=7.10"]
# ///
"""Run the parallel examples the slides quote, and print what the slides show.

    uv run labs/_tools/slide_examples.py [day]

The slides teach with functions of another desk of the organiser (the volunteer desk and the
kit store), never with the functions the labs test, so no slide gives a lab's answer. Each
example is written to a temporary folder and run for real with pytest and coverage.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

SHIFTS = '''
import re

def shift_minutes(text):
    """Length of a volunteer shift written "2h 30m", "2h" or "45m", in minutes.

    S1. Hours and minutes, either one or both, in that order.
    S2. Minutes are 0 to 59.
    S3. A shift is at most 12 hours.
    S4. Anything else raises ValueError.
    """
    match = re.fullmatch(r"\\s*(?:(\\d+)h)?\\s*(?:(\\d+)m)?\\s*", text)
    if not match or not any(match.groups()):
        raise ValueError(f"not a shift length: {text!r}")
    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    total = hours * 60 + minutes
    if total > 12 * 60:
        raise ValueError(f"longer than 12 hours: {text!r}")
    return total

def boxes_needed(bags, per_box):
    """Boxes needed to pack the kit bags, per_box bags to a box."""
    return bags // per_box + 1
'''

TESTS_DAY1 = '''
import pytest
from shifts import shift_minutes, boxes_needed

def test_hours_and_minutes():
    assert shift_minutes("2h 30m") == 150

def test_minutes_only():
    assert shift_minutes("45m") == 45

def test_seventy_minutes_is_out_of_range():   # S2: fails, the code accepts it
    with pytest.raises(ValueError):
        shift_minutes("1h 70m")

def test_boxes_for_ninety_bags():
    assert boxes_needed(90, 25) == 4
'''

TESTS_BOUNDARY = '''
from shifts import boxes_needed

def test_boxes_for_an_exact_multiple():
    assert boxes_needed(100, 25) == 4
'''


def run(args, cwd):
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "PYTHONPATH")}
    env["PYTHONPATH"] = str(cwd)
    done = subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, env=env)
    return done.stdout + done.stderr


def day1() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "shifts.py").write_text(textwrap.dedent(SHIFTS), encoding="utf-8")
        (folder / "test_shifts.py").write_text(textwrap.dedent(TESTS_DAY1), encoding="utf-8")
        print("== pytest on the shift tests (one fails on purpose)")
        out = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_shifts.py"], folder)
        print("\n".join(line for line in out.splitlines() if line.strip())[-1500:])
        print("== coverage of shifts.py with the passing tests only")
        run(["-m", "coverage", "run", "--branch", "-m", "pytest", "-q", "-p", "no:cacheprovider",
             "test_shifts.py", "-k", "not seventy"], folder)
        print(run(["-m", "coverage", "report", "-m", "--include=shifts.py"], folder))
        (folder / "test_boundary.py").write_text(textwrap.dedent(TESTS_BOUNDARY), encoding="utf-8")
        print("== the exact multiple, at 100% coverage")
        out = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_boundary.py"], folder)
        print("\n".join(line for line in out.splitlines() if "assert" in line or "passed" in line or "failed" in line))


SHIRTS = '''
def shirt_size(chest_cm):
    """The kit store's shirt size for a chest measurement in whole centimetres.

    K1. 70 to 91: S. 92 to 99: M. 100 to 107: L. 108 to 120: XL.
    K2. Below 70 or above 120 raises ValueError: no shirt is stocked.
    """
    if chest_cm < 70 or chest_cm > 120:
        raise ValueError(f"no shirt for {chest_cm} cm")
    if chest_cm < 92:
        return "S"
    if chest_cm <= 100:
        return "M"
    if chest_cm < 108:
        return "L"
    return "XL"
'''

TESTS_SHIRTS = '''
import pytest
from shirts import shirt_size

@pytest.mark.parametrize("chest, size", [
    pytest.param(70, "S", id="K1-lowest-S"),
    pytest.param(91, "S", id="K1-top-of-S"),
    pytest.param(92, "M", id="K1-bottom-of-M"),
    pytest.param(99, "M", id="K1-top-of-M"),
    pytest.param(100, "L", id="K1-bottom-of-L"),
    pytest.param(107, "L", id="K1-top-of-L"),
    pytest.param(108, "XL", id="K1-bottom-of-XL"),
    pytest.param(120, "XL", id="K1-top-of-XL"),
])
def test_size(chest, size):
    assert shirt_size(chest) == size

@pytest.mark.parametrize("chest", [69, 121], ids=["K2-below", "K2-above"])
def test_no_shirt(chest):
    with pytest.raises(ValueError):
        shirt_size(chest)
'''


def day2() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "shirts.py").write_text(textwrap.dedent(SHIRTS), encoding="utf-8")
        (folder / "test_shirts.py").write_text(textwrap.dedent(TESTS_SHIRTS), encoding="utf-8")
        print("== the shirt-size table (one boundary is wrong on purpose)")
        out = run(["-m", "pytest", "-v", "-p", "no:cacheprovider", "test_shirts.py"], folder)
        print("\n".join(line for line in out.splitlines() if "::" in line or "passed" in line or "assert" in line))


STOCK = '''
import json
import time
import urllib.error
import urllib.request

def stock_level(item, base_url, opener=urllib.request.urlopen, sleep=time.sleep):
    """The kit store's stock of one item from its stock service; a 503 is retried once after 1 s."""
    for attempt in (1, 2):
        try:
            with opener(f"{base_url}/stock/{item}", timeout=5) as answer:
                return json.loads(answer.read())["count"]
        except urllib.error.HTTPError as problem:
            if problem.code == 503 and attempt == 1:
                sleep(1)
                continue
            raise
'''

TESTS_STOCK = '''
import io
import urllib.error
from stock import stock_level

def flaky_opener():
    answers = [503, b'{"count": 12}']
    def opener(url, timeout):
        answer = answers.pop(0)
        if answer == 503:
            raise urllib.error.HTTPError(url, 503, "busy", {}, None)
        return io.BytesIO(answer)
    return opener

def test_retry_waiting_for_real():
    assert stock_level("bottle", "http://stock.test.invalid", opener=flaky_opener()) == 12

def test_retry_with_a_stand_in_pause():
    pauses = []
    assert stock_level("bottle", "http://stock.test.invalid", opener=flaky_opener(), sleep=pauses.append) == 12
    assert pauses == [1]
'''


def day3() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "stock.py").write_text(textwrap.dedent(STOCK), encoding="utf-8")
        (folder / "test_stock.py").write_text(textwrap.dedent(TESTS_STOCK), encoding="utf-8")
        print("== the kit store's retry, with a real pause and with a stand-in")
        out = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "--durations=2", "--durations-min=0", "test_stock.py"], folder)
        print("\n".join(line for line in out.splitlines() if "call" in line or "passed" in line))


DAYS = {"1": day1, "2": day2, "3": day3}

if __name__ == "__main__":
    for day in (sys.argv[1:] or sorted(DAYS)):
        DAYS[day]()
