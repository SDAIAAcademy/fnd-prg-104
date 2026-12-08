<!-- academy:title -->
# Software Testing, Code Review and Documentation

اختبار البرمجيات ومراجعة الرموز البرمجية والتوثيق

Data & AI Foundations Track · SDAIA Academy · FND-PRG-104 · Level 100

Make a small Python library trustworthy: tests designed from its specification, reviews that find real issues, documentation a stranger can follow and a release checked on every change

Participants take a small, untested data-cleaning library and make it trustworthy. They write unit and integration tests, design cases from a specification, isolate files, time and network calls with fixtures and test doubles, review each other's pull requests against a checklist, write a README and reference documentation, and package the library so it installs and passes its tests in a clean environment. Property and mutation testing and the verification of agent-written code follow in DEV-SWE-204.

**Format:** Intensive: 4 teaching days and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/fnd-prg-104/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Distinguish unit, integration and end-to-end tests, and explain what each can and cannot show, given a data pipeline with five reported defects | Awareness | each defect assigned to the cheapest test level that catches it, correct for four of five |
| LO2 | Design test cases from a specification using equivalence partitions, boundary values and error cases, given a specification for normalising dates and Arabic and English names | Applied | cases traced to the specification's rules that expose two of three seeded defects |
| LO3 | Implement unit and integration tests with fixtures and test doubles for files, time and network calls, given the untested library and a fake web service | Applied | a suite that passes on a clean checkout in under a minute and reports coverage |
| LO4 | Review a pull request for correctness, tests, readability and security, and write actionable comments, given two pull requests with seeded issues, one written by a colleague and one by an assistant | Applied | comments that find at least four of six seeded issues, each with a suggested fix |
| LO5 | Prepare a README and reference documentation, and package the library for installation, given the tested library and a standard project metadata file | Applied | a package that installs and passes its tests in a fresh environment, with a README a peer follows unaided |
| LO6 | Deliver a tested, reviewed and documented release with automated checks on every change, given a repository with continuous integration (CI) | Performance | a tagged release, a CI run that fails on a seeded regression, and a short defence |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | What to test | Tests as executable specification; Reading failures and testing errors; Test levels and their costs; What coverage hides | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Designing tests | Partitions and boundary values; Empty, missing and mixed-script text; Fixtures and parametrised tests; Regression tests from bug reports | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Isolating and reviewing | Test doubles for files and the clock; Test doubles for the network; Checklists and small pull requests; Code drafted with an assistant | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Documenting and releasing | Building and installing a package; README, docstrings and reference pages; Tests in CI on each pull request; Semantic versioning, change log and release | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone: a tagged release and its defence |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**The running events organiser.** A private company that organises public running races in one unnamed city. Its volunteers wrote regtidy, a small untested Python library that cleans race registrations and results; every lab makes that library more trustworthy. All data is synthetic: runners are codes and pseudo-names made of invented words, and people appear only as roles.

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | First tests for an untested cleaning function (part 1 of 3) | [`D1_1_first_tests.html`](labs/D1_1_first_tests.html) |
| 1.2 | Day 1 · Session 2 | First tests for an untested cleaning function (part 2 of 3) | [`D1_2_error_tests.html`](labs/D1_2_error_tests.html) |
| 1.3 | Day 1 · Session 3 | Addition: five reported defects, sorted by test level | [`D1_3_test_levels.html`](labs/D1_3_test_levels.html) |
| 1.4 | Day 1 · Session 4 | First tests for an untested cleaning function (part 3 of 3) | [`D1_4_coverage.html`](labs/D1_4_coverage.html) |
| 2.1 | Day 2 · Session 1 | Hunt seeded defects with partition and boundary cases (part 1 of 2) | [`D2_1_partitions.html`](labs/D2_1_partitions.html) |
| 2.2 | Day 2 · Session 2 | Hunt seeded defects with partition and boundary cases (part 2 of 2) | [`D2_2_text_cases.html`](labs/D2_2_text_cases.html) |
| 2.3 | Day 2 · Session 3 | Addition: one table of cases, one parametrised test | [`D2_3_parametrised.html`](labs/D2_3_parametrised.html) |
| 2.4 | Day 2 · Session 4 | Addition: three bug reports, three regression tests | [`D2_4_regressions.html`](labs/D2_4_regressions.html) |
| 3.1 | Day 3 · Session 1 | Isolate file, clock and network dependencies (part 1 of 2) | [`D3_1_files_and_clock.html`](labs/D3_1_files_and_clock.html) |
| 3.2 | Day 3 · Session 2 | Isolate file, clock and network dependencies (part 2 of 2) | [`D3_2_network.html`](labs/D3_2_network.html) |
| 3.3 | Day 3 · Session 3 | Review a peer's and an assistant's pull requests (part 1 of 2) | [`D3_3_review_colleague.html`](labs/D3_3_review_colleague.html) |
| 3.4 | Day 3 · Session 4 | Review a peer's and an assistant's pull requests (part 2 of 2) | [`D3_4_review_assistant.html`](labs/D3_4_review_assistant.html) |
| 4.1 | Day 4 · Session 1 | Package, document and install the library, with tests in CI (part 1 of 3) | [`D4_1_build_and_install.html`](labs/D4_1_build_and_install.html) |
| 4.2 | Day 4 · Session 2 | Package, document and install the library, with tests in CI (part 2 of 3) | [`D4_2_readme_and_reference.html`](labs/D4_2_readme_and_reference.html) |
| 4.3 | Day 4 · Session 3 | Package, document and install the library, with tests in CI (part 3 of 3) | [`D4_3_ci.html`](labs/D4_3_ci.html) |
| 4.4 | Day 4 · Session 4 | Addition: a tagged release | [`D4_4_release.html`](labs/D4_4_release.html) |
<!-- /academy:labs -->

