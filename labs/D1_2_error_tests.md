---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "1.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_2_error_tests.html"
---

# Lab 1.2 · First tests for an untested cleaning function (part 2 of 3)

Test the error rules T2, T5 and T6 with pytest.raises, one reason per test, find the defect the library hides, fix it and keep the test

Day 1 · Session 2: Reading failures and testing errors

### Goal

Tests for what `parse_finish_time` must refuse (rules T2, T5 and T6), one reason per test; the defect they expose, fixed; and the test kept.

## What you need

- The lab's folder: the library with the reference tests of Lab 1.1, so your own Lab 1.1 is not needed
- AI policy: **off** for the tests you write first. Once they are written, an assistant may explain an error message to you

### Start the lab and run the suite 2 min

```bash
# file: terminal
uv run labs/kit/lab.py start 1.2       # in the course folder
cd ../regtidy-labs/1.2/regtidy
uv run pytest -q
```

### Write tests for T5 and T6: text that is not a time, and zero 8 min

Create `tests/test_times_errors.py`. Each test checks one refusal with `pytest.raises(ValueError)`:

```python
# file: tests/test_times_errors.py
import pytest

from regtidy.times import parse_finish_time

def test_a_dot_instead_of_a_colon_is_refused():  # T5
    with pytest.raises(ValueError):
        parse_finish_time(...)
```

Add a test that the message repeats the text it was given, with `match=`.

### Write tests for T2: minutes and seconds out of range 7 min

T2 has three parts: minutes 00 to 59, seconds 00 to 59, two digits each. One test per part. Run the suite.

### Read the failure and fix parse_finish_time 8 min

If a test fails, read the report from the bottom up: the test's name, the line marked `>`, the line starting with `E`. Find the rule it stands for and the line of `times.py` that should enforce it. Change the code, not the test, and run the whole suite again.

### Run the check and commit 5 min

```bash
# file: terminal
uv run labs/kit/lab.py check 1.2       # in the course folder
git add tests src                      # in the lab folder
git commit -m "Test the error rules of parse_finish_time and enforce T2"
```

The check runs your error tests on the library as it was before your fix: they must fail there.

### ✱ Stretch

Make the error message name the rule that was broken ("T2: seconds out of range"), and test the message with `match=`.

## Check yourself

1. Which rule did the library not enforce, and which test showed it?
2. What would have happened to that defect if you had changed the test instead of the code?
3. How many reasons to fail does each of your tests have?
