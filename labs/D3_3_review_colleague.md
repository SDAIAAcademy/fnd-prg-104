---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "3.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_3_review_colleague.html"
---

# Lab 3.3 · Review a peer's and an assistant's pull requests (part 1 of 2)

Review the colleague's pull request A against the course checklist for correctness, tests, readability and security, and write comments that each carry a suggested fix

Day 3 · Session 3: Checklists and small pull requests

### Goal

A review of a colleague's pull request against the course checklist: comments that each name the place, the problem and its evidence, and a suggested fix, and a decision.

## What you need

- The lab's folder: `main` after Lab 3.2, the branch `pr-a` by Participant B, its description `pr-a.md`, and `review/pr-a.md` to fill
- The checklist: `labs/kit/review_checklist.md` in the course folder
- AI policy: **off** for your first reading of the diff; **tutor** afterwards, to explain a piece of code. The comments are yours

### Start the lab and read the pull request description 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 3.3       # in the course folder
cd ../regtidy-labs/3.3/regtidy
git log --oneline main..pr-a
```

What does the author say the change does, and how does the author say it was tested?

### Read the diff, file by file 8 min

```bash
# file: terminal
git diff main...pr-a -- tests        # the tests first
git diff main...pr-a -- src
```

Keep the checklist open. Note line numbers as you go: `git show pr-a:src/regtidy/records.py` prints the file as the branch has it.

### Run its tests and try one case the author did not 7 min

```bash
# file: terminal
git switch pr-a
uv run pytest -q
git switch main
```

The tests pass. Would they fail if the function were wrong? Pick a case from the rules of Day 2 that the author did not test, and try it in `uv run python` on the branch.

### Write the comments in review/pr-a.md, each with a suggested fix 12 min

One row per issue: where (file and line on the branch), category, the issue with its evidence (the rule, the input, what happened), and a fix. Then say what is good, and your decision.

### Run the check 5 min

```bash
# file: terminal
uv run labs/kit/lab.py check 3.3       # in the course folder
```

The check compares your rows with the issues the course seeded: where, category, an issue and a fix of a few words each. It does not judge your wording; your trainer and your peer do. The outcome's bar is four of the six seeded issues over Labs 3.3 and 3.4: two here pass at once, and fewer pass when Lab 3.4's review makes up the four.

### ✱ Stretch

Rewrite your sharpest comment so that the author would want to act on it: a question where you are unsure, the evidence first, no word about the person.

## Check yourself

1. Which of your comments could the author check without asking you anything?
2. Which issue would the tests on the branch never have shown, and why?
3. Who should merge this pull request, once it is fixed: the author, you, or someone else?
