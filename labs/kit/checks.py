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


# ------------------------------------------------------------------ Day 2

FIXED_DATES = (KIT / "after" / "2_2" / SRC / "dates.py").read_text(encoding="utf-8")
FIXED_NAMES = (KIT / "after" / "2_2" / SRC / "names.py").read_text(encoding="utf-8")


def variant(text: str, old: str, new: str) -> str:
    assert old in text, old
    return text.replace(old, new, 1)


def traced(path: Path) -> tuple[int, int]:
    """(tests that name a rule, tests): a rule label such as A3, D5 or N6 on or in the test."""
    if not path.exists():
        return 0, 0
    lines = path.read_text(encoding="utf-8").splitlines()
    tests = [i for i, line in enumerate(lines) if line.startswith("def test")]
    named = 0
    for i in tests:
        window = "\n".join(lines[max(0, i - 12):i + 2])
        named += bool(re.search(r"\b[ADFNRT][1-7]\b", window))
    return named, len(tests)


def exposes(repo: Path, python: Path, test_files: list[str], copies: dict[str, dict[Path, str]]) -> int:
    count = 0
    for label, files in copies.items():
        code, _ = with_files(repo, python, files, *test_files)
        count += say(code != 0, f"{label}: {'exposed' if code else 'NOT exposed'}")
    return count


def check_2_1(repo: Path) -> bool:
    test_file = repo / "tests" / "test_categories.py"
    n = test_count(test_file)
    if not say(n >= 8, f"tests/test_categories.py holds {n} tests (at least 8: partitions and boundaries)"):
        return False
    named, total = traced(test_file)
    ok = say(named >= total * 0.8, f"{named} of {total} tests name the rule they test")
    python = ready(repo)
    files = ["tests/test_categories.py"]
    code, _ = with_files(repo, python, {SRC / "dates.py": FIXED_DATES}, *files)
    ok &= say(code == 0, "they pass on the library as the specification describes it")
    sd1 = variant(FIXED_DATES, 'if age < 40:\n        return "O"', 'if age <= 40:\n        return "O"')
    hits = exposes(repo, python, files, {
        "seeded defect 1 (rule A3, age 40)": {SRC / "dates.py": sd1},
    })
    ok &= say(hits == 1, "the seeded defect of this lab is exposed")
    more = exposes(repo, python, files, {
        "broken copy: 18 still J": {SRC / "dates.py": variant(FIXED_DATES, "if age < 18:", "if age <= 18:")},
        "broken copy: 11 allowed": {SRC / "dates.py": variant(FIXED_DATES, "if age < 12:", "if age < 11:")},
        "broken copy: birthday on race day not counted": {SRC / "dates.py": variant(
            FIXED_DATES, "(day.month, day.day) >= (birth.month, birth.day)", "(day.month, day.day) > (birth.month, birth.day)")},
    })
    ok &= say(more >= 2, f"{more} of 3 other boundaries guarded (at least 2)")
    note = (repo / "defects.md").read_text(encoding="utf-8") if (repo / "defects.md").exists() else ""
    ok &= say("A3" in note, "defects.md records the defect against rule A3")
    return ok


