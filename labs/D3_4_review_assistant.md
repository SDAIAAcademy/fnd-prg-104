---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "3.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_4_review_assistant.html"
---

# Lab 3.4 · Review a peer's and an assistant's pull requests (part 2 of 2)

Review pull request B, drafted with an assistant, against the same checklist: correctness, tests, readability and security

Day 3 · Session 4: Code drafted with an assistant

### Goal

A review of a pull request drafted with a coding assistant, held to the same checklist as a colleague's: correctness, tests, readability and security, with a fix for every comment and a decision.

## What you need

- The lab's folder: `main` after Lab 3.2, the branch `pr-b` by Participant C, its description `pr-b.md`, and `review/pr-b.md` to fill
- The same checklist, and section R of the specification at the top of `results.py`
- AI policy: **off** for your first reading of the diff; **tutor** afterwards. No assistant was run to make this pull request: the course wrote it in the style such drafts often have

### Start the lab and read the pull request description 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 3.4       # in the course folder
cd ../regtidy-labs/3.4/regtidy
```

List each claim the description makes. You will check every one against the code.

### Read the diff and ask what each line is for 8 min

```bash
# file: terminal
git diff main...pr-b
```

For each changed line: which rule of section R asks for it? A line no rule asks for needs a reason from the author.

### Run its tests and read them as a reviewer 6 min

```bash
# file: terminal
git switch pr-b
uv run pytest -q
git switch main
```

The description says the change was tested. Run the whole suite, not only the new file: what does it say? What does the new test assert, and is that what the rules want?

### Write the comments in review/pr-b.md, each with a suggested fix 12 min

Same table as Lab 3.3. The author is Participant C, who drafted with an assistant and still owns every line: address the comments to the change, not to the tool.

### Run the check 6 min

```bash
# file: terminal
uv run labs/kit/lab.py check 3.4       # in the course folder
```

### ✱ Stretch

Write the paragraph a merger reads first: your decision (approve, comment or request changes), the one issue that decides it, and what must happen to anything already exposed.

## Check yourself

1. Which claim of the description did the code not support?
2. Which issue would still matter after the branch is deleted, and what must happen to it?
3. Was any issue here one you would not expect from a colleague? Would you review the colleague's code less carefully because of it?
