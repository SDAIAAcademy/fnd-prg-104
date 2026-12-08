---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "2.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_1_partitions.html"
---

# Lab 2.1 · Hunt seeded defects with partition and boundary cases (part 1 of 2)

From rules A1 to A4, draw the partitions and boundaries of the age categories on race day, write a case for each, and find the seeded defect they expose

Day 2 · Session 1: Partitions and boundary values

### Goal

The partitions and boundaries of the age categories on race day, drawn from rules A1 to A4, one test per partition and per boundary, each naming its rule; and the seeded defect they expose, recorded against its rule.

## What you need

- The lab's folder: the library with the reference tests of Day 1, and an empty `defects.md`
- Paper, for the partition line
- AI policy: **off** for the partition line and the first cases; **tutor** afterwards, for ideas of more cases

### Start the lab and read section A of the specification 4 min

```bash
# file: terminal
uv run labs/kit/lab.py start 2.1       # in the course folder
cd ../regtidy-labs/2.1/regtidy
```

Rules A1 to A4 are at the top of `src/regtidy/dates.py`. The race day is a date you pass in: use 20 November 2026.

### Draw the partition table with its boundaries 8 min

Draw the line of ages on race day: which partitions, which category each gives, which are refused. Mark every edge and write the two ages on either side of it. Add the birthday rule A1: the day itself and the day after.

### Write one test per partition and per boundary 12 min

In `tests/test_categories.py`. A helper that makes a birth date a whole number of years before race day keeps each case to one line. Put the rule's label on each test:

```python
# file: tests/test_categories.py
from datetime import date

from regtidy.dates import age_category

RACE_DAY = date(2026, 11, 20)

def born_years_before(years):
    return date(RACE_DAY.year - years, RACE_DAY.month, RACE_DAY.day)

def test_seventeen_is_junior():  # A3, top of J
    assert age_category(born_years_before(17), RACE_DAY) == ...
```

### Run them and trace each failure to its rule in defects.md 6 min

For each failing test, one row in `defects.md`: the test, the input, what the rule expects, what the code gave, the rule. Do not fix the code: this lab hunts; the fix comes with the next start.

### Run the check 5 min

```bash
# file: terminal
uv run labs/kit/lab.py check 2.1       # in the course folder
```

The check runs your cases on the library as the specification describes it (they must pass), on the seeded defect and on three other broken boundaries (two must be caught). The outcome's bar is two of the three seeded defects over Labs 2.1 and 2.2: if your cases here miss this lab's defect, the check counts Lab 2.2's as well.

### ✱ Stretch

Add the cases of rule A2, a runner born on 29 February, on both sides of the birthday in a year that is not a leap year.

## Check yourself

1. How many partitions does rule A3 with A4 make, and how many boundaries?
2. Which of your cases sit inside a partition, and could you remove one without losing a boundary?
3. Which rule does the defect break, and which side of which edge did it move?
