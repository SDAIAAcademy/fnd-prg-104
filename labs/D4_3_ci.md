---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "4.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_3_ci.html"
---

# Lab 4.3 · Package, document and install the library, with tests in CI (part 3 of 3)

Write a CI workflow with the locked environment and coverage, and run it locally: red on a seeded regression, green after the fix

Day 4 · Session 3: Tests in CI on each pull request

### Goal

A CI workflow that installs the locked environment and runs the tests with coverage on every push and pull request; run with the local runner, it fails on a branch carrying a regression and passes once that branch is fixed.

## What you need

- The lab's folder: the packaged, documented library, the workflow skeleton `.github/workflows/tests.yml`, and the branch `seeded-regression` by Participant B
- The local runner, `labs/kit/ci_local.py`: it runs the workflow on a fresh clone of a commit, as a CI service would. No hosted service or account is needed for this lab
- AI policy: **tutor**. An assistant may explain a workflow key; the workflow is yours

### Start the lab and read the workflow skeleton 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 4.3       # in the course folder
cd ../regtidy-labs/4.3/regtidy
```

When does the workflow run? What does each step need from the one before it?

### Write .github/workflows/tests.yml 9 min

Replace each TODO with a step: install uv with `astral-sh/setup-uv` pinned to a version, install the environment with `uv sync --locked`, run the tests with branch coverage, report the coverage. Commit it on `main`.

### Run it with the local runner on main 5 min

```bash
# file: terminal
uv run labs/kit/ci_local.py ../regtidy-labs/4.3/regtidy       # in the course folder
```

It reads the workflow as committed on `main`, clones the commit into a temporary folder, with no `.venv` and no uncommitted file, and runs your steps. An uncommitted change is not run or tested: commit first. A job that runs no command fails: it checked nothing.

### Run it on the seeded-regression branch and read the red log 6 min

```bash
# file: terminal
uv run labs/kit/ci_local.py ../regtidy-labs/4.3/regtidy --ref seeded-regression
```

Which tests failed, which rules do their names point to, and which line of the branch's change broke them? `git diff main...seeded-regression` shows the change.

### Fix the regression on that branch and run it again 7 min

`git switch seeded-regression`, fix the code (not the tests), commit, and `git switch main`. Run the local runner on the branch again: it still uses the workflow committed on `main`, as a CI service checks a pull request into main.

### Run the check 5 min

```bash
# file: terminal
uv run labs/kit/lab.py check 4.3       # in the course folder
```

The check runs the local runner three times (main, the regression's commit, the fixed branch), so it takes longer than the others: under a minute on the build machine.

### ✱ Stretch

Add a step that fails when coverage falls below the level you have now: `uv run coverage report --fail-under=...`.

## Check yourself

1. Why does the workflow use `--locked`, and what would happen without it?
2. Which test names told you where to look, before you opened the diff?
3. What does a hosted service add that the local runner does not?