def check_2_2(repo: Path) -> bool:
    files = ["tests/test_dates.py", "tests/test_names.py"]
    counts = [test_count(repo / f) for f in files]
    if not say(min(counts) >= 6, f"tests/test_dates.py and tests/test_names.py hold {counts[0]} and {counts[1]} tests (at least 6 each)"):
        return False
    ok = True
    for f in files:
        named, total = traced(repo / f)
        ok &= say(named >= total * 0.8, f"{f}: {named} of {total} tests name the rule they test")
    python = ready(repo)
    fixed = {SRC / "dates.py": FIXED_DATES, SRC / "names.py": FIXED_NAMES}
    code, out = with_files(repo, python, fixed, *files)
    ok &= say(code == 0, "they pass on the library as the specification describes it")
    sd2 = variant(FIXED_DATES, "31, 31, 30, 31, 30, 31]", "31, 31, 30, 31, 30, 30]")
    sd3 = variant(FIXED_NAMES, '"آ": "ا", ', "")
    seeded = exposes(repo, python, files, {
        "seeded defect 2 (rule D3, a real date refused)": {**fixed, SRC / "dates.py": sd2},
        "seeded defect 3 (rule N6, alef with madda)": {**fixed, SRC / "names.py": sd3},
    })
    ok &= say(seeded >= 1, f"{seeded} of the 2 seeded defects of this lab exposed (with lab 2.1's, two of three is the course's bar)")
    more = exposes(repo, python, files, {
        "broken copy: empty date not MissingValue (D5)": {**fixed, SRC / "dates.py": variant(
            FIXED_DATES, "if text is None or not text.strip():\n        raise MissingValue", "if text is None:\n        raise MissingValue")},
        "broken copy: 1900 refused (D4)": {**fixed, SRC / "dates.py": variant(
            FIXED_DATES, "if year < 1900:", "if year <= 1900:")},
        "broken copy: diacritics kept (N3)": {**fixed, SRC / "names.py": variant(
            FIXED_NAMES, '_DIACRITICS.sub("", text)', "text")},
    })
    ok &= say(more >= 2, f"{more} of 3 other rules guarded (at least 2)")
    note = (repo / "defects.md").read_text(encoding="utf-8") if (repo / "defects.md").exists() else ""
    ok &= say(bool(re.search(r"\b(D3|N6)\b", note)), "defects.md records the defects against their rules")
    return ok


def check_2_3(repo: Path) -> bool:
    python = ready(repo)
    code, out, _ = pytest_in(repo, python)
    ok = say(code == 0, "the whole suite passes")
    done = run([str(python), "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"], repo)
    cases = [line for line in done.stdout.splitlines() if "[" in line and "::" in line]
    readable = [c for c in cases if re.search(r"\[[A-Za-z][^\]]*[A-Za-z]", c)]
    ok &= say(len(cases) >= 15, f"{len(cases)} parametrised cases (at least 15)")
    ok &= say(bool(cases) and len(readable) >= len(cases) * 0.8, f"{len(readable)} of them have readable ids")
    conftest = repo / "tests" / "conftest.py"
    text = conftest.read_text(encoding="utf-8") if conftest.exists() else ""
    names = re.findall(r"@pytest\.fixture[^\n]*\ndef (\w+)\(", text)
    ok &= say(bool(names), f"tests/conftest.py defines a fixture ({', '.join(names) or 'none'})")
    users = 0
    for test in (repo / "tests").glob("test_*.py"):
        body = test.read_text(encoding="utf-8")
        users += sum(len(re.findall(rf"def test\w*\([^)]*\b{name}\b", body)) for name in names)
    ok &= say(users >= 2, f"{users} tests use it (at least 2)")
    return ok


def check_2_4(repo: Path) -> bool:
    test_file = repo / "tests" / "test_regressions.py"
    n = test_count(test_file)
    if not say(n >= 3, f"tests/test_regressions.py holds {n} tests (at least 3, one per report)"):
        return False
    python = ready(repo)
    code, out, _ = pytest_in(repo, python)
    ok = say(code == 0, "the whole suite passes after your fixes")
    before = {SRC / "records.py": (LIBRARY / SRC / "records.py").read_text(encoding="utf-8"),
              SRC / "names.py": FIXED_NAMES}
    code, out = with_files(repo, python, before, "tests/test_regressions.py")
    fails = failed_count(out)
    ok &= say(fails >= 3, f"{fails} of your regression tests fail on the code as it was (all three must)")
    return ok


CHECKS = {
    "1.1": check_1_1,
    "1.2": check_1_2,
    "1.3": check_1_3,
    "1.4": check_1_4,
    "2.1": check_2_1,
    "2.2": check_2_2,
    "2.3": check_2_3,
    "2.4": check_2_4,
}
