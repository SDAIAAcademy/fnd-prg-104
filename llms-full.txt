---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/"
---

# Software Testing, Code Review and Documentation

Make a small Python library trustworthy: tests designed from its specification, reviews that find real issues, documentation a stranger can follow and a release checked on every change

Participants take a small, untested data-cleaning library and make it trustworthy. They write unit and integration tests, design cases from a specification, isolate files, time and network calls with fixtures and test doubles, review each other's pull requests against a checklist, write a README and reference documentation, and package the library so it installs and passes its tests in a clean environment. Property and mutation testing and the verification of agent-written code follow in DEV-SWE-204.

- **Audience:** Beginners. Graduates and career changers heading for analysis, data science, data engineering or AI engineering courses, and computing graduates whose degree did not require testing, version control or reproducible environments.
- **Prerequisites:** FND-PRG-101 Python Programming for Data and AI; FND-PRG-102 Command Line, Git and Reproducible Environments
- **Case study:** The running events organiser: A private company that organises public running races in one unnamed city, whose volunteers wrote regtidy, a small untested Python library that cleans race registrations and results: finish times, birth dates and age categories on race day, Arabic and English names, the registration file and paginated results from the timing contractor's web service. Every lab works on that library and on synthetic registrations of two races, with planted defects, a fake results service and two pull requests with seeded issues; runners appear only as codes and pseudo-names made of invented words, and people only as roles.

## Outcomes

- LO1 (Awareness): Distinguish unit, integration and end-to-end tests, and explain what each can and cannot show, given a data pipeline with five reported defects
- LO2 (Applied): Design test cases from a specification using equivalence partitions, boundary values and error cases, given a specification for normalising dates and Arabic and English names
- LO3 (Applied): Implement unit and integration tests with fixtures and test doubles for files, time and network calls, given the untested library and a fake web service
- LO4 (Applied): Review a pull request for correctness, tests, readability and security, and write actionable comments, given two pull requests with seeded issues, one written by a colleague and one by an assistant
- LO5 (Applied): Prepare a README and reference documentation, and package the library for installation, given the tested library and a standard project metadata file
- LO6 (Performance): Deliver a tested, reviewed and documented release with automated checks on every change, given a repository with continuous integration (CI)

## Day 1: What to test

Tests as a specification you can run, the cost of each test level, and what coverage hides

#### [day1#title] What to test

*SDAIA Academy · Software Testing, Code Review and Documentation*

Day 1: Tests as a specification you can run, the cost of each test level, and what coverage hides

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FND-PRG-104

#### [day1#agenda] What to test

*Today*

- **Session 1 · Tests as executable specification**: A rule of the specification becomes a test that passes, and fails when the rule is broken
- **Session 2 · Reading failures and testing errors**: Error rules are tested too, one reason per test, and a failure message tells you where to look
- **Session 3 · Test levels and their costs**: Unit, integration and end-to-end tests catch different defects at different costs
- **Session 4 · What coverage hides**: Coverage shows which lines ran, not whether their results were checked

#### [day1#setup-check] Three tools, and one command that proves they work

*Before the first lab*

- **uv** runs Python and the lab environments
- **git** keeps each lab folder's history
- **An editor** with a terminal beside it
- A network connection, for the first install of pytest

```bash
# file: terminal
uv --version        # 0.9 or later
git --version       # 2.40 or later
git clone <course repository> fnd-prg-104
cd fnd-prg-104
uv run labs/kit/lab.py list
```

> **Proof.** `lab.py list` prints sixteen labs. Every lab starts in its own folder, so a lab you miss never blocks the next one.

### Session 1: Tests as executable specification

#### [day1#s1] Tests as executable specification

*Session 1*

- Turn a written rule into a test with one assert
- Run a test suite with pytest and read its summary
- Show that a test can fail by breaking the code on purpose

#### [day1#untested-promise] An untested library is a promise nobody has checked

*The case*

- The running events organiser cleans every race's registrations and results with **regtidy**, a library its volunteers wrote
- It prints the names on the bibs, puts runners in age categories and builds the results table
- It has a specification, in its docstrings, and **no tests**

- **What a defect costs here.** A wrong category moves a runner off the podium; a name that prints badly reaches the runner's own bib; a results table that stops early leaves finishers out.

> **All synthetic.** Runners are codes such as `REG-K00412` and pseudo-names made of invented words; people in the case are roles.

#### [day1#rule-becomes-test] Each rule of a specification becomes a test you can run

*From rule to test*

- **The volunteer desk's rule S1.** A shift is written with hours and minutes, either one or both, in that order: `2h 30m`, `2h`, `45m`.

```python
# file: test_shifts.py
from shifts import shift_minutes

def test_hours_and_minutes():
    assert shift_minutes("2h 30m") == 150

def test_minutes_only():
    assert shift_minutes("45m") == 45
```

The expected value comes from the rule, worked out by hand: two hours and thirty minutes is 150 minutes.

#### [day1#anatomy-of-a-test] A test arranges an input, acts once and asserts one outcome

*Anatomy*

- **Arrange.** The input, written by hand, small enough to check in your head.
- **Act.** One call to the function under test.
- **Assert.** A plain `assert` on the result; pytest shows both sides when it fails.

- pytest finds files named `test_*.py` and functions named `test_*`
- The name says the behaviour: `test_minutes_only` reads as a line of the specification

#### [day1#run-pytest] One command runs every test and ends with one summary line

*Running*

```bash
# file: terminal
uv run pytest
..F.                                              [100%]
1 failed, 3 passed in 0.41s
```

- A dot is a test that passed; `F` a test that failed; `E` an error outside the assert
- The exit code is 0 only when everything passed: scripts and CI read that code

#### [day1#test-must-fail] A test that cannot fail proves nothing

*Trust*

1. **1 · Write the test** it passes on the code as it is
2. **2 · Break the code on purpose** change the line the rule depends on
3. **3 · Watch it fail** then undo the break

> **In the labs.** Each lab's check runs your tests on broken copies of the code. A test that passes on a broken copy did not test the rule.

#### [day1#first-tests-ai-off] The first tests of every lab are written with the assistant off

*AI policy*

- **AI-off.** The first tests in each lab and the supervised test-design check.
- **AI-tutor.** Ideas for more cases and feedback on documentation, once your own first tests exist.
- **AI-full.** The capstone. Generated code must pass review and be explained in the defence.

You cannot judge a generated test until you can write one: the expected values must come from the rule, and only you can say whether they do.

#### [day1#check-first-test] Which test checks rule S1 of the volunteer desk?

*Checkpoint*

**Question:** Rule S1: a shift is written with hours and minutes, either one or both, in that order. Which assert tests it?

- A. result = shift_minutes("2h"), then assert shift_minutes("2h") == result
- B. assert shift_minutes("2h") == 120
- C. assert shift_minutes("2h") is not None
- D. assert isinstance(shift_minutes("2h"), int)

#### [day1#lab-1-1] First tests for an untested cleaning function (part 1 of 3)

Lab 1.1 · 35 min

With the assistant off, turn rules T1, T3 and T4 of the finish-time specification into first tests that can fail

[D1_1_first_tests.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_1_first_tests.html)

- [ ] Start the lab; run pytest on the empty suite (3 min)
- [ ] Read rules T1 to T6; list the cases that should work (5 min)
- [ ] Write tests for T1: hours, minutes and spaces (10 min)
- [ ] Write tests for T3 and T4: Arabic-Indic digits, DNF and DNS (8 min)
- [ ] Run the check: your tests against three broken copies (6 min)
- [ ] Commit the tests (3 min)
- [ ] ✱ Stretch: Name one test as a sentence of the specification and ask a neighbour which rule it checks

### Session 2: Reading failures and testing errors

#### [day1#s2] Reading failures and testing errors

*Session 2*

- Test that bad input raises the right error with pytest.raises
- Keep one reason to fail per test
- Read a failure report and go from it to the defect

#### [day1#errors-are-rules] What the code refuses is part of the specification

*Errors are behaviour*

```python
# file: test_shifts.py
import pytest

def test_seventy_minutes_is_out_of_range():
    with pytest.raises(ValueError):
        shift_minutes("1h 70m")

def test_message_repeats_the_text():
    with pytest.raises(ValueError, match="'later'"):
        shift_minutes("later")
```

- `pytest.raises` passes only if that error is raised inside the block
- `match=` checks the message with a regular expression
- Rule S2 says minutes are 0 to 59; rule S4 says anything else raises

#### [day1#read-the-failure] The failure report names the test, the line and the difference

*Reading a failure*

