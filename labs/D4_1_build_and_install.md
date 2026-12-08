---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "4.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D4_1_build_and_install.html"
---

# Lab 4.1 · Package, document and install the library, with tests in CI (part 1 of 3)

Declare a build backend, build a wheel, install it in a fresh environment and run the tests against the installed package rather than the source folder

Day 4 · Session 1: Building and installing a package

### Goal

regtidy as a package: a build backend declared in `pyproject.toml`, a wheel built with `uv build`, installed in a fresh environment, and the whole suite passing against what was installed rather than the source folder.

## What you need

- The lab's folder: the library after Day 3, with `pyproject.toml` and `uv.lock`, and `install.md` to fill
- uv's guide to build backends: [docs.astral.sh/uv/concepts/build-backend](https://docs.astral.sh/uv/concepts/build-backend/)
- AI policy: **tutor**. An assistant may explain an error from the build; the file and the commands are yours

### Start the lab and read pyproject.toml 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 4.1       # in the course folder
cd ../regtidy-labs/4.1/regtidy
```

Two lines keep the library from being a package: `package = false`, and the pytest setting that adds `src` to the import path. What does each one do?

### Add the build system and build with uv build 7 min

```toml
# file: pyproject.toml
[build-system]
requires = ["uv_build>=0.13,<0.14"]
build-backend = "uv_build"
```

Remove the two lines, then run `uv lock`, `uv sync` and `uv build`. Commit `pyproject.toml` and `uv.lock`; `dist/` stays out of git.

### Look inside the wheel 5 min

```bash
# file: terminal
uv run python -m zipfile -l dist/regtidy-0.3.0-py3-none-any.whl
```

Which files went in, and which did not? Where is the version written?

### Install it in a fresh environment 8 min

```bash
# file: terminal
uv venv ../fresh
uv pip install --python ../fresh dist/regtidy-0.3.0-py3-none-any.whl pytest
```

The fresh environment knows nothing of this folder: only what the wheel installed, and pytest.

### Run the tests against the installed package, then the check 12 min

Copy `tests/` into an empty folder beside the lab, go there, print `regtidy.__file__` with the fresh environment's Python, and run pytest with it (`../fresh/Scripts/python` on Windows, `../fresh/bin/python` elsewhere). Write the commands and what they showed in `install.md`.

```bash
# file: terminal
uv run labs/kit/lab.py check 4.1       # in the course folder
```

### ✱ Stretch

Build with `python -m build` as well (without installing it: `uvx --from build pyproject-build`), and compare the two wheels' file lists.

## Check yourself

1. Why could the suite pass in the lab folder while the wheel is broken?
2. What would a user need to install your wheel, and what would they not need?
3. Which file decides the version in the wheel's name?
