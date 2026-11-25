"""The check of each lab: is the evidence there? Run through  uv run labs/kit/lab.py check <lab>.

Most checks run your tests twice: on the library as it should be (they must pass) and on broken
copies of it (they must fail). A test that cannot fail proves nothing.
"""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

from common import KIT, LIBRARY, SOLUTIONS, copy_repo, pytest_in, remove, run, say, sync, venv_python

SRC = Path("src") / "regtidy"


# ------------------------------------------------------------------ helpers

def ready(repo: Path) -> Path:
    sync(repo)
    return venv_python(repo)


def test_count(path: Path) -> int:
    if not path.exists():
        return 0
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name.startswith("test"))


def failed_count(output: str) -> int:
    match = re.search(r"(\d+) failed", output)
    return int(match.group(1)) if match else 0


def with_files(repo: Path, python: Path, files: dict[Path, str], *pytest_args: str) -> tuple[int, str]:
    """Run pytest on a throw-away copy of repo in which some files are replaced."""
    copy = copy_repo(repo)
    try:
        for rel, text in files.items():
            (copy / rel).parent.mkdir(parents=True, exist_ok=True)
            (copy / rel).write_text(text, encoding="utf-8")
        code, out, _ = pytest_in(copy, python, *pytest_args)
        return code, out
    finally:
        remove(copy)


def broken(repo: Path, rel: Path, *pairs: str) -> dict[Path, str]:
    """A copy of one file with each (old, new) pair replaced; empty when a pair is not found."""
    text = (repo / rel).read_text(encoding="utf-8")
    for old, new in zip(pairs[::2], pairs[1::2]):
        if old not in text:
            return {}
        text = text.replace(old, new, 1)
    return {rel: text}


def caught(repo: Path, python: Path, copies: dict[str, dict[Path, str]], *pytest_args: str) -> int:
    count = 0
    for label, files in copies.items():
        if not files:
            say(False, f"broken copy '{label}': the code it changes is not there in your version")
            continue
        code, _ = with_files(repo, python, files, *pytest_args)
        count += say(code != 0, f"broken copy '{label}' {'caught' if code else 'NOT caught'}")
    return count


# ------------------------------------------------------------------ Day 1

def check_1_1(repo: Path) -> bool:
    test_file = repo / "tests" / "test_times.py"
    n = test_count(test_file)
    if not say(n >= 5, f"tests/test_times.py holds {n} tests (at least 5)"):
        return False
    python = ready(repo)
    code, out, _ = pytest_in(repo, python, "tests/test_times.py")
    ok = say(code == 0, "they pass on the library as it is")
    times = SRC / "times.py"
    copies = {
        "Arabic-Indic digits ignored (T3)": broken(repo, times, ".translate(_ARABIC_DIGITS)", "", r"\d{1,2}):)?(\d{2}):(\d{2})", r"[0-9]{1,2}):)?([0-9]{2}):([0-9]{2})"),
        "DNF and DNS only in capitals (T4)": broken(repo, times, 'cleaned.upper() in ("DNF", "DNS")', 'cleaned in ("DNF", "DNS")'),
        "mm:ss refused (T1)": broken(repo, times, r'r"^(?:(\d{1,2}):)?(\d{2}):(\d{2})$"', r'r"^(\d{1,2}):(\d{2}):(\d{2})$"'),
    }
    hits = caught(repo, python, copies, "tests/test_times.py")
    return say(hits >= 2, f"{hits} of 3 broken copies caught (at least 2)") and ok


def check_1_2(repo: Path) -> bool:
    test_file = repo / "tests" / "test_times_errors.py"
    n = test_count(test_file)
    if not say(n >= 4, f"tests/test_times_errors.py holds {n} tests (at least 4)"):
        return False
    python = ready(repo)
    code, out, _ = pytest_in(repo, python)
    ok = say(code == 0, "the whole suite passes on your fixed library")
    original = (LIBRARY / SRC / "times.py").read_text(encoding="utf-8")
    code, _ = with_files(repo, python, {SRC / "times.py": original}, "tests/test_times_errors.py")
    ok &= say(code != 0, "your error tests fail on the library as it was (they expose the T2 defect)")
    copies = {"zero accepted (T6)": broken(repo, SRC / "times.py", "if total == 0:", "if False:")}
    ok &= caught(repo, python, copies, "tests/test_times_errors.py") == 1
    return ok


LEVELS_KEY = {"1": "unit", "2": "unit", "3": "integration", "4": "integration", "5": "end-to-end"}


def check_1_3(repo: Path) -> bool:
    levels = repo / "levels.md"
    text = levels.read_text(encoding="utf-8") if levels.exists() else ""
    given = dict(re.findall(r"^\s*R([1-5])\s*:\s*(unit|integration|end-to-end)\b", text, re.MULTILINE | re.IGNORECASE))
    right = sum(1 for k, v in given.items() if LEVELS_KEY[k] == v.lower())
    ok = say(len(given) == 5, f"levels.md names a level for {len(given)} of 5 issues")
    ok &= say(right >= 4, f"{right} of 5 levels match the key (at least 4)")
    test_file = repo / "tests" / "test_issues.py"
    n = test_count(test_file)
    if not say(n >= 2, f"tests/test_issues.py holds {n} tests (at least 2)"):
        return False
    python = ready(repo)
    code, out, _ = pytest_in(repo, python, "tests/test_issues.py")
    fails = failed_count(out)
    ok &= say(fails >= 2, f"{fails} of your tests fail on this version (at least 2 must: each shows its defect)")
    fixed = {SRC / p.name: p.read_text(encoding="utf-8") for p in (LIBRARY / SRC).glob("*.py")}
    code, out = with_files(repo, python, fixed, "tests/test_issues.py")
    ok &= say(code == 0, "they pass once the defects are fixed")
    return ok


def check_1_4(repo: Path) -> bool:
    python = ready(repo)
    code, out, _ = pytest_in(repo, python)
    ok = say(code == 0, "the whole suite passes")
    note = repo / "coverage.md"
    ok &= say(note.exists() and len(note.read_text(encoding="utf-8").split()) >= 30, "coverage.md answers the questions")
    copy = copy_repo(repo)
    try:
        run([str(python), "-m", "coverage", "run", "--branch", "-m", "pytest", "-q", "-p", "no:cacheprovider"], copy)
        run([str(python), "-m", "coverage", "json", "-q", "-o", "cov.json"], copy)
        data = json.loads((copy / "cov.json").read_text(encoding="utf-8")) if (copy / "cov.json").exists() else {"files": {}}
    finally:
        remove(copy)
    summary = next((v["summary"] for k, v in data["files"].items() if k.replace("\\", "/").endswith("regtidy/times.py")), None)
    percent = summary["percent_covered"] if summary else 0
    ok &= say(percent == 100, f"times.py: {percent:.0f}% line and branch coverage (100% asked)")
    before = (SOLUTIONS / "1_2" / SRC / "times.py").read_text(encoding="utf-8")
    code, _ = with_files(repo, python, {SRC / "times.py": before})
    ok &= say(code != 0, "your suite fails on the times.py that printed 4:60 (the boundary is tested)")
    return ok


CHECKS = {
    "1.1": check_1_1,
    "1.2": check_1_2,
    "1.3": check_1_3,
    "1.4": check_1_4,
}