```text
# file: terminal
____________ test_seventy_minutes_is_out_of_range ____________
    def test_seventy_minutes_is_out_of_range():
>       with pytest.raises(ValueError):
E       Failed: DID NOT RAISE ValueError
test_shifts.py:12: Failed
FAILED test_shifts.py::test_seventy_minutes_is_out_of_range
1 failed, 3 passed in 0.41s
```

"Did not raise" means the code accepted `1h 70m`: rule S2 is not enforced anywhere in `shift_minutes`.

#### [day1#failure-to-fix] Go from the failing test to the rule, then to the line

*From failure to fix*

1. **1 · Failure** which test, which input
2. **2 · Rule** which rule the test stands for
3. **3 · Line** where the code should enforce it
4. **4 · Rerun** this test, then the whole suite

> **What goes wrong.** Changing the test until it passes. If the rule and the test agree, the code is what changes.

#### [day1#one-reason] Give each test one reason to fail

*Small tests*

- **One test, five rules.** When it fails you know something is wrong, not what. The first failing assert hides the four after it.
- **Five tests, one rule each.** The name of the failing test is already the diagnosis, and every broken rule shows in the same run.

#### [day1#spec-is-oracle] Expected values come from the specification, never from the code

*The oracle*

- Work the answer out by hand from the rule, on an input small enough to check
- When the rule does not decide a case, the test cannot either: ask the owner of the rule
- Write the rule's label beside the test (`# S2`) so a reader can trace it

> **Tracing.** On Day 2 every case you design names its rule; that trace is the evidence the course asks for.

#### [day1#naming-tests] A test's name is the line of documentation people actually read

*Names*

- **`test_shift_2`.** A failure tells you nothing until you open the file.
- **`test_bad_input`.** A failure leaves the question: which bad input?
- **`test_seventy_minutes_is_out_of_range`.** A failure names the rule and the case at a glance.

#### [day1#exact-or-approx] Compare whole numbers exactly, and decimals with a tolerance

*Numbers*

```python
# file: test_kit.py
assert 0.1 + 0.2 == 0.3                    # fails: 0.30000000000000004
assert 0.1 + 0.2 == pytest.approx(0.3)     # passes
```

- Seconds and minutes in this course are whole numbers: compare them exactly
- Use `pytest.approx` only when the rule is about decimals, and state the tolerance it allows

#### [day1#keep-the-test] The test that found a defect stays in the suite

*After the fix*

- It fails if anyone brings the defect back
- It records, in code, a case somebody once got wrong
- Commit the test and the fix together, so history shows both

#### [day1#check-error-test] A test fails with "DID NOT RAISE ValueError". What next?

*Checkpoint*

**Question:** The kit store's rule says a box holds 1 to 40 bags. `test_fifty_per_box_is_refused` calls `boxes_needed(90, 50)` inside `pytest.raises(ValueError)` and fails with "DID NOT RAISE ValueError".

- A. Delete the pytest.raises block so the test passes
- B. Change the test to call boxes_needed(90, 40)
- C. Add more asserts to the same test until one of them passes
- D. Make the function refuse more than 40 with ValueError

#### [day1#lab-1-2] First tests for an untested cleaning function (part 2 of 3)

Lab 1.2 · 30 min

Test the error rules T2, T5 and T6 with pytest.raises, one reason per test, find the defect the library hides, fix it and keep the test

[D1_2_error_tests.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_2_error_tests.html)

- [ ] Start the lab and run the suite (2 min)
- [ ] Write tests for T5 and T6: text that is not a time, and zero (8 min)
- [ ] Write tests for T2: minutes and seconds out of range (7 min)
- [ ] Read the failure and fix parse_finish_time (8 min)
- [ ] Run the check and commit (5 min)
- [ ] ✱ Stretch: Make the error message name the rule that was broken, and test the message with match=

### Session 3: Test levels and their costs

#### [day1#s3] Test levels and their costs

*Session 3*

- Distinguish unit, integration and end-to-end tests by what they exercise
- Find where a reported defect lives in the code
- Choose the cheapest test level that catches a defect

#### [day1#three-levels] Unit, integration and end-to-end tests exercise different amounts of the system

*Test levels*

- **Unit.** **Exercises** one function, inputs written by hand. **Runs** in milliseconds. **A failure says** which rule, in which function.
- **Integration.** **Exercises** our code with a file, a service or another part. **Runs** in tens of milliseconds to seconds. **A failure says** two parts disagree at a boundary.
- **End-to-end.** **Exercises** the whole program, run as a user runs it. **Runs** in seconds or more. **A failure says** something somewhere is wrong.

#### [day1#where-the-defect-lives] The cheapest level that catches a defect is set by where the defect lives

*Choosing a level*

- **Inside one function.** A wrong formula, a missed case, a rounding slip: a **unit** test.
- **At a boundary.** Our code and a file, a service or another part disagree about a format or a contract: an **integration** test.
- **In the wiring.** Every part is right, but the program connects them wrongly: an **end-to-end** test.

#### [day1#kit-store-defects] Three defects at the kit store, three levels

*Worked example*

- **Unit.** **Reported:** 100 bags are given 5 boxes. **Lives in** the rounding inside `boxes_needed`.
- **Integration.** **Reported:** the packing list opens as one column in the warehouse's tool. **Lives in** the file format: semicolons where the tool expects commas.
- **End-to-end.** **Reported:** the nightly job packs yesterday's orders. **Lives in** the scheduler, which passes the wrong folder to a correct program.

#### [day1#what-each-cannot-show] Each level is blind to something

*Limits*

- **Unit tests** cannot show that the other side of a boundary expects something else
- **Integration tests** cannot show that the program wires the parts together wrongly
- **End-to-end tests** show that the output is wrong, rarely where

> **So.** Many unit tests, fewer integration tests at each real boundary, and a few end-to-end tests of the main journeys.

#### [day1#nightly-pipeline] The nightly results pipeline has two boundaries and one wiring

*The case*

1. **Registration file** read and cleaned
2. **Results service** pages of finish times
3. **Join and rank** by bib, within category
4. **Command line** race, day and distance

The file and the service are boundaries; the command line is the wiring; everything in between is functions.

#### [day1#fakes-keep-contracts] An integration test needs the other side, or a faithful fake of it

*Boundaries*

- The real timing service is not ours to call from a test
- The kit ships a **fake results service** that runs on your laptop and follows the same contract: pages, a `next` key, errors on request
- A fake written from the contract can catch what a stub written from our own code cannot

#### [day1#flaky-e2e] End-to-end tests are slow, and they fail for reasons that are not defects

*Cost*

- **Why they flake.** A network that hiccups, a clock that moved, a file left by a previous run.
- **What to do.** Keep a few, for the main journeys; push every defect you can down to a cheaper level.

#### [day1#check-levels] Which level is the cheapest for this defect?

*Checkpoint*

**Question:** The volunteer desk exports its rota for a messaging tool. Every function returns the right rows, but the tool shows the Arabic team names as strange symbols, because the export is written in a legacy encoding.

- A. Integration: write the file and read it back as the tool would
- B. Unit: test the function that builds the rows, with Arabic names in them
- C. End-to-end: run the whole export and open it in the tool
- D. None: the encoding is the tool's problem

#### [day1#lab-1-3] Addition: five reported defects, sorted by test level

Lab 1.3 · 30 min

Addition to the entry's labs: sort five reported pipeline defects by the cheapest test level that catches each, then test two of them

[D1_3_test_levels.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_3_test_levels.html)

- [ ] Start the lab and read the five issues (4 min)
- [ ] Find the cause of each issue in the code (8 min)
- [ ] Write the level and the reason for each in levels.md (6 min)
- [ ] Write a unit test for R1 or R2 (5 min)
- [ ] Write an integration test for R4 with a temporary file (5 min)
- [ ] Run the check (2 min)
- [ ] ✱ Stretch: Write the end-to-end test for R5: run the pipeline's command against the fake results service and read the pace column

### Session 4: What coverage hides

#### [day1#s4] What coverage hides

*Session 4*

- Measure line and branch coverage with coverage.py
- Read a coverage report for the lines and branches no test ran
- Explain why full coverage can still hide a defect

#### [day1#coverage-measures] Coverage records which lines and branches ran during the tests

*Coverage*

```bash
# file: terminal
uv run coverage run --branch -m pytest
uv run coverage report -m
```

- **Line coverage**: the share of statements that ran at least once
- **Branch coverage**: whether each `if` went both ways
- `-m` lists the line numbers that never ran

#### [day1#read-coverage-report] The Missing column is a list of questions, not a list of chores

*Reading the report*

```text
# file: terminal
Name        Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------
shifts.py      13      2      4      2    76%   14, 19
```

Lines 14 and 19 are the two `raise` statements: no passing test ever gave `shift_minutes` a bad input.

