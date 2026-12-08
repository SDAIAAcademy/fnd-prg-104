---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/slides/day2.html"
---

# Software Testing, Code Review and Documentation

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
