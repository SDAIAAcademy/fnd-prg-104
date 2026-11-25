<!-- academy:title -->
# Software Testing, Code Review and Documentation

اختبار البرمجيات ومراجعة الرموز البرمجية والتوثيق

Data & AI Foundations Track · SDAIA Academy · FND-PRG-104 · Level 100

REPLACE: one line under the title: what participants can do after the course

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
| Day 1 | REPLACE: the theme of this unit, in a few words | REPLACE: the title of Session 1; REPLACE: the title of Session 2; REPLACE: the title of Session 3; REPLACE: the title of Session 4 | [`slides/day1.html`](slides/day1.html) |
| Day 2 | REPLACE: the theme of this unit, in a few words | REPLACE: the title of Session 1; REPLACE: the title of Session 2; REPLACE: the title of Session 3; REPLACE: the title of Session 4 | [`slides/day2.html`](slides/day2.html) |
| Day 3 | REPLACE: the theme of this unit, in a few words | REPLACE: the title of Session 1; REPLACE: the title of Session 2; REPLACE: the title of Session 3; REPLACE: the title of Session 4 | [`slides/day3.html`](slides/day3.html) |
| Day 4 | REPLACE: the theme of this unit, in a few words | REPLACE: the title of Session 1; REPLACE: the title of Session 2; REPLACE: the title of Session 3; REPLACE: the title of Session 4 | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**REPLACE: the name of the fictional organisation every lab works on.** REPLACE: two sentences on the case study and its synthetic data

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | REPLACE: what participants build in lab 1.1 | [`D1_1.html`](labs/D1_1.html) |
| 1.2 | Day 1 · Session 2 | REPLACE: what participants build in lab 1.2 | [`D1_2.html`](labs/D1_2.html) |
| 1.3 | Day 1 · Session 3 | REPLACE: what participants build in lab 1.3 | [`D1_3.html`](labs/D1_3.html) |
| 1.4 | Day 1 · Session 4 | REPLACE: what participants build in lab 1.4 | [`D1_4.html`](labs/D1_4.html) |
| 2.1 | Day 2 · Session 1 | REPLACE: what participants build in lab 2.1 | [`D2_1.html`](labs/D2_1.html) |
| 2.2 | Day 2 · Session 2 | REPLACE: what participants build in lab 2.2 | [`D2_2.html`](labs/D2_2.html) |
| 2.3 | Day 2 · Session 3 | REPLACE: what participants build in lab 2.3 | [`D2_3.html`](labs/D2_3.html) |
| 2.4 | Day 2 · Session 4 | REPLACE: what participants build in lab 2.4 | [`D2_4.html`](labs/D2_4.html) |
| 3.1 | Day 3 · Session 1 | REPLACE: what participants build in lab 3.1 | [`D3_1.html`](labs/D3_1.html) |
| 3.2 | Day 3 · Session 2 | REPLACE: what participants build in lab 3.2 | [`D3_2.html`](labs/D3_2.html) |
| 3.3 | Day 3 · Session 3 | REPLACE: what participants build in lab 3.3 | [`D3_3.html`](labs/D3_3.html) |
| 3.4 | Day 3 · Session 4 | REPLACE: what participants build in lab 3.4 | [`D3_4.html`](labs/D3_4.html) |
| 4.1 | Day 4 · Session 1 | REPLACE: what participants build in lab 4.1 | [`D4_1.html`](labs/D4_1.html) |
| 4.2 | Day 4 · Session 2 | REPLACE: what participants build in lab 4.2 | [`D4_2.html`](labs/D4_2.html) |
| 4.3 | Day 4 · Session 3 | REPLACE: what participants build in lab 4.3 | [`D4_3.html`](labs/D4_3.html) |
| 4.4 | Day 4 · Session 4 | REPLACE: what participants build in lab 4.4 | [`D4_4.html`](labs/D4_4.html) |
<!-- /academy:labs -->

## Capstone

A tagged release of the course library or a chosen utility; in the defence the participant writes a failing test for a defect the assessor reports, then fixes it

**Submission:** REPLACE: what participants submit and how: a public repository link, or a shared folder for a course without code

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

- REPLACE: every source the course cites, with its address, in course.json under "sources"; this list is written from there
<!-- /academy:sources -->