#### [day1#branches] A line can run while one of its branches never does

*Branches*

```python
# file: kit.py
def label(bags):
    text = f"{bags} bags"
    if bags == 1:
        text = "1 bag"
    return text
```

One test with `bags=1` runs every line: 100% line coverage. The path where the `if` is false never ran; branch coverage reports it.

#### [day1#what-coverage-hides] At 100% coverage a defect can still be waiting at a boundary

*The limit*

```python
# file: kit.py
def boxes_needed(bags, per_box):
    return bags // per_box + 1

assert boxes_needed(90, 25) == 4    # passes
assert boxes_needed(100, 25) == 4   # assert 5 == 4
```

- The first test runs every line: 100%
- The second finds the defect at an exact multiple
- Coverage said the line ran, not that its result was checked where it goes wrong

#### [day1#coverage-well-used] Use coverage to find untested code, not to prove code is tested

*Using it well*

- Low coverage is a reliable warning; high coverage is not a guarantee
- A target number invites tests that run lines without checking them
- Report it in CI so a drop is seen, as you will on Day 4

#### [day1#check-coverage] What does 100% branch coverage of a function tell you?

*Checkpoint*

**Question:** The volunteer desk's `shift_minutes` reaches 100% line and branch coverage after five tests, and all five pass.

- A. The function is correct
- B. Every rule of the specification has a test
- C. Every line and branch ran in at least one test
- D. The boundaries of every rule of the specification are tested

#### [day1#lab-1-4] First tests for an untested cleaning function (part 3 of 3)

Lab 1.4 · 35 min

Measure the line and branch coverage of the first tests, raise it to 100%, then find the defect that 100% still hides

[D1_4_coverage.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_4_coverage.html)

- [ ] Start the lab and run the tests under coverage (5 min)
- [ ] Read the missing lines and branches (5 min)
- [ ] Add tests until times.py reaches 100% (8 min)
- [ ] Turn on branch coverage and read the report again (4 min)
- [ ] Test the pace at its rounding boundary and fix it (9 min)
- [ ] Write coverage.md and run the check (4 min)
- [ ] ✱ Stretch: Run coverage on the whole library and name the module whose untested lines worry you most, and why

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Rules become tests.** Expected values come from the specification, worked out by hand.
- **A test must be able to fail.** Break the code on purpose and watch the test catch it.
- **Coverage asks questions.** It finds code no test ran; it cannot say the results were checked.

#### [day1#next] Day 2: designing tests

*Next*

Before then (about 30 minutes): read sections A, D and N of the specification at the top of `dates.py` and `names.py`, and list three inputs you think the code gets wrong. Finish any lab of today that is not done.

## Day 2: Designing tests

Partitions, boundaries, awkward text, tables of cases and bug reports turned into tests

#### [day2#title] Designing tests

*SDAIA Academy · Software Testing, Code Review and Documentation*

Day 2: Partitions, boundaries, awkward text, tables of cases and bug reports turned into tests

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FND-PRG-104

#### [day2#agenda] Designing tests

*Today*

- **Session 1 · Partitions and boundary values**: One case per partition and one at each side of every boundary find most defects with few tests
- **Session 2 · Empty, missing and mixed-script text**: Text that is empty, missing, in two scripts or full of marks is where cleaning code fails some users silently
- **Session 3 · Fixtures and parametrised tests**: A table of cases becomes one parametrised test; shared set-up becomes a fixture
- **Session 4 · Regression tests from bug reports**: Every bug report becomes a test that fails first, and the test stays after the fix

#### [day2#review-day1] Which statement about the kit store's tests is true?

*Review of Day 1*

**Question:** `boxes_needed` has 100% line and branch coverage from one test with 90 bags. A colleague says the function is now safe to change.

- A. The colleague is right: every line is tested
- B. Only an end-to-end test can show the defect
- C. A test with an exact multiple, such as 100 bags, is still missing
- D. 100% coverage proves the rounding rule holds for every number of bags

### Session 1: Partitions and boundary values

#### [day2#s1] Partitions and boundary values

*Session 1*

- Split the inputs of a rule into equivalence partitions
- Pick boundary values on both sides of each edge
- Trace every case to the rule it tests

#### [day2#one-case-per-class] Inputs the rule treats alike form one partition: one case speaks for all of it

*Partitions*

- **The kit store's rule K1 and K2.** Chest 70 to 91 cm: S. 92 to 99: M. 100 to 107: L. 108 to 120: XL. Below 70 or above 120: no shirt, ValueError.

- Six partitions: two refused, four sizes
- Any value inside a partition should behave like any other
- So one case per partition, not one per centimetre

#### [day2#partition-line] Draw the partitions on a line before writing a single test

*Drawing them*

**below 70** refused → **70 to 91** S → **92 to 99** M → **100 to 107** L → **108 to 120** XL → **above 120** refused

Every edge between two boxes is a boundary, and every boundary is where code most often goes wrong.

#### [day2#boundaries-both-sides] Test each boundary from both sides

*Boundary values*

- **69 and 70**: refused, then S
- **91 and 92**: S, then M
- **99 and 100**: M, then L
- **107 and 108**: L, then XL
- **120 and 121**: XL, then refused

> **Why both sides.** An off-by-one error (`<=` written for `<`) moves one value across the edge. Only the pair shows which side it went.

#### [day2#table-finds-defect] The boundary case finds what the middle cases cannot

*A real run*

```text
# file: terminal
test_size[K1-top-of-M] PASSED
test_size[K1-bottom-of-L] FAILED
test_size[K1-top-of-L] PASSED
>       assert shirt_size(chest) == size
E       AssertionError: assert 'M' == 'L'
1 failed, 9 passed in 0.31s
```

100 cm is L by rule K1; the code wrote `chest_cm <= 100` for M. Every value inside a size passed.

#### [day2#trace-to-rule] Every case names the rule it tests

*Tracing*

```python
# file: test_shirts.py
def test_bottom_of_l_is_l():   # K1, the M to L boundary
    assert shirt_size(100) == "L"
```

- A reader can check the case against the rule without asking you
- A rule with no case is easy to see; so is a case with no rule

#### [day2#refusals-are-partitions] The refused partitions need cases too

*Error cases*

- 69 and 121 must raise, and say what was wrong
- So must the values no partition names: a negative size, a missing one
- An error case tests the edge of the whole rule, not of one size

#### [day2#check-partitions] Which set of cases tests the M to L boundary of rule K1?

*Checkpoint*

**Question:** Rule K1: 92 to 99 cm is M, 100 to 107 cm is L.

- A. 99 and 100
- B. 95 and 104
- C. 100 alone
- D. 69 and 121

#### [day2#lab-2-1] Hunt seeded defects with partition and boundary cases (part 1 of 2)

Lab 2.1 · 35 min

From rules A1 to A4, draw the partitions and boundaries of the age categories on race day, write a case for each, and find the seeded defect they expose

[D2_1_partitions.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_1_partitions.html)

- [ ] Start the lab and read section A of the specification (4 min)
- [ ] Draw the partition table with its boundaries (8 min)
- [ ] Write one test per partition and per boundary (12 min)
- [ ] Run them and trace each failure to its rule in defects.md (6 min)
- [ ] Run the check (5 min)
- [ ] ✱ Stretch: Add the cases of rule A2, a runner born on 29 February, on both sides of the birthday

### Session 2: Empty, missing and mixed-script text

#### [day2#s2] Empty, missing and mixed-script text

*Session 2*

- Design cases for empty and missing values
- Design cases for Arabic and English text: digits, diacritics, alef forms, mixed script
- Record a defect against the rule it breaks

#### [day2#silent-failures] Text that is empty, missing or in another script fails some users silently

*Responsible testing*

- A name in Arabic that the matcher cannot match registers the same runner twice
- A missing birth date read as an empty string lands in no category
- Nothing crashes, so nobody notices: the affected runners do

- **Who is affected.** The failures cluster on people whose names or dates are written differently from the developer's own. Testing them is part of treating users fairly.

#### [day2#empty-vs-missing] None, an empty string and a string of spaces are three different inputs

*Three kinds of nothing*

- **`None`.** The cell was absent: a short row, a missing key.
- **`""`.** The cell was there and empty.
- **`" "`.** The cell looks empty and is not.

The specification says what each becomes. A case for each shows whether the code agrees.

#### [day2#arabic-variants] One word can be written several ways that a reader sees as the same

*Arabic text*

- **Diacritics**: short vowels and the shadda, often left out
- **Tatweel** (`ـ`): a stretching stroke with no meaning
- **Alef forms**: `أ إ آ ا` often typed as the bare alef
- **Final letters**: `ة` and `ه`, `ى` and `ي`
- **Digits**: `٠١٢٣` and `0123`

