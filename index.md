---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/index.html"
---

# Software Testing, Code Review and Documentation

اختبار البرمجيات ومراجعة الرموز البرمجية والتوثيق

Data & AI Foundations Track · 4 teaching days + capstone day · 30 hours · Level 100

Make a small Python library trustworthy: tests designed from its specification, reviews that find real issues, documentation a stranger can follow and a release checked on every change

Participants take a small, untested data-cleaning library and make it trustworthy. They write unit and integration tests, design cases from a specification, isolate files, time and network calls with fixtures and test doubles, review each other's pull requests against a checklist, write a README and reference documentation, and package the library so it installs and passes its tests in a clean environment. Property and mutation testing and the verification of agent-written code follow in DEV-SWE-204.

**Who it is for:** Beginners. Graduates and career changers heading for analysis, data science, data engineering or AI engineering courses, and computing graduates whose degree did not require testing, version control or reproducible environments.

**Format:** Intensive: 4 teaching days and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**The running events organiser.** A private company that organises public running races in one unnamed city, whose volunteers wrote regtidy, a small untested Python library that cleans race registrations and results: finish times, birth dates and age categories on race day, Arabic and English names, the registration file and paginated results from the timing contractor's web service. Every lab works on that library and on synthetic registrations of two races, with planted defects, a fake results service and two pull requests with seeded issues; runners appear only as codes and pseudo-names made of invented words, and people only as roles.

## The course

### Day 1: What to test

Slides: https://sdaiaacademy.github.io/fnd-prg-104/slides/day1.md

- **Session 1: Tests as executable specification**
  - Turn a written rule into a test with one assert
  - Run a test suite with pytest and read its summary
  - Show that a test can fail by breaking the code on purpose
  - [Lab 1.1: First tests for an untested cleaning function (part 1 of 3) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_1_first_tests.html)
