---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
deck: "capstone"
day: 5
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/slides/capstone.html"
---

# Software Testing, Code Review and Documentation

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