- **The kit store's labels.** `قارورة` and `قاروره` must find the same stock item; so must `Water Bottle` and `water bottle`.

#### [day2#mixed-script] A name can hold Arabic and Latin words at once

*Mixed script*

- Rules written for one script must say what happens to the other: capitals apply to Latin words only
- Editors draw right-to-left text in the right order, so a string can look different from its bytes
- When in doubt, print `[hex(ord(c)) for c in text]` and read the code points

#### [day2#dates-have-edges] Dates have edges of their own

*Dates*

- **Month ends.** The last day of each month length: 28, 29, 30 and 31, and the day after.
- **Leap days.** 29 February in a leap year and in a year that is not.
- **Formats.** Which comes first, day or month, and what a one-digit day looks like.

#### [day2#pseudo-names] Test data uses invented names, never real people

*Fixtures*

- This course's names are made of eleven invented words that are not names, such as `Vorquel` and `دوزناق`
- They keep every property a test needs: script, alef forms, diacritics, spaces
- Real people's data is personal data, even inside a test folder

#### [day2#undecided-cases] When the rules do not decide a case, ask, and write the answer down

*Limits*

- **Undecided.** Is a kit label of one Latin letter a label? K-rules say nothing: a question for the store lead, not a guess in a test.
- **Known limit.** A limit the specification states is tested too: the case shows the message the user gets.

#### [day2#check-text] Which case belongs to a partition the others miss?

*Checkpoint*

**Question:** The kit store's `label_key` must give one key for every way of writing a stock label. Tests already cover `قارورة` against `قاروره`, and `Water Bottle` against `water bottle`.

- A. WATER BOTTLE against water bottle, which differ only in letter case
- B. مظلة against مظله
- C. قبعة against قبعه
- D. A label with a tatweel against the same label without it

#### [day2#lab-2-2] Hunt seeded defects with partition and boundary cases (part 2 of 2)

Lab 2.2 · 35 min

Design cases for date rules D1 to D5 and name rules N1 to N7, from empty values to Arabic variants and mixed script, and expose the seeded defects

[D2_2_text_cases.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_2_text_cases.html)

- [ ] Start the lab and read sections D and N (4 min)
- [ ] Draw the partition table for dates (6 min)
- [ ] Write the date cases, each traced to its rule (8 min)
- [ ] Write the name cases in Arabic, English and both (10 min)
- [ ] Record the defects in defects.md and run the check (7 min)
- [ ] ✱ Stretch: Find a name the rules do not decide, and write the question you would send to the operations lead

### Session 3: Fixtures and parametrised tests

#### [day2#s3] Fixtures and parametrised tests

*Session 3*

- Write a parametrised test with readable case ids
- Write a fixture and use it from several tests
- Use a temporary folder for files a test writes

#### [day2#table-of-cases] A table of cases becomes one test with one row per case

*Parametrised tests*

```python
# file: test_shirts.py
@pytest.mark.parametrize("chest, size", [
    pytest.param(91, "S", id="K1-top-of-S"),
    pytest.param(92, "M", id="K1-bottom-of-M"),
    pytest.param(100, "L", id="K1-bottom-of-L"),
])
def test_size(chest, size):
    assert shirt_size(chest) == size
```

#### [day2#readable-ids] An id turns a failing row into a sentence

*Case ids*

```text
# file: terminal
test_shirts.py::test_size[K1-top-of-M] PASSED
test_shirts.py::test_size[K1-bottom-of-L] FAILED
test_shirts.py::test_no_shirt[K2-below] PASSED
```

Without ids pytest builds them from the values (`test_size[100-L]`), which says what, not why.

#### [day2#loop-hides-failures] A loop inside one test stops at the first bad case; parametrize runs them all

*Why not a loop*

- **for case in cases: assert ...** One test, one result. The first failure hides every case after it.
- **@pytest.mark.parametrize.** One result per case, each with its id, all reported in the same run.

#### [day2#fixtures] A fixture prepares what several tests need, and a test asks for it by name

*Fixtures*

```python
# file: tests/conftest.py
@pytest.fixture
def stock_file(tmp_path):
    path = tmp_path / "stock.csv"
    path.write_text("code,label\nST-01,Water Bottle\n", encoding="utf-8")
    return path

def test_reads_one_item(stock_file):
    assert len(read_stock(stock_file)) == 1
```

#### [day2#tmp-path] Every test that writes a file writes it in its own temporary folder

*Files in tests*

- `tmp_path` is a new folder for each test, given as a `pathlib.Path`
- Tests never write into the repository or its `data/` folder
- No test depends on a file another test left behind

#### [day2#conftest] Fixtures in conftest.py are shared by every test file beside it

*Sharing*

- No import is needed: pytest finds `conftest.py` by itself
- Keep there what two or more files use; keep the rest beside its tests

#### [day2#fixture-hygiene] A fixture is published with the code: keep it synthetic, small and secret-free

*Responsible fixtures*

- **Synthetic.** Invented codes and pseudo-names; never rows copied from a real export.
- **Small.** A few rows you can check by eye, each there for a reason.
- **Secret-free.** No key, token or password, not even an expired one.

#### [day2#check-fixtures] Where should this test write its output file?

*Checkpoint*

**Question:** A test of the kit store's `write_packing_list(rows, path)` must write a file and read it back.

- A. data/packing_list.csv in the repository
- B. tmp_path / "packing_list.csv"
- C. A fixed path in the system's temporary folder
- D. The tester's own Documents folder

#### [day2#lab-2-3] Addition: one table of cases, one parametrised test

Lab 2.3 · 35 min

Addition to the entry's labs: turn the case tables of labs 2.1 and 2.2 into parametrised tests with readable ids, and share a small registration file through a fixture

[D2_3_parametrised.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_3_parametrised.html)

- [ ] Start the lab and run the suite (3 min)
- [ ] Rewrite the age cases as one parametrised test with ids (9 min)
- [ ] Rewrite the date and name cases the same way (9 min)
- [ ] Write a fixture that writes a small registration file in a temporary folder (9 min)
- [ ] Use it in two tests of clean_file and run the check (5 min)
- [ ] ✱ Stretch: Move the fixture into conftest.py and use it from a second test file

### Session 4: Regression tests from bug reports

#### [day2#s4] Regression tests from bug reports

*Session 4*

- Reduce a bug report to the smallest failing test
- Fix the code until that test passes, without breaking others
- Keep the regression test, named for the behaviour

#### [day2#report-to-test] Turn a bug report into the smallest test that fails for its reason

*Bug reports*

1. **1 · Reproduce** with the reporter's input
2. **2 · Shrink** to the fewest rows and characters
3. **3 · Fail** a test, red, for that reason
4. **4 · Fix** then the whole suite, green

#### [day2#red-for-the-right-reason] See the test fail, and read why, before you fix anything

*Red first*

- A test that passes before the fix did not reproduce the report
- A test that fails with a different error tests something else: an import, a typo, a fixture
- Only a failure for the reported reason proves the fix fixed it

#### [day2#regression-example] The kit store's report: "100 bags got 5 boxes"

*Worked example*

```python
# file: tests/test_regressions.py
def test_an_exact_multiple_fills_whole_boxes():
    assert boxes_needed(100, 25) == 4      # failed: assert 5 == 4

# the fix in kit.py: round up, do not add one
def boxes_needed(bags, per_box):
    return -(-bags // per_box)
```

Red with `assert 5 == 4`, the reported reason; green after the fix; and the 90-bag test still passes.

#### [day2#name-for-behaviour] Name a regression test after the behaviour, not the ticket

*Naming*

- **`test_bug_42`.** Means nothing once the tracker moves or the number is forgotten.
- **`test_an_exact_multiple_fills_whole_boxes`.** Says what must stay true; the report can be linked in a comment.

#### [day2#not-every-report] Some reports describe the specification, not a defect

*Triage*

- If the code does what the rule says, the test passes and the answer goes to the reporter
- If the rule itself is wrong, the owner changes it first; then test and code follow
- Either way the case becomes a test, so the question is never asked twice

#### [day2#suite-grows] The regression tests are the memory of every defect the team has met

*Over time*

- They run on every change, so a defect cannot come back unnoticed
- On Day 4 they run in CI on every pull request

#### [day2#fix-in-small-steps] Fix one report at a time, with its own test and its own commit

*One at a time*

- Three reports, three red tests, three fixes, three green runs
- A commit per fix lets a reviewer read each one alone, and undo one without the others

#### [day2#wrong-reason] A regression test written after the fix proves nothing about the fix

*What goes wrong*

> **The trap.** Fix first, then write a test that passes. You never saw it fail, so you do not know it can.