- **Session 2: Reading failures and testing errors**
  - Test that bad input raises the right error with pytest.raises
  - Keep one reason to fail per test
  - Read a failure report and go from it to the defect
  - [Lab 1.2: First tests for an untested cleaning function (part 2 of 3) (30 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_2_error_tests.html)
- **Session 3: Test levels and their costs**
  - Distinguish unit, integration and end-to-end tests by what they exercise
  - Find where a reported defect lives in the code
  - Choose the cheapest test level that catches a defect
  - [Lab 1.3: Addition: five reported defects, sorted by test level (30 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_3_test_levels.html)
- **Session 4: What coverage hides**
  - Measure line and branch coverage with coverage.py
  - Read a coverage report for the lines and branches no test ran
  - Explain why full coverage can still hide a defect
  - [Lab 1.4: First tests for an untested cleaning function (part 3 of 3) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D1_4_coverage.html)

### Day 2: Designing tests

Slides: https://sdaiaacademy.github.io/fnd-prg-104/slides/day2.md

- **Session 1: Partitions and boundary values**
  - Split the inputs of a rule into equivalence partitions
  - Pick boundary values on both sides of each edge
  - Trace every case to the rule it tests
  - [Lab 2.1: Hunt seeded defects with partition and boundary cases (part 1 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_1_partitions.html)
- **Session 2: Empty, missing and mixed-script text**
  - Design cases for empty and missing values
  - Design cases for Arabic and English text: digits, diacritics, alef forms, mixed script
  - Record a defect against the rule it breaks
  - [Lab 2.2: Hunt seeded defects with partition and boundary cases (part 2 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_2_text_cases.html)
- **Session 3: Fixtures and parametrised tests**
  - Write a parametrised test with readable case ids
  - Write a fixture and use it from several tests
  - Use a temporary folder for files a test writes
  - [Lab 2.3: Addition: one table of cases, one parametrised test (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_3_parametrised.html)
- **Session 4: Regression tests from bug reports**
  - Reduce a bug report to the smallest failing test
  - Fix the code until that test passes, without breaking others
  - Keep the regression test, named for the behaviour
  - [Lab 2.4: Addition: three bug reports, three regression tests (30 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D2_4_regressions.html)

### Day 3: Isolating and reviewing

Slides: https://sdaiaacademy.github.io/fnd-prg-104/slides/day3.md

- **Session 1: Test doubles for files and the clock**
  - Write file tests in a temporary folder
  - Take the clock out of a function by passing the day in
  - Name the kinds of test double: stub, fake, mock
  - [Lab 3.1: Isolate file, clock and network dependencies (part 1 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_1_files_and_clock.html)
- **Session 2: Test doubles for the network**
  - Unit-test code that calls a web service with a stub
  - Integration-test it against a fake service that keeps the real contract
  - Test retries and errors without waiting
  - [Lab 3.2: Isolate file, clock and network dependencies (part 2 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_2_network.html)
- **Session 3: Checklists and small pull requests**
  - Review a diff against a checklist
  - Write a comment that names the problem, the evidence and a suggested fix
  - Spot personal data and secrets in code and fixtures
  - [Lab 3.3: Review a peer's and an assistant's pull requests (part 1 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_3_review_colleague.html)
- **Session 4: Code drafted with an assistant**
  - Review a diff drafted with an assistant against the same checklist
  - Check each claim of a generated change against the code and the rules
  - Decide to approve, comment or request changes, and say why
  - [Lab 3.4: Review a peer's and an assistant's pull requests (part 2 of 2) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_4_review_assistant.html)

### Day 4: Documenting and releasing

Slides: https://sdaiaacademy.github.io/fnd-prg-104/slides/day4.md

- **Session 1: Building and installing a package**
  - Declare a build backend in pyproject.toml
  - Build a wheel and read what is inside
  - Test the installed package, not the source folder
  - [Lab 4.1: Package, document and install the library, with tests in CI (part 1 of 3) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_1_build_and_install.html)
- **Session 2: README, docstrings and reference pages**
  - Write a README with a quick start a stranger can follow
  - Write docstrings that state what a function promises
  - Generate reference pages from docstrings with pdoc
  - [Lab 4.2: Package, document and install the library, with tests in CI (part 2 of 3) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_2_readme_and_reference.html)
- **Session 3: Tests in CI on each pull request**
  - Write a CI workflow that installs the locked environment and runs the tests
  - Read a failing run and find the change that broke it
  - Explain why CI starts from a clean checkout
  - [Lab 4.3: Package, document and install the library, with tests in CI (part 3 of 3) (35 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_3_ci.html)
- **Session 4: Semantic versioning, change log and release**
  - Choose the next version with semantic versioning
  - Write a change log entry for users
  - Tag a release that CI has checked
  - [Lab 4.4: Addition: a tagged release (30 min)](https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_4_release.html)

### Capstone: Capstone: a tagged release and its defence

Slides: https://sdaiaacademy.github.io/fnd-prg-104/slides/capstone.md

## Capstone

A tagged release of the course library or a chosen utility; in the defence the participant writes a failing test for a defect the assessor reports, then fixes it

**What you submit:** Individual. A public GitHub repository link holding a tagged release (v1.0.0 or later) of the course library or a chosen utility: the tests with coverage, the CI workflow with one run that failed on a seeded regression and the run that passed after the fix, the reviewed pull requests, the README, the reference pages, the change log and the built package, with the history kept. On the capstone day: five minutes in which the participant writes a failing test for a defect the assessor reports, then fixes it, and three minutes of questions on the code, including any code an assistant generated.

**Rubric:**

- Tests: the suite passes on a clean checkout in under a minute, reports coverage, and its cases are traced to the rules they test, including empty, missing and Arabic text: 25%
- Continuous integration: a workflow runs the tests on every push and pull request; one run failed on a seeded regression and a later run passed after the fix: 20%
- Review: every change reached main through a pull request with a review, comments were answered, and code an assistant generated was reviewed like any other: 15%
- Documentation: a README a peer followed unaided, reference pages generated from docstrings, and the known limits stated: 20%
- Package and release: the package builds, installs and passes its tests in a fresh environment; the tag, the version and the change log agree: 15%
- Responsible fixtures: every fixture is synthetic, with no secret and no personal data: 5%

## Outcomes

- **LO1** Distinguish unit, integration and end-to-end tests, and explain what each can and cannot show, given a data pipeline with five reported defects (Awareness) Evidence: each defect assigned to the cheapest test level that catches it, correct for four of five
- **LO2** Design test cases from a specification using equivalence partitions, boundary values and error cases, given a specification for normalising dates and Arabic and English names (Applied) Evidence: cases traced to the specification's rules that expose two of three seeded defects
- **LO3** Implement unit and integration tests with fixtures and test doubles for files, time and network calls, given the untested library and a fake web service (Applied) Evidence: a suite that passes on a clean checkout in under a minute and reports coverage
- **LO4** Review a pull request for correctness, tests, readability and security, and write actionable comments, given two pull requests with seeded issues, one written by a colleague and one by an assistant (Applied) Evidence: comments that find at least four of six seeded issues, each with a suggested fix
- **LO5** Prepare a README and reference documentation, and package the library for installation, given the tested library and a standard project metadata file (Applied) Evidence: a package that installs and passes its tests in a fresh environment, with a README a peer follows unaided
- **LO6** Deliver a tested, reviewed and documented release with automated checks on every change, given a repository with continuous integration (CI) (Performance) Evidence: a tagged release, a CI run that fails on a seeded regression, and a short defence

## Tools

- **Test runner and coverage:** pytest with coverage.py, unittest
- **Documentation generator:** Sphinx, pdoc
- **Package build to the standard metadata format:** uv build, python -m build
- **Continuous integration:** Forgejo Actions, GitLab CI, GitHub Actions

## Prerequisites

- FND-PRG-101 Python Programming for Data and AI
- FND-PRG-102 Command Line, Git and Reproducible Environments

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

---

SDAIA Academy · Data & AI Foundations Track · Software Testing, Code Review and Documentation

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-08 · commit bec9e19