## Capstone

A tagged release of the course library or a chosen utility; in the defence the participant writes a failing test for a defect the assessor reports, then fixes it

Each participant releases the course library as they left it after Lab 4.4, or a small utility of
their own with a specification they can test against, on a public repository with CI on a hosted
service (GitHub Actions; Forgejo Actions and GitLab CI are equivalent). The defence defects are
the assessor's and are not published.

**Submission:** Individual. A public GitHub repository link holding a tagged release (v1.0.0 or later) of the course library or a chosen utility: the tests with coverage, the CI workflow with one run that failed on a seeded regression and the run that passed after the fix, the reviewed pull requests, the README, the reference pages, the change log and the built package, with the history kept. On the capstone day: five minutes in which the participant writes a failing test for a defect the assessor reports, then fixes it, and three minutes of questions on the code, including any code an assistant generated.

| Rubric criterion (capstone release) | Weight |
|---|---|
| Tests: the suite passes on a clean checkout in under a minute, reports coverage, and its cases are traced to the rules they test, including empty, missing and Arabic text | 25 |
| Continuous integration: a workflow runs the tests on every push and pull request; one run failed on a seeded regression and a later run passed after the fix | 20 |
| Review: every change reached main through a pull request with a review, comments were answered, and code an assistant generated was reviewed like any other | 15 |
| Documentation: a README a peer followed unaided, reference pages generated from docstrings, and the known limits stated | 20 |
| Package and release: the package builds, installs and passes its tests in a fresh environment; the tag, the version and the change log agree | 15 |
| Responsible fixtures: every fixture is synthetic, with no secret and no personal data | 5 |

The rubric scores the repository only. The live defence is scored on its own (15% of the course)
and is not scored again in the rubric.

## Assessment

| Component | Weight |
|---|---|
| Supervised AI-off test-design check | 20% |
| Labs | 30% |
| Capstone release on a rubric | 35% |
| Live defence | 15% |

- **Passing:** 65% overall, at least 60% on the supervised check, and a passed defence.
- **Authenticity:** Supervised test-design check without assistance; inspection of commit history and CI logs; the live defence on the participant's own code.
- **Certificate:** completion with assessed work.
- **AI use:** AI-off for the first tests in each lab and the supervised check. AI-tutor for test ideas and documentation feedback. AI-full for the capstone, where generated code must pass review and be explained in the defence.
- The labs are scored as the five lab lines of the catalog entry, 6% each, each line checked by its
  labs' kit checks (for the seeded defects and the reviews, the outcome's bar is the total over the
  line's two labs, two of three and four of six, and each lab's check counts the other lab's work
  when its own share falls short): first tests (labs 1.1, 1.2 and 1.4), seeded defects (2.1 and 2.2), isolated
  dependencies (3.1 and 3.2), reviews (3.3 and 3.4), and package, documentation and CI (4.1 to
  4.3). The four labs marked "Addition" (1.3, 2.3, 2.4 and 4.4) are practice and are not scored.
- **Not written yet:** the supervised AI-off test-design check (its paper and its key) and the
  defence marking guide's final form. The capstone deck marks the check's 40-minute slot.

## Public and private material

Decided before the first commit:

- **Public, in this repository:** every lab's reference solution (`labs/solutions/`), the run of
  all of them (`uv run labs/solutions/run.py all`), and the answer key of the labs
  (`labs/solutions/answer_key.md`), including the seeded defects and the six seeded review issues.
  Lab answers are public because the labs are practice with automatic checks; what is assessed is
  the participant's own repository and its history.
- **Private, kept by the Academy outside this repository:** the defence defects for each release,
  the defence marking guide and the rubric marking notes. Publishing them would defeat the defence.
- The practice questions in `assessments/bank.json` are public; exam items are not kept here.
  The bank is written by `uv run labs/_tools/make_bank.py`, which holds every question; edit the
  script, not the JSON.

## Responsible use

Covers tests for Arabic text and missing values that would otherwise fail some users silently, review for secrets and personal data in fixtures, and documenting known limits. All fixtures are synthetic.