> **The remedy.** If it happened, undo the fix for a minute and watch the test go red.

#### [day2#check-regression] The new regression test passes before any fix. What does that tell you?

*Checkpoint*

**Question:** The store reports that labels with a tatweel are not found. You write a test with a tatweel label, run it before changing code, and it passes.

- A. The fix can be skipped, since the test shows that the defect is already gone
- B. Delete the test, since it cannot fail
- C. The test does not reproduce the report yet: compare inputs
- D. Add a second assert to the same test

#### [day2#lab-2-4] Addition: three bug reports, three regression tests

Lab 2.4 · 30 min

Addition to the entry's labs: for each of three bug reports, write the smallest test that fails, fix the code, and keep the test

[D2_4_regressions.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_4_regressions.html)

- [ ] Start the lab and read the three bug reports (3 min)
- [ ] Bug 1: the failing test, then the fix (8 min)
- [ ] Bug 2: the failing test, then the fix (8 min)
- [ ] Bug 3: the failing test, then the fix (7 min)
- [ ] Run the check and commit (4 min)
- [ ] ✱ Stretch: Rename each test after the behaviour it protects, not the bug number, and say why that ages better

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Partitions and edges.** One case per partition and one each side of every boundary.
- **Text fails quietly.** Empty, missing and Arabic variants get cases of their own.
- **Red before green.** A regression test must fail for the reported reason first.

#### [day2#next] Day 3: isolating and reviewing

*Next*

Before then (about 30 minutes): list every place in `regtidy` that touches a file, the clock or the network, and read the review checklist in `labs/kit/review_checklist.md`.

## Day 3: Isolating and reviewing

Test doubles for files, the clock and the network, then reviews that find real issues

#### [day3#title] Isolating and reviewing

*SDAIA Academy · Software Testing, Code Review and Documentation*

Day 3: Test doubles for files, the clock and the network, then reviews that find real issues

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FND-PRG-104

#### [day3#agenda] Isolating and reviewing

*Today*

- **Session 1 · Test doubles for files and the clock**: A test that touches a real file or reads today's date can fail for reasons that are not defects
- **Session 2 · Test doubles for the network**: Unit tests replace the network with a stub; integration tests talk to a fake of the real service
- **Session 3 · Checklists and small pull requests**: A review checks correctness, tests, readability and security, one small change at a time, and every comment carries a fix
- **Session 4 · Code drafted with an assistant**: Code drafted with an assistant meets the same checklist and needs a reader who can explain every line

#### [day3#review-day2] Which case is missing from the volunteer desk's tests?

*Review of Day 2*

**Question:** Rule S5: a volunteer must be 16 or older on the day of the shift. The tests cover 15, 30 and 70.

- A. 40
- B. 16
- C. 0
- D. The same three cases, parametrised

### Session 1: Test doubles for files and the clock

#### [day3#s1] Test doubles for files and the clock

*Session 1*

- Write file tests in a temporary folder
- Take the clock out of a function by passing the day in
- Name the kinds of test double: stub, fake, mock

#### [day3#outside-world] A test that touches the world outside the code can fail when nothing is wrong

*Why tests fail for no reason*

- **Files.** A file left by the last run, a folder that is not there on the build machine, two runs writing the same path.
- **The clock.** An age, a deadline or "this week" that changes answer on the day the test runs.
- **The network.** A service that is slow, down, rate-limited, or answers with someone else's data.

#### [day3#tmp-path] Each test writes its own small file in its own temporary folder

*Files*

```python
# file: test_stock_file.py
def test_stock_file_with_a_byte_order_mark(tmp_path):
    path = tmp_path / "stock.csv"
    path.write_text("item,count\nbottle,12\n", encoding="utf-8-sig")
    assert read_stock(path) == {"bottle": 12}
```

- `tmp_path` is new for every test and kept out of your project
- The file holds exactly the rows the case needs, so a reader sees the input

#### [day3#clock-as-argument] Take the clock out: pass the day in

*The clock*

- **Hidden clock.**
  ```python
  def can_volunteer(birth):
      return age_on(birth, date.today()) >= 16
  ```
  The answer changes on someone's birthday, with no change of code.
- **Day passed in.**
  ```python
  def can_volunteer(birth, shift_day):
      return age_on(birth, shift_day) >= 16
  ```
  The test chooses the day, and so does the caller.

The rule said "on the day of the shift" all along; the code now says it too.

#### [day3#doubles] A test double stands in for something the test should not depend on

*Test doubles*

- **Stub.** Gives fixed answers. A function that returns one page of stock counts.
- **Fake.** A working, simpler version: an HTTP server on your own computer that follows the real contract.
- **Mock.** Records how it was called, so the test can check the calls. Use sparingly.

#### [day3#monkeypatch] monkeypatch changes a setting for one test and puts it back

*monkeypatch*

```python
# file: test_mailer.py
def test_the_mailer_uses_the_key_from_the_environment(monkeypatch):
    monkeypatch.setenv("KITSTORE_MAIL_KEY", "fprg104_demo_mail")
    assert mail_headers()["X-Key"] == "fprg104_demo_mail"
```

- Environment variables, attributes, dictionary entries: set or removed for one test
- Undone after the test, even when it fails
- The value is invented and plainly a test value: never a real key

#### [day3#check-clock] Which test catches a version that reads today's date?

*Checkpoint*

**Question:** `can_volunteer(birth, shift_day)` should use the shift day. A later edit makes it use `date.today()` again.

- A. A shift next week, for a volunteer who is 30 years old
- B. A test that the answer is a bool
- C. The same test run twice in a row
- D. A shift in 2040, a volunteer born in 2020

#### [day3#lab-3-1] Isolate file, clock and network dependencies (part 1 of 2)

Lab 3.1 · 35 min

Test the file code on files in a temporary folder, and pass the race day to age_category instead of reading the clock

[D3_1_files_and_clock.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_1_files_and_clock.html)

- [ ] Find every place the code touches a file or the clock (5 min)
- [ ] Test read_registrations with and without a byte-order mark (7 min)
- [ ] Test clean_file in a temporary folder, rejected rows included (8 min)
- [ ] Make the race day a required argument and update the callers (8 min)
- [ ] Run the suite and the check (7 min)
- [ ] ✱ Stretch: Write the clock test with monkeypatch instead of an argument, and say which design you would keep

### Session 2: Test doubles for the network

#### [day3#s2] Test doubles for the network

*Session 2*

- Unit-test code that calls a web service with a stub
- Integration-test it against a fake service that keeps the real contract
- Test retries and errors without waiting

#### [day3#network-two-levels] Unit tests replace the network; integration tests talk to a fake of the service

*The network*

- **Unit: a stand-in opener.** No socket at all. Fast, exact, and each answer is chosen by the test, errors included.
- **Integration: a fake service.** Real HTTP on 127.0.0.1. Shows that requests, headers and pages fit together.

> **Never in a test.** The real service: it is slow, it can be down, and it holds real data.

#### [day3#stand-in-opener] A function that takes its opener can be tested without a network

*Passing the network in*

```python
# file: stock.py
def stock_level(item, base_url, opener=urllib.request.urlopen, sleep=time.sleep):
    for attempt in (1, 2):
        try:
            with opener(f"{base_url}/stock/{item}", timeout=5) as answer:
                return json.loads(answer.read())["count"]
        except urllib.error.HTTPError as problem:
            if problem.code == 503 and attempt == 1:
                sleep(1)
                continue
            raise
```

The test passes an opener that returns `io.BytesIO` with the body, or raises the error it wants to see.

#### [day3#fake-contract] A fake is only useful if it keeps the real service's contract

*A fake service*

- Same paths, same JSON shape, same status codes as the contract says
- Can be told to fail: the first answer a 503, or a token it expects
- Counts requests, so a test can check how many were made
- When the real contract changes, the fake changes first, and the tests show what breaks

#### [day3#no-waiting] A stand-in pause turns a one-second retry into no wait at all

*A real run*

```text
# file: terminal
1.00s call     test_stock.py::test_retry_waiting_for_real
2 passed in 1.25s
```

The same retry, tested twice: once with the real `time.sleep`, once with `sleep=pauses.append`. Only the first appears in the slowest durations; the second also checks that the pause was one second.

#### [day3#secrets-in-tests] A token lives in the environment, never in code, tests or logs

*Tokens*

- Code reads it from an environment variable; no default value
- Tests set an invented value with `monkeypatch.setenv`, with a prefix that is plainly a test's
- Nothing prints it: not the code, not a failing test's message

#### [day3#under-a-minute] The whole suite runs on a clean checkout in under a minute

*The suite*

- Fast enough to run before every commit and on every pull request
- No network, no real pauses, no files outside temporary folders

