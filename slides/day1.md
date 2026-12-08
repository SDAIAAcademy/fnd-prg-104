---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/slides/day1.html"
---

# Software Testing, Code Review and Documentation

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
