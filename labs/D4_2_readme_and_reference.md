---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "4.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_2_readme_and_reference.html"
---

# Lab 4.2 · Package, document and install the library, with tests in CI (part 2 of 3)

Write a README a stranger can follow and reference pages generated from the docstrings with pdoc

Day 4 · Session 2: README, docstrings and reference pages

### Goal

A README a stranger can follow: what the library does, how to install it, a quick start that runs as written, how to run the tests, and its known limits; a docstring on every public function; and reference pages generated from them with pdoc.

## What you need

- The lab's folder: the packaged library after Lab 4.1, its short README, and `peer.md` to fill
- A peer from another table, for the last step
- AI policy: **off** for your first draft of the README; **tutor** afterwards, for feedback on it. The quick start's output must come from running it, not from an assistant

### Start the lab and read the current README 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 4.2       # in the course folder
cd ../regtidy-labs/4.2/regtidy
uv sync
```

Read it as a stranger would. Which of their first five questions does it answer?

### Write the README: what, install, quick start, tests, known limits 12 min

One section each. The quick start is a ```` ```python ```` block that cleans `data/registrations.csv` and prints what happened; run it, and write the output you saw under it. The known limits come from the specification's rules: which inputs, writing systems and calendars does the library not handle?

### Check that every public function has a docstring 6 min

```bash
# file: terminal
uv run python -c "import ast, pathlib; [print(p.name, n.name) for p in pathlib.Path('src/regtidy').glob('*.py') for n in ast.parse(p.read_text(encoding='utf-8')).body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and not n.name.startswith('_') and not ast.get_docstring(n)]"
```

The command lists the public names without one. Write each docstring as a promise: what goes in, what comes out, which rule it follows.

### Generate the reference pages with pdoc and open them 6 min

```bash
# file: terminal
uv run pdoc regtidy -o docs/reference
```

Open `docs/reference/index.html` in a browser. The pages are generated, so they are not committed (`docs/reference/` is in `.gitignore`).

### A peer follows your quick start unaided; run the check 8 min

Your peer clones your lab folder (`git clone` works on a folder path) and follows the README without asking you anything. Note where they hesitated in `peer.md`, fix the README, and commit.

```bash
# file: terminal
uv run labs/kit/lab.py check 4.2       # in the course folder
```

### ✱ Stretch

Add an example to one docstring in the `>>>` form and run it as a test with `uv run python -m doctest -v src/regtidy/times.py`.

## Check yourself

1. Where did your peer stop, and what did that tell you about the README?
2. Which known limit would matter most to a runner, rather than to a developer?
3. What happens to the reference pages when a docstring changes?