#### [day3#over-mocking] A test that replaces everything tests only its own doubles

*What goes wrong*

> **The trap.** Stub the opener, the JSON reader and the parser, and the test checks that the stubs agree with each other.

> **The remedy.** Replace only the edge (the network, the clock, the pause); run the real code in between, and keep one integration test against the fake.

#### [day3#check-network] Which test shows that a 404 is not retried?

*Checkpoint*

**Question:** `stock_level` must retry a 503 once and raise at once on any other error.

- A. A stub that answers 404; assert the error, one request and no pause
- B. A call to the real stock service, asking for an item that does not exist
- C. A stub that answers 503 twice
- D. A stub that answers 404; assert only that an error is raised

#### [day3#lab-3-2] Isolate file, clock and network dependencies (part 2 of 2)

Lab 3.2 · 35 min

Unit-test fetch_results with a stub, integration-test it against the fake service, and add the R4 retry

[D3_2_network.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_2_network.html)

- [ ] Read section R of the specification (3 min)
- [ ] Write a stub that serves two pages and test R1 and R2 (8 min)
- [ ] Test R3 with the token set by monkeypatch (5 min)
- [ ] Write an integration test against the fake results service (8 min)
- [ ] Test R4, then add the retry with an injected pause (8 min)
- [ ] Run the check (3 min)
- [ ] ✱ Stretch: Test that a second 503 raises ResultsUnavailable after exactly two requests

### Session 3: Checklists and small pull requests

#### [day3#s3] Checklists and small pull requests

*Session 3*

- Review a diff against a checklist
- Write a comment that names the problem, the evidence and a suggested fix
- Spot personal data and secrets in code and fixtures

#### [day3#what-review-checks] A review checks four things, in every change

*Code review*

- **Correctness.** Does it follow the rules, at the edges and with empty or mixed-script input?
- **Tests.** Is there a test for each new behaviour, and can it fail?
- **Readability.** Can the next person tell what each part does and why it is there?
- **Security and personal data.** No secrets, no real people's data, nothing printed that should not be.

#### [day3#small-prs] A small pull request gets a real review; a large one gets a skim

*Small changes*

- One purpose per pull request, described in a few lines
- Small enough to read in one sitting
- If it is not, ask for it to be split: that is a fair review comment

#### [day3#reading-order] Read the description, then the tests, then the code

*How to read*

1. **1 · Description** What it claims to do
2. **2 · Tests** What it proves, and what it would miss
3. **3 · Code** File by file, against the rules

> **Then run it.** Switch to the branch, run the whole suite, and try one case the author did not.

#### [day3#good-comment] A useful comment says where, what is wrong and why, and how to fix it

*Writing comments*

- **Not actionable.** "This looks wrong."
- **Actionable.** `shirts.py:9`, correctness: 100 cm returns M, but rule K1 says L. Suggest `chest_cm < 100`, and a test for 99 and 100.

The author can check every part of the second one without asking you.

#### [day3#data-in-fixtures] Look at the data in a change, not only at the code

*Responsible review*

- Everything in a change stays in the repository's history, data files included
- For each file of test data, ask where it came from and what each value is for
- The checklist's last section is for data: read every file of the change against it

#### [day3#giving-receiving] Review the code, not the person

*Tone*

- **Giving**: evidence first, a question when unsure, say what is good
- **Receiving**: answer every comment, with a change or a reason

- **Instead of.** "You forgot the edge again." Write: "Rule K1 puts 100 in L; the test table has no case at 100."

#### [day3#three-roles] The author does not approve or merge their own change

*Who does what*

- **Author.** Writes the change and answers the comments.
- **Reviewer.** Reads it against the checklist and decides.
- **Merger.** Merges once the reviewer approves; a third person where the team is large enough.

#### [day3#check-comment] Which comment can the author act on without asking?

*Checkpoint*

**Question:** A reviewer of the ticket desk's discount code has found a rounding defect.

- A. "The rounding here seems off to me."
- B. "`discount.py:14`: please check."
- C. "`discount.py:14`: 15% of 39.99 gives 5.99; the ticket rule rounds to 6.00. Suggest `round()` and a test at 39.99."
- D. "You always get rounding wrong."

#### [day3#lab-3-3] Review a peer's and an assistant's pull requests (part 1 of 2)

Lab 3.3 · 35 min

Review the colleague's pull request A against the course checklist for correctness, tests, readability and security, and write comments that each carry a suggested fix

[D3_3_review_colleague.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_3_review_colleague.html)

- [ ] Start the lab and read the pull request description (3 min)
- [ ] Read the diff, file by file (8 min)
- [ ] Run its tests and try one case the author did not (7 min)
- [ ] Write the comments in review/pr-a.md, each with a suggested fix (12 min)
- [ ] Run the check (5 min)
- [ ] ✱ Stretch: Rewrite your sharpest comment so that the author would want to act on it

### Session 4: Code drafted with an assistant

#### [day3#s4] Code drafted with an assistant

*Session 4*

- Review a diff drafted with an assistant against the same checklist
- Check each claim of a generated change against the code and the rules
- Decide to approve, comment or request changes, and say why

#### [day3#same-standard] Code drafted with an assistant meets the same checklist, and has a human author

*Assistant-drafted code*

- The person who opens the pull request owns every line in it
- The reviewer reviews the change, not the tool
- Someone must be able to explain each line; if no one can, it does not merge

#### [day3#typical-failures] A draft nobody read line by line needs the whole checklist, every time

*How to read it*

- Generated code is fluent: it looks finished before anyone has checked it
- So skip no heading of the checklist because the code reads well
- Trace one input through each changed function: a good one, an edge, and a failure

- **The kit store.** A draft of `stock_level` reads cleanly. Tracing a 404 for an unknown item through it is what shows whether the caller sees the error.

#### [day3#claims-vs-code] Check each claim of the description against the code

*Fluent descriptions*

- "More robust": against which failure, and what happens then?
- "Tested": which test fails if the change is wrong?
- "Works out of the box": by assuming what?

- **A habit.** List the claims first. Tick each one only when you have seen the line that makes it true.

#### [day3#whole-suite] Run the whole suite on the branch, not only the new tests

*Run it*

- A change can pass its own tests and break the ones already there
- On Day 4, CI does this on every pull request

#### [day3#decision] End every review with a decision and its reason

*Deciding*

- **Approve.** Ready to merge; small remarks only.
- **Comment.** Questions to answer before you decide.
- **Request changes.** Must not merge as it is; say which comment decides it.

#### [day3#check-assistant] What should the reviewer do?

*Checkpoint*

**Question:** An assistant-drafted change to the kit store's `stock_level` has a clear description and one new test, which passes. Two older tests fail on the branch.

- A. Approve, since the new test passes
- B. Reject it because an assistant wrote it
- C. Approve once the two older tests are deleted, since they no longer fit the change
- D. Request changes, citing the two failing tests and the rules they check

#### [day3#lab-3-4] Review a peer's and an assistant's pull requests (part 2 of 2)

Lab 3.4 · 35 min

Review pull request B, drafted with an assistant, against the same checklist: correctness, tests, readability and security

[D3_4_review_assistant.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_4_review_assistant.html)

- [ ] Start the lab and read the pull request description (3 min)
- [ ] Read the diff and ask what each line is for (8 min)
- [ ] Run its tests and read them as a reviewer (6 min)
- [ ] Write the comments in review/pr-b.md, each with a suggested fix (12 min)
- [ ] Run the check (6 min)
- [ ] ✱ Stretch: Decide to approve, comment or request changes, and write the paragraph a merger reads first

#### [day3#exposed] A secret that reached a commit is exposed, even if the branch is deleted

*After the review*

- Have it replaced by its owner; removing it from the code is not enough
- Then remove it from the code, and ask whether the history needs cleaning

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Replace only the edges.** Pass the day, the opener and the pause in; run the real code in between.
- **Comments carry evidence and a fix.** Where, what is wrong and why, and what to do.
- **One standard for all code.** Drafted by a colleague or with an assistant, it meets the same checklist.

#### [day3#next] Day 4: documenting, packaging and CI

*Next*

Before then (about 30 minutes): follow the README of a Python library you have not used, and note where you got stuck. Bring the note.

## Day 4: Documenting and releasing

A README a stranger can follow, a package that installs, checks on every change and a release

#### [day4#title] Documenting and releasing

*SDAIA Academy · Software Testing, Code Review and Documentation*

Day 4: A README a stranger can follow, a package that installs, checks on every change and a release

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FND-PRG-104

#### [day4#agenda] Documenting and releasing

*Today*

