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
| Day 3 | Isolating and reviewing | Test doubles for files and the clock; Test doubles for the network; Checklists and small pull requests; Assistant-generated code held to the same standard | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Documenting and releasing | README, docstrings and reference pages; Building and installing a package; Tests in CI on each pull request; Semantic versioning, change log and release | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone: a tagged release and its defence |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**The running events organiser.** A private company that organises public running races in one unnamed city. Its volunteers wrote regtidy, a small untested Python library that cleans race registrations and results; every lab makes that library more trustworthy. All data is synthetic: runners are codes and syllable-built pseudo-names, and people appear only as roles.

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
| 4.1 | Day 4 · Session 1 | Package, document and install the library, with tests in CI (part 1 of 3) | [`D4_1_readme_and_reference.html`](labs/D4_1_readme_and_reference.html) |
| 4.2 | Day 4 · Session 2 | Package, document and install the library, with tests in CI (part 2 of 3) | [`D4_2_build_and_install.html`](labs/D4_2_build_and_install.html) |
| 4.3 | Day 4 · Session 3 | Package, document and install the library, with tests in CI (part 3 of 3) | [`D4_3_ci.html`](labs/D4_3_ci.html) |
| 4.4 | Day 4 · Session 4 | Addition: a tagged release | [`D4_4_release.html`](labs/D4_4_release.html) |
<!-- /academy:labs -->

## Capstone

A tagged release of the course library or a chosen utility; in the defence the participant writes a failing test for a defect the assessor reports, then fixes it

**Submission:** see course.json; written in full below.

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
<!-- /academy:sources -->
