---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "3.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_1_files_and_clock.html"
---

# Lab 3.1 · Isolate file, clock and network dependencies (part 1 of 2)

Test the file code on files in a temporary folder, and pass the race day to age_category instead of reading the clock

Day 3 · Session 1: Test doubles for files and the clock

### Goal

Tests of the registration file code that write their own small files in a temporary folder, and an `age_category` that takes the race day as an argument, so its tests give the same answer on any day they run.

## What you need

- The lab's folder: the library with the reference work of Days 1 and 2, and `dependencies.md`
- AI policy: **off** for your first test of each kind (file and clock); **tutor** afterwards, for ideas of more cases

### Find every place the code touches a file or the clock 5 min

```bash
# file: terminal
uv run labs/kit/lab.py start 3.1       # in the course folder
cd ../regtidy-labs/3.1/regtidy
git grep -n -e "open(" -e "today" -e "environ" -e "urlopen" -- src
```

Fill one row of `dependencies.md` per place: where, what it depends on, and how a test can control it.

### Test read_registrations with and without a byte-order mark 7 min

In a new `tests/test_files.py`, write a two-line file into `tmp_path` once with `encoding="utf-8-sig"` and once with `"utf-8"`. Rule F1 says both read the same; which column would the mark stick to if it were not removed?

### Test clean_file in a temporary folder, rejected rows included 8 min

Rule F2 asks for no byte-order mark in the clean file and the rows in the order they were read; F3 says what happens to a row that cannot be cleaned. Read the clean file back as bytes or text and assert each rule. Codes and pseudo-names only.

### Make the race day a required argument and update the callers 8 min

`age_category` reads today's date when no race day is given. Remove the default (and the call to the clock) from `age_category`, `clean_registration` and `clean_file`, then run the suite: every call that relied on the default now fails, and tells you where to pass the day. Add a test with a race day far in the past or the future, so a version that reads the clock gives another category.

### Run the suite and the check 7 min

```bash
# file: terminal
uv run pytest -q
uv run labs/kit/lab.py check 3.1       # in the course folder
```

The check runs your suite on broken copies: one that takes the category on today's date, one that writes the clean file with a mark, and two more of the file rules. Commit when it passes.

### ✱ Stretch

Write the clock test with `monkeypatch` instead of an argument (replace the module's `date` with a class whose `today()` returns a fixed day), and say which design you would keep.

## Check yourself

1. On which days of the year would the old tests of Day 2 have caught a version that reads the clock, and on which would they not?
2. Where did your test files live while the tests ran, and who removed them?
3. Which of the places in `dependencies.md` are left for Lab 3.2?
