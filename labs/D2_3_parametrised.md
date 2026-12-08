---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "2.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_3_parametrised.html"
---

# Lab 2.3 · Addition: one table of cases, one parametrised test

Addition to the entry's labs: turn the case tables of labs 2.1 and 2.2 into parametrised tests with readable ids, and share a small registration file through a fixture

Day 2 · Session 3: Fixtures and parametrised tests

### Goal

The case tables of Labs 2.1 and 2.2 as parametrised tests with readable ids, and a small registration file shared through a fixture by two tests of `clean_file`.

> **An addition.** This lab is not one of the catalog entry's lab lines; it practises the fixtures and parametrised tests of the entry's topic list.

## What you need

- The lab's folder: the reference tests of Labs 2.1 and 2.2, with the seeded defects fixed
- AI policy: **tutor**. An assistant may explain the parametrize syntax; the table is yours

### Start the lab and run the suite 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 2.3       # in the course folder
cd ../regtidy-labs/2.3/regtidy
uv run pytest -q
```

### Rewrite the age cases as one parametrised test with ids 9 min

In `tests/test_categories.py`, replace the one-case tests with one test and a table. Give each row an id that names the rule and the case:

```python
# file: tests/test_categories.py
@pytest.mark.parametrize("age, category", [
    pytest.param(17, "J", id="A3-top-of-J-17"),
    ...
])
def test_category_on_race_day(age, category):
    assert age_category(born_years_before(age), RACE_DAY) == category
```

Run `uv run pytest -v tests/test_categories.py` and read the ids.

### Rewrite the date and name cases the same way 9 min

One table for dates that are read, one for dates that are refused, one for printed names, one for names that share a key. Keep the rule in every id.

### Write a fixture that writes a small registration file in a temporary folder 9 min

In `tests/conftest.py`, a fixture `registration_file` that uses `tmp_path` to write four rows with a byte-order mark (rule F1): two that clean, two that are rejected. Codes and pseudo-names only.

### Use it in two tests of clean_file and run the check 5 min

In `tests/test_clean_file.py`: one test of the counts read, written and rejected, one of the clean rows' names and categories.

```bash
# file: terminal
uv run labs/kit/lab.py check 2.3       # in the course folder
```

### ✱ Stretch

Move a second fixture into `conftest.py` (the race day, for example) and use it from two test files.

## Check yourself

1. How many test results does pytest report now, compared with the start, and why?
2. Which id would tell a reader, without opening the file, which rule broke?
3. Where does the fixture's file live during the test, and what happens to it afterwards?
