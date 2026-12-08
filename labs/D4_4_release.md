---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "4.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_4_release.html"
---

# Lab 4.4 · Addition: a tagged release

Addition to the entry's labs: choose the next version by semantic versioning, write the change log, tag the release once the local CI passes, and plan the capstone

Day 4 · Session 4: Semantic versioning, change log and release

### Goal

A first release of regtidy: a version number chosen by semantic versioning, a change log written for its users, the version set in one place agreeing with the other, and an annotated tag on a commit the local CI has passed. Then a plan for your capstone.

> **An addition.** This lab is not one of the catalog entry's lab lines; it practises the entry's topic "semantic versioning and a change log" and prepares the capstone's tagged release.

## What you need

- The lab's folder: the library after Lab 4.3, with its workflow, and `CAPSTONE.md` to fill
- The change log format: [keepachangelog.com](https://keepachangelog.com/en/1.1.0/); the versioning rules: [semver.org](https://semver.org/spec/v2.0.0.html)
- AI policy: **tutor** for feedback on the change log; your capstone plan is yours

### Start the lab and list the changes since 0.3.0 5 min

```bash
# file: terminal
uv run labs/kit/lab.py start 4.4       # in the course folder
cd ../regtidy-labs/4.4/regtidy
```

The course's labs changed the library: list every change a user of 0.3.0 would notice, from Day 1 to Day 4. Which of them breaks code that called 0.3.0?

### Choose the version number and say why 4 min

One sentence: the number, and the change that decides it.

### Write CHANGELOG.md 7 min

A dated entry for the new version with Changed, Added and Fixed headings, in words a registration desk can read. Name the rule each fix restores.

### Set the version, run the local CI and tag the release 8 min

Set the version in `pyproject.toml` and in `src/regtidy/__init__.py`, run `uv lock`, and commit. Run the local runner on `main`; only when it passes:

```bash
# file: terminal
git tag -a vX.Y.Z -m "regtidy X.Y.Z"      # your version
uv run labs/kit/lab.py check 4.4       # in the course folder
```

### Write your capstone plan 6 min

In `CAPSTONE.md`: the library or utility, what you will test, the CI service, the documentation still missing, the version you will release, where generated code is used and how you will check it, and the known limits.

### ✱ Stretch

Write the release note that a colleague at the registration desk would read: three sentences, no function names.

## Check yourself

1. Which single change decided the version number?
2. Where is the version written, and what keeps the two places in agreement?
3. Why tag only after the local CI has passed?