In this course only the library's code and its synthetic data are ever given to an assistant.
The rule follows section 3.5 (Privacy and Security) of SDAIA's Generative AI Guidelines for
Government, which limits generative AI tools to data classified as public
(https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf); the
course applies it to the case organiser, a private company, as its own rule. Every token in the course is invented
and starts `fprg104_demo_`; no lab calls a hosted model, and the pull request "drafted with an
assistant" in Lab 3.4 was written by the course in that style.

## How the course is organised

Four teaching days of four one-hour sessions (25 or 30 minutes of ideas, then a lab of 35 or 30
minutes), then a capstone day. Minutes: instruction 420, labs 540 (twelve of 35 and four of 30),
guided self-study 360 (pre-work 90, after Days 1, 2 and 3 30 each, the capstone repository 120,
the tracked follow-up task 60), assessment 120 (the supervised check 40, the live failing test and
fix of 5 minutes for 16 participants), capstone 360 (opening 15, final preparation 150, defence
questions 3 minutes and changeovers 1 minute for 16 participants, peer review 60, trainer review
46, follow-up brief 25). Total 1,800 minutes, the entry's 30 hours.

**Pre-work (90 minutes, guided):** install uv and git, clone this repository, run
`uv run labs/kit/lab.py list`, start Lab 1.1 once to check that the kit works on your computer,
and read the specification at the top of `labs/kit/library/src/regtidy/times.py`.

## How the labs work

The labs are pages in `labs/`. Each one starts from its own folder, written by the course's kit,
so no lab needs the result of another:

    uv run labs/kit/lab.py start 2.1      # writes ../regtidy-labs/2.1/regtidy, a git repository
    uv run labs/kit/lab.py check 2.1      # is the evidence of the lab there?

The folder holds the library as the course has it at that point (`labs/kit/library/` plus the
reference work of the earlier labs), with tests, data and the fake results service. Checks run
your tests on the library and on broken copies of it: a test that cannot fail proves nothing. See
`labs/README.md` for the kit, the reference solutions and how they are run.

The catalog entry's five lab lines are carried by the labs below, each marked "part n of m" with
the entry's wording (the first line's third part, Lab 1.4, follows the addition Lab 1.3, because
the session on coverage comes after the one on test levels); the four labs that are not under an entry line are titled "Addition".

| Entry lab line | Labs |
|---|---|
| First tests for an untested cleaning function | 1.1, 1.2, 1.4 |
| Hunt seeded defects with partition and boundary cases | 2.1, 2.2 |
| Isolate file, clock and network dependencies | 3.1, 3.2 |
| Review a peer's and an assistant's pull requests | 3.3, 3.4 |
| Package, document and install the library, with tests in CI | 4.1, 4.2, 4.3 |
| Additions | 1.3, 2.3, 2.4, 4.4 |

## Prerequisites

- FND-PRG-101 Python Programming for Data and AI
- FND-PRG-102 Command Line, Git and Reproducible Environments

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Test runner and coverage:** pytest with coverage.py, unittest
- **Documentation generator:** Sphinx, pdoc
- **Package build to the standard metadata format:** uv build, python -m build
- **Continuous integration:** Forgejo Actions, GitLab CI, GitHub Actions
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Testing

- [pytest documentation: how to write and report assertions in tests](https://docs.pytest.org/en/stable/how-to/assert.html)
- [pytest documentation: how to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [pytest documentation: how to parametrize fixtures and test functions](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [pytest documentation: how to use temporary directories and files in tests](https://docs.pytest.org/en/stable/how-to/tmp_path.html)
- [pytest documentation: how to monkeypatch and mock modules and environments](https://docs.pytest.org/en/stable/how-to/monkeypatch.html)
- [pytest documentation: exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html)
- [pytest documentation: API reference (pytest.param)](https://docs.pytest.org/en/stable/reference/reference.html)
- [coverage.py documentation: branch coverage measurement](https://coverage.readthedocs.io/en/latest/branch.html)

### Documentation, packaging and release

- [pdoc documentation](https://pdoc.dev/docs/pdoc.html)
- [Python Packaging User Guide: writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [uv documentation: the uv build backend](https://docs.astral.sh/uv/concepts/build-backend/)
- [uv documentation: building and publishing a package](https://docs.astral.sh/uv/guides/package/)
- [Semantic Versioning 2.0.0](https://semver.org/)
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)

### Continuous integration

- [GitHub Actions documentation: workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Forgejo documentation: Forgejo Actions overview](https://forgejo.org/docs/latest/user/actions/overview/)
- [astral-sh/setup-uv: set up uv in GitHub Actions](https://github.com/astral-sh/setup-uv)

### National references

- [SDAIA: Generative Artificial Intelligence Guidelines for Government (2025), section 3.5 Privacy and Security](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
<!-- /academy:sources -->
