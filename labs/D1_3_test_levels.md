---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "1.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_3_test_levels.html"
---

# Lab 1.3 · Addition: five reported defects, sorted by test level

Addition to the entry's labs: sort five reported pipeline defects by the cheapest test level that catches each, then test two of them

Day 1 · Session 3: Test levels and their costs

### Goal

For each of five defects reported against the nightly results pipeline, the cheapest test level that catches it and why; then a unit test and an integration test that fail on two of them.

> **An addition.** This lab is not one of the catalog entry's lab lines; it is added to practise outcome LO1 before the supervised check.

## What you need

- The lab's folder: the library as it was when the five defects were reported, with `issues.md` and an empty `levels.md`
- The fake results service in `tests/fakes/`, for the stretch
- AI policy: **tutor**. An assistant may explain a piece of code; the levels are your judgement

### Start the lab and read the five issues 4 min

```bash
# file: terminal
uv run labs/kit/lab.py start 1.3       # in the course folder
cd ../regtidy-labs/1.3/regtidy
```

Read `issues.md`. Each issue has exactly one cause in this version of the library.

### Find the cause of each issue in the code 8 min

Follow the data through `pipeline.py`: the registration file, the results service, the join, the command line. For each issue, note the file and the line where it goes wrong.

### Write the level and the reason for each in levels.md 6 min

Decide by where the defect lives: inside one function (unit), at a boundary with a file or a service (integration), in the wiring of the whole program (end-to-end). One line each, in the form the file shows.

### Write a unit test for R1 or R2 5 min

In `tests/test_issues.py`, a test of the one function involved, with the input from the issue and the expected value worked out by hand. It must fail on this version.

### Write an integration test for R4 with a temporary file 5 min

Use pytest's `tmp_path` fixture: write a clean row with an Arabic name through `write_clean`, read the file back as UTF-8, compare the name.

```python
# file: tests/test_issues.py
def test_clean_file_reads_back_as_utf8(tmp_path):
    target = tmp_path / "clean.csv"
    ...
```

### Run the check 2 min

```bash
# file: terminal
uv run labs/kit/lab.py check 1.3       # in the course folder
```

It compares `levels.md` with the key (four of five is the course's bar), checks that at least two of your tests fail on this version, and that they pass on the fixed library.

### ✱ Stretch

Write the end-to-end test for R5: start the fake results service, run `pipeline.main` with the arguments of a 10 km race and the service's address, and read the pace column of the table it writes.

## Check yourself

1. Which issue looked like an end-to-end problem from its symptom, but lives inside one function?
2. Why can a stub that you write yourself miss R3?
3. What would the failure message of an end-to-end test for R1 tell you about where to look?