- **Session 1 · Building and installing a package**: A package is proven by installing it in a fresh environment and testing what was installed
- **Session 2 · README, docstrings and reference pages**: A README answers a stranger's first five questions; reference pages come from the docstrings
- **Session 3 · Tests in CI on each pull request**: A workflow runs the same checks on every change, on a clean machine, and blocks the change that breaks them
- **Session 4 · Semantic versioning, change log and release**: A version number is a promise about compatibility; the change log says what changed for whom

#### [day4#review-day3] Which change makes the volunteer desk's test reliable?

*Review of Day 3*

**Question:** A test of `roster_for_week()` fails every Sunday: the function reads today's date to find "this week".

- A. Skip the test on Sundays
- B. Rerun the test when it fails
- C. Pass the week's first day in as an argument, and test with a fixed day
- D. Compute the expected roster inside the test from the same clock the code reads

### Session 1: Building and installing a package

#### [day4#s1] Building and installing a package

*Session 1*

- Declare a build backend in pyproject.toml
- Build a wheel and read what is inside
- Test the installed package, not the source folder

#### [day4#why-package] Until it is a package, the code works only from the folder it was written in

*Packaging*

- Tests that import from `src/` test the folder, not what a user gets
- Another project cannot depend on a folder on someone's laptop
- A package has a name, a version and a list of what it needs

- **The volunteer desk.** Its `shiftplan` scripts are copied from laptop to laptop; nobody knows which copy is current.

#### [day4#pyproject-parts] One file describes the project, how to build it and what it needs

*pyproject.toml*

- **[project].** Name, version, description, the Python it needs, its dependencies. The standard metadata.
- **[build-system].** The build backend that turns the source into a wheel, and its version range.
- **[dependency-groups].** What developers need and users do not: pytest, coverage, pdoc.

#### [day4#wheel] A build turns the source into a wheel: one file, ready to install

*Building*

- **shiftplan-2.1.0-py3-none-any.whl.** A zip of the package's modules and a `.dist-info` folder: name, version, dependencies, and a list of every file with its hash.

- No tests, no data, no lock file inside
- `py3-none-any`: pure Python, any system
- The source archive (`.tar.gz`) is built beside it

#### [day4#test-installed] Test what was installed, in an environment that has nothing else

*Proving it*

1. **1 · Build** the wheel
2. **2 · Fresh environment** the wheel and pytest only
3. **3 · Tests alone** in a folder without `src/`

> **Look before you trust.** Print `shiftplan.__file__`: it must point into `site-packages`.

#### [day4#lock-recap] The lock file pins every version; change pyproject.toml, then run uv lock

*Recap from FND-PRG-102*

#### [day4#check-package] What does the passing run prove?

*Checkpoint*

**Question:** The volunteer desk builds a `shiftplan` wheel, then runs `pytest` in the project folder, where `pytest` adds `src/` to the import path. All tests pass.

- A. That the wheel installs and works
- B. That the source code passes; nothing about the wheel
- C. That users can install the package with pip
- D. That the build checked the tests

#### [day4#lab-4-1] Package, document and install the library, with tests in CI (part 1 of 3)

Lab 4.1 · 35 min

Declare a build backend, build a wheel, install it in a fresh environment and run the tests against the installed package rather than the source folder

[D4_1_build_and_install.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_1_build_and_install.html)

- [ ] Start the lab and read pyproject.toml (3 min)
- [ ] Add the build system and build with uv build (7 min)
- [ ] Look inside the wheel (5 min)
- [ ] Install it in a fresh environment (8 min)
- [ ] Run the tests against the installed package, then the check (12 min)
- [ ] ✱ Stretch: Build with python -m build as well and compare the two wheels

### Session 2: README, docstrings and reference pages

#### [day4#s2] README, docstrings and reference pages

*Session 2*

- Write a README with a quick start a stranger can follow
- Write docstrings that state what a function promises
- Generate reference pages from docstrings with pdoc

#### [day4#five-questions] A README answers a stranger's first five questions

*README*

- **What** is it, and is it for me?
- **How** do I install it?
- **Show me**: the smallest thing that works
- **How** do I check it works here: the tests
- **What** does it not do?

- **From last night.** Where you got stuck in a stranger's README is usually one of these five, missing or out of date.

#### [day4#quick-start] A quick start runs exactly as written, and shows what you should see

*Quick start*

```python
# file: README.md (shiftplan)
from shiftplan import shift_minutes

print(shift_minutes("2h 30m"))      # 150
```

- Copy, paste, run: no edits, no files the reader does not have
- The output comes from running it, not from memory

#### [day4#known-limits] Known limits tell users who the code may fail

*Responsible documentation*

- Which inputs, writing systems, calendars or formats it does not handle
- What happens then: refused with a message, or silently wrong
- Written for the people affected, not only for developers

#### [day4#docstring-promise] A docstring states what the function promises

*Docstrings*

```python
# file: shiftplan/shifts.py
def shift_minutes(text: str) -> int:
    """Length of a volunteer shift written "2h 30m", "2h" or "45m", in minutes.

    Hours and minutes, either one or both, in that order (S1); minutes 0 to 59 (S2);
    at most 12 hours (S3). Anything else raises ValueError (S4).
    """
```

What goes in, what comes out, what raises, which rules: enough to use it without reading the body.

#### [day4#pdoc] Reference pages are generated from the docstrings, never written by hand

*Reference pages*

- `uv run pdoc shiftplan -o docs/reference`: one page per module, with signatures
- Change a docstring, regenerate, and the pages agree with the code again
- Generated files are built, not committed

#### [day4#docs-drift] Documentation that nobody runs drifts away from the code

*What goes wrong*

> **The trap.** The README's example used last year's function name; nobody noticed until a stranger tried it.

> **The remedy.** Run the examples: a check that executes the README, or doctest for docstring examples.

#### [day4#peer-test] A README is finished when a peer follows it without asking you

*The real test*

- Hand it over and stay silent
- Note every hesitation: each is a missing sentence
- Fix the README, not the peer

#### [day4#check-readme] Which README section is missing?

*Checkpoint*

**Question:** The kit store's label matcher README has: what it does, install, a quick start that runs, and how to run the tests. It matches Arabic and Latin labels only.

- A. A longer description
- B. A list of every function
- C. How the matcher was written
- D. Known limits: labels in other scripts are not matched

#### [day4#lab-4-2] Package, document and install the library, with tests in CI (part 2 of 3)

Lab 4.2 · 35 min

Write a README a stranger can follow and reference pages generated from the docstrings with pdoc

[D4_2_readme_and_reference.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_2_readme_and_reference.html)

- [ ] Start the lab and read the current README (3 min)
- [ ] Write the README: what, install, quick start, tests, known limits (12 min)
- [ ] Check that every public function has a docstring (6 min)
- [ ] Generate the reference pages with pdoc and open them (6 min)
- [ ] A peer follows your quick start unaided; run the check (8 min)
- [ ] ✱ Stretch: Add an example to one docstring and run it as a test with doctest

### Session 3: Tests in CI on each pull request

#### [day4#s3] Tests in CI on each pull request

*Session 3*

- Write a CI workflow that installs the locked environment and runs the tests
- Read a failing run and find the change that broke it
- Explain why CI starts from a clean checkout

#### [day4#why-ci] CI runs the same checks on every change, on a machine that has nothing of yours

*Continuous integration*

- Every push and every pull request, without anyone remembering to
- A fresh checkout: no `.venv`, no uncommitted file, no local setting
- The result sits on the pull request, for the reviewer and the merger

- **"It works on my machine".** CI is the second machine, every time.

#### [day4#workflow-anatomy] A workflow says when to run, on what machine, and which steps

*A workflow file*

```yaml
# file: .github/workflows/tests.yml (shiftplan)
on:
  push:
    branches: [main]
  pull_request:
jobs:
  tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10.4.0
      - run: uv sync --locked
      - run: uv run pytest -q
```

#### [day4#uses-and-run] A step either uses an action or runs a command; pin both

*Steps*

- **uses.** Someone else's packaged step, named with a version: `actions/checkout@v7`. An unpinned action can change under you.
- **run.** Your commands, the same you type locally. If it fails here, it fails there.

#### [day4#locked] CI installs exactly what the lock file says, and stops if it is stale

*The environment*

- `uv sync --locked`: the versions in `uv.lock`, or an error if `pyproject.toml` changed without `uv lock`
- So a test that passes in CI passed with the versions everyone uses

#### [day4#red-log] Read a failing run from the bottom up

*Reading a red run*

1. **1 · The summary** which tests failed
2. **2 · Their names** which rule broke
3. **3 · The diff** which line of the change

Tests named after rules turn a red run into a pointer. Then fix the code, not the test.

#### [day4#required-checks] A required check blocks the merge until it is green

