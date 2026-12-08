---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "2.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_4_regressions.html"
---

# Lab 2.4 · Addition: three bug reports, three regression tests

Addition to the entry's labs: for each of three bug reports, write the smallest test that fails, fix the code, and keep the test

Day 2 · Session 4: Regression tests from bug reports

### Goal

For each of three bug reports from the registration desks, the smallest test that fails for the reported reason, the fix, and the test kept in `tests/test_regressions.py`.

> **An addition.** This lab is not one of the catalog entry's lab lines; it practises the entry's topic "regression tests from bug reports".

## What you need

- The lab's folder: the library with the reference tests up to Lab 2.3, and `bugs.md`
- AI policy: **tutor**. An assistant may explain a traceback; the tests and the fixes are yours

### Start the lab and read the three bug reports 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 2.4       # in the course folder
cd ../regtidy-labs/2.4/regtidy
```

### Bug 1: the failing test, then the fix 8 min

Write the smallest file that reproduces BR-1 in `tmp_path` (one data row is enough), and a test that fails for that reason. Read the failure. Then fix the code, run the test, run the whole suite, and commit.

### Bug 2: the failing test, then the fix 8 min

BR-2 needs no file: one call is enough. Which rules say what the answer should be?

### Bug 3: the failing test, then the fix 7 min

BR-3 is about one bad row stopping a whole file. Rule F3 says what should happen to that row and to the others.

### Run the check and commit 4 min

```bash
# file: terminal
uv run labs/kit/lab.py check 2.4       # in the course folder
```

The check runs your three regression tests on the code as it was before your fixes: all three must fail there, and the whole suite must pass now.

### ✱ Stretch

Rename each test after the behaviour it protects, not the bug number, keep the bug number in a comment, and say why that ages better.

## Check yourself

1. Did each of your tests fail for the reported reason, or for another one?
2. Which report was about the shape of a file rather than its values?
3. What will these three tests do the next time someone edits `records.py`?
