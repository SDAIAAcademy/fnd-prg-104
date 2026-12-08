---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "2.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_2_text_cases.html"
---

# Lab 2.2 · Hunt seeded defects with partition and boundary cases (part 2 of 2)

Design cases for date rules D1 to D5 and name rules N1 to N7, from empty values to Arabic variants and mixed script, and expose the seeded defects

Day 2 · Session 2: Empty, missing and mixed-script text

### Goal

Cases for the date rules D1 to D5 and the name rules N1 to N7, from empty and missing values to Arabic-Indic digits, diacritics, alef forms and mixed script, each naming its rule; and the seeded defects they expose, recorded against their rules.

## What you need

- The lab's folder: the library with the reference tests up to Lab 2.1 and its defect fixed, and an empty `defects.md`
- AI policy: **off** for the partition table and the first cases; **tutor** afterwards
- The names in this course are pseudo-names made of invented words that are not real names. Use them, or make up your own the same way; never a real person's name

### Start the lab and read sections D and N 4 min

```bash
# file: terminal
uv run labs/kit/lab.py start 2.2       # in the course folder
cd ../regtidy-labs/2.2/regtidy
```

Section D is at the top of `src/regtidy/dates.py`, section N at the top of `src/regtidy/names.py`.

### Draw the partition table for dates 6 min

On paper: the two written forms, the digits, the spaces, the dates that do not exist, the month ends, the years, and the three kinds of nothing (None, empty, spaces). Mark which raise ValueError and which raise MissingValue.

### Write the date cases, each traced to its rule 8 min

In `tests/test_dates.py`, one test per case with the rule's label. Test the last day of each month length you choose from both sides.

### Write the name cases in Arabic, English and both 10 min

In `tests/test_names.py`: missing names, spaces, diacritics, the tatweel, Latin capitals, digits in both scripts, a mixed-script name, and for `name_key` every variant rule N6 lists. If your keyboard cannot type a character, copy it from the rule text or write an escape such as `"ـ"`.

```python
# file: tests/test_names.py
from regtidy.names import name_key, normalise_name

def test_tatweel_is_removed():  # N3
    assert normalise_name("قرطـيز") == ...
```

### Record the defects in defects.md and run the check 7 min

```bash
# file: terminal
uv run pytest -q tests/test_dates.py tests/test_names.py
uv run labs/kit/lab.py check 2.2       # in the course folder
```

One row per failing test in `defects.md`, with its rule. The check runs your cases on the library as the specification describes it (they must pass), on each seeded defect, and on three other broken rules. The outcome's bar is two of the three seeded defects over Labs 2.1 and 2.2: if your cases here expose fewer than two, the check counts Lab 2.1's as well.

### ✱ Stretch

Find a name the rules do not decide (a hyphen, an apostrophe, a single letter), and write the question you would send to the operations lead.

## Check yourself

1. Which of your cases would a developer who only writes English names never have thought of?
2. Why can a defect in a date table show as a real date refused, rather than a false date accepted?
3. What does the library tell a runner whose birth date is written in the Hijri calendar, and where is that limit written?
