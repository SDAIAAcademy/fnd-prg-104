---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/slides/day4.html"
---

# Software Testing, Code Review and Documentation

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