*Blocking*

- The repository's settings make the workflow a required status check on the main branch
- A red run cannot be merged, by anyone
- With review, that gives two separate guards: a person and the tests

#### [day4#local-runner] The lab runs the workflow with a local runner, on a fresh clone

*In the lab*

- Same file, same steps, same clean start; no account needed
- The capstone runs it on a hosted service, on your own repository

#### [day4#check-ci] Why did CI fail when the tests pass on the laptop?

*Checkpoint*

**Question:** The kit store's tests pass locally. CI fails at `uv sync --locked` with a message that the lock file needs to be updated.

- A. pyproject.toml changed and the new uv.lock was not committed
- B. One of the tests fails only on Linux
- C. The flag --locked is wrong and should be removed from the workflow
- D. The checkout action could not find the code

#### [day4#lab-4-3] Package, document and install the library, with tests in CI (part 3 of 3)

Lab 4.3 · 35 min

Write a CI workflow with the locked environment and coverage, and run it locally: red on a seeded regression, green after the fix

[D4_3_ci.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_3_ci.html)

- [ ] Start the lab and read the workflow skeleton (3 min)
- [ ] Write .github/workflows/tests.yml (9 min)
- [ ] Run it with the local runner on main (5 min)
- [ ] Run it on the seeded-regression branch and read the red log (6 min)
- [ ] Fix the regression on that branch and run it again (7 min)
- [ ] Run the check (5 min)
- [ ] ✱ Stretch: Add a step that fails when coverage falls below the level you have now

### Session 4: Semantic versioning, change log and release

#### [day4#s4] Semantic versioning, change log and release

*Session 4*

- Choose the next version with semantic versioning
- Write a change log entry for users
- Tag a release that CI has checked

#### [day4#semver] A version number is a promise about what still works

*Semantic versioning*

- **MAJOR.** Something that worked before may break: a removed function, a new required argument.
- **MINOR.** Something new; everything that worked still works.
- **PATCH.** A fix; nothing new, nothing broken.

#### [day4#zero-and-one] Versions 0.x promise nothing; 1.0.0 starts the promise

*Before 1.0.0*

- Under 1.0.0 anything may change in any release
- 1.0.0 says: the public functions now keep their behaviour until 2.0.0
- Choose it when users rely on the code, not when it is "finished"

#### [day4#changelog] A change log tells users what changed for them, version by version

*Change log*

- One dated entry per version, newest first
- Grouped: Added, Changed, Deprecated, Removed, Fixed, Security
- In the user's words, not a list of commits

- **shiftplan 2.1.1.** **Fixed:** a shift written with more than 59 minutes, such as "1h 70m", is refused, as rule S2 says.

#### [day4#one-version] The version in pyproject.toml, in the code and in the tag must agree

*Consistency*

- `pyproject.toml` names the wheel; `__version__` is what users print
- Change both in one commit, then `uv lock`, which records the project's version too

#### [day4#tag] Tag the release on a commit that CI has passed

*Releasing*

```bash
# file: terminal
git tag -a v2.1.1 -m "shiftplan 2.1.1"
```

- An annotated tag records who tagged, when, and a message
- On a hosted service, the tag becomes the release users download

#### [day4#capstone-brief] The capstone: a tested, reviewed and documented release, with CI on every change

*Capstone*

- The course library or a small utility of your choice
- A public repository with CI on a hosted service
- At least one change merged through a reviewed pull request
- A README, reference pages, a change log, a tagged release

- **AI-full.** Generated code is allowed. It must pass review, and you must explain any line of it in the defence.

#### [day4#defence] In the defence you write a failing test for a reported defect, then fix it

*The defence*

- Five minutes, on your own code; then three minutes of questions
- The same habit as Day 2: red first, then the fix

#### [day4#check-version] Which version comes after shiftplan 2.1.0?

*Checkpoint*

**Question:** The release fixes one defect and makes `shift_day` a required argument of `can_volunteer`, which had a default before.

- A. 2.1.1
- B. 2.2.0
- C. 3.0.0
- D. 2.1.2, one step per change

#### [day4#lab-4-4] Addition: a tagged release

Lab 4.4 · 30 min

Addition to the entry's labs: choose the next version by semantic versioning, write the change log, tag the release once the local CI passes, and plan the capstone

[D4_4_release.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_4_release.html)

- [ ] Start the lab and list the changes since 0.3.0 (5 min)
- [ ] Choose the version number and say why (4 min)
- [ ] Write CHANGELOG.md (7 min)
- [ ] Set the version, run the local CI and tag the release (8 min)
- [ ] Write your capstone plan (6 min)
- [ ] ✱ Stretch: Write the release note that a colleague at the registration desk would read

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Test what users install.** A fresh environment, the wheel, and the tests alone.
- **Docs that run.** A quick start a stranger follows and limits stated plainly.
- **Green before the tag.** CI on every change, and a version that keeps its promise.

#### [day4#next] Capstone day: your release and its defence

*Next*

Before then (about two hours, guided): create your public repository, push your library with its workflow, and open your first pull request for a peer to review.

## Capstone: Capstone: a tagged release and its defence

For each participant: five minutes to write a failing test for a reported defect and fix it, then three minutes of questions

#### [capstone#title] Capstone: a tagged release and its defence

*SDAIA Academy · Software Testing, Code Review and Documentation*

Capstone: For each participant: five minutes to write a failing test for a reported defect and fix it, then three minutes of questions

Data & AI Foundations Track · 4 teaching days + capstone day · 5 min talk and demo · 3 min Q&A · FND-PRG-104

#### [capstone#agenda] How the day runs

*Capstone day*

- **Opening**: the rubric and the defence format
- **Supervised test-design check**: assistant off, on paper
- **Final preparation**: finish the release, check CI, push the tag
- **Defences**: a failing test and a fix, then questions
- **Reviews and next steps**: peer review, the trainer's review, the follow-up task

#### [capstone#rubric] The rubric

*How the release is scored · 35% of the course*

| Item | Value |
| --- | --- |
| Tests: under a minute, coverage, traced to rules | 25% |
| CI: red on a seeded regression, then green | 20% |
| Documentation: README, reference pages, limits | 20% |
| Review: every change through a pull request | 15% |
| Package and release: fresh install, tag agrees | 15% |
| Responsible fixtures: synthetic only | 5% |

#### [capstone#format] Five minutes to write a failing test for a reported defect and fix it, then three minutes of questions

*The defence*

- **1 · The report.** The assessor reports a defect in your release, as a user would.
- **2 · Red.** You write the test that fails for the reported reason, and run it.
- **3 · Green.** You fix the code, run the whole suite, and commit.

> **Then three minutes of questions** on your code, including any line an assistant generated: what it does and why it is there.

#### [capstone#supervised-check] 40 minutes, on paper

*Supervised test-design check · assistant off*

A short specification: partitions, boundary cases and error cases, traced to its rules.

#### [capstone#final-prep] Final preparation · 150 minutes

*Before the first defence*

Check that CI is green on main, the tag is pushed, and the README's quick start runs on a fresh clone.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Repository | # | Participant | Repository |
| --- | --- | --- | --- | --- | --- |
| 1 |  |  | 9 |  |  |
| 2 |  |  | 10 |  |  |
| 3 |  |  | 11 |  |  |
| 4 |  |  | 12 |  |  |
| 5 |  |  | 13 |  |  |
| 6 |  |  | 14 |  |  |
| 7 |  |  | 15 |  |  |
| 8 |  |  | 16 |  |  |

#### [capstone#now-presenting] Now defending

*Now defending*

#### [capstone#peer-review] Follow a classmate's README on a fresh clone, and review their last pull request

*Peer review · 60 minutes*

- Clone the repository of the participant after you in the running order
- Follow its quick start unaided, run its tests, and build its package
- Read its last merged pull request against the course checklist
- Write one strength, one question and one suggestion as an issue on their repository

#### [capstone#review] What the releases showed

*Trainer review*

- **Strongest patterns.** What several releases got right.
- **Common gaps.** What most releases would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#follow-up] One more defect, one more release

*Follow-up task · within two weeks*

- The trainer opens an issue on your repository with a defect report
- You fix it through a pull request with a failing test first, reviewed by a classmate
- You release a patch version with its change log entry and tag
- About an hour; the issue, the pull request and the CI runs are the record

#### [capstone#what-next] Keep going

*After the course*

- **Your repository stays yours:** keep CI green and every change reviewed
- **Next Academy course:** DEV-SWE-204 Testing and Verification of AI-Assisted Code: property-based and mutation testing, and verifying agent-written code

#### [capstone#thanks] Thank you

*SDAIA Academy*

Software Testing, Code Review and Documentation
