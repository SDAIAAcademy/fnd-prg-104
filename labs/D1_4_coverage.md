---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "1.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_4_coverage.html"
---

# Lab 1.4 · First tests for an untested cleaning function (part 3 of 3)

Measure the line and branch coverage of the first tests, raise it to 100%, then find the defect that 100% still hides

Day 1 · Session 4: What coverage hides

### Goal

The line and branch coverage of the first tests measured, `times.py` brought to 100%, and the defect that 100% still hid found at a boundary, fixed and kept under test.

## What you need

- The lab's folder: the library with the reference tests of Labs 1.1 to 1.3
- coverage.py, already in the lab's locked environment
- AI policy: **off** for your first new test; **tutor** afterwards

### Start the lab and run the tests under coverage 5 min

```bash
# file: terminal
uv run labs/kit/lab.py start 1.4       # in the course folder
cd ../regtidy-labs/1.4/regtidy
uv run coverage run -m pytest -q
uv run coverage report -m
```

### Read the missing lines and branches 5 min

For `times.py`, open each line number in the Missing column. Write down which function it belongs to and what input would run it.

### Add tests until times.py reaches 100% 8 min

In `tests/test_pace.py`, add tests for `pace_per_km` and `format_time` with values worked out by hand. Rerun the two coverage commands after each test.

### Turn on branch coverage and read the report again 4 min

```bash
# file: terminal
uv run coverage run --branch -m pytest -q
uv run coverage report -m
```

### Test the pace at its rounding boundary and fix it 9 min

A pace is rounded to the nearest second. Pick a total time whose seconds per kilometre fall just below a whole minute, and one just above. Write the expected paces by hand, run the tests, and fix `pace_per_km` if one fails.

### Write coverage.md and run the check 4 min

In `coverage.md`: the coverage of `times.py` at the start, what was missing, what reached 100%, and what 100% did not show.

```bash
# file: terminal
uv run labs/kit/lab.py check 1.4       # in the course folder
```

### ✱ Stretch

Run coverage on the whole library and name the module whose untested lines worry you most, and why.

## Check yourself

1. Which test took `times.py` to 100%, and was the pace defect still there at that moment?
2. What did branch coverage add to the line report here?
3. Would a coverage target of 100% for the whole library have found the defect?
