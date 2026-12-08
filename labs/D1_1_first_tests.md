---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "1.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_1_first_tests.html"
---

# Lab 1.1 · First tests for an untested cleaning function (part 1 of 3)

With the assistant off, turn rules T1, T3 and T4 of the finish-time specification into first tests that can fail

Day 1 · Session 1: Tests as executable specification

### Goal

The first tests of `regtidy`: rules T1, T3 and T4 of the finish-time specification as pytest tests whose expected values you worked out by hand, each able to fail.

## What you need

- The course folder, uv and git (the setup check of Day 1)
- The lab's folder, written by the kit: the library as the organiser has it, with no tests
- AI policy: **off** for this whole lab. The expected values must come from the rules, and only you can say whether they do

### Start the lab; run pytest on the empty suite 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 1.1
cd ../regtidy-labs/1.1/regtidy
uv run pytest
```

pytest finds no test and exits with code 5. An empty suite is not a passing suite.

### Read rules T1 to T6; list the cases that should work 5 min

Open `src/regtidy/times.py`. The rules are at the top. On paper, list at least five inputs that the rules accept and the number of seconds each should give. Work each number out by hand.

### Write tests for T1: hours, minutes and spaces 10 min

Create `tests/test_times.py`. One test per case, a name that reads as the rule, one assert each:

```python
# file: tests/test_times.py
from regtidy.times import parse_finish_time

def test_hours_minutes_seconds_is_read_as_seconds():  # T1
    assert parse_finish_time(...) == ...
```

Cover a time with hours, a time without hours, and spaces around the text.

### Write tests for T3 and T4: Arabic-Indic digits, DNF and DNS 8 min

For T3 copy the digits ٠ to ٩ from the rule text if your keyboard has no Arabic layout. For T4 test both words and both cases of letters.

### Run the check: your tests against three broken copies 6 min

```bash
# file: terminal
uv run pytest -q                       # in the lab folder
uv run labs/kit/lab.py check 1.1       # in the course folder (a second terminal)
```

The check runs your tests on the library as it is (they must pass) and on three copies in which one rule is broken (at least two must be caught). If a copy is not caught, read its name and add the case that would have caught it.

### Commit the tests 3 min

```bash
# file: terminal
git add tests
git commit -m "Test rules T1, T3 and T4 of parse_finish_time"
```

### ✱ Stretch

Name one test as a sentence of the specification and ask a neighbour which rule it checks, without showing them the rule.

## Check yourself

1. Where did each expected number in your tests come from?
2. Which of your tests would still pass if `parse_finish_time` always returned 2467?
3. Which rules have no test yet, and why are they the ones left?
