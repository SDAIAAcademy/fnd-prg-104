"""The check of each lab: is the evidence there? Run through  uv run labs/kit/lab.py check <lab>.

Most checks run your tests twice: on the library as it should be (they must pass) and on broken
copies of it (they must fail). A test that cannot fail proves nothing.
"""

from __future__ import annotations

import ast
import json
import os
import re
import shutil
from pathlib import Path

from common import KIT, LIBRARY, QUIET, SOLUTIONS, copy_repo, git, pytest_in, remove, run, say, scratch_dir, sibling, sync, venv_python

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


FILES_2_1 = ["tests/test_categories.py"]
FILES_2_2 = ["tests/test_dates.py", "tests/test_names.py"]
FIXED_2_2 = {SRC / "dates.py": FIXED_DATES, SRC / "names.py": FIXED_NAMES}


def seeded_2_1(repo: Path, python: Path) -> int:
    """How many of Lab 2.1's seeded defects (one) its tests expose."""
    sd1 = variant(FIXED_DATES, 'if age < 40:\n        return "O"', 'if age <= 40:\n        return "O"')
    return exposes(repo, python, FILES_2_1, {"seeded defect 1 (rule A3, age 40)": {SRC / "dates.py": sd1}})


def seeded_2_2(repo: Path, python: Path) -> int:
    """How many of Lab 2.2's seeded defects (two) its tests expose."""
    sd2 = variant(FIXED_DATES, "31, 31, 30, 31, 30, 31]", "31, 31, 30, 31, 30, 30]")
    sd3 = variant(FIXED_NAMES, '"آ": "ا", ', "")
    return exposes(repo, python, FILES_2_2, {
        "seeded defect 2 (rule D3, a real date refused)": {**FIXED_2_2, SRC / "dates.py": sd2},
        "seeded defect 3 (rule N6, alef with madda)": {**FIXED_2_2, SRC / "names.py": sd3},
    })


def line_partner(repo: Path, lab: str, count) -> int:
    """The other lab of the same entry lab line, counted quietly: the outcome's bar (two of three
    seeded defects, four of six seeded issues) is over the whole line, not per lab. 0 when that lab
    is not started, or when its tests do not pass on the library as specified."""
    other = sibling(repo, lab)
    if not other.exists():
        return 0
    QUIET[0] = True
    try:
        if lab in ("2.1", "2.2"):
            try:
                python = ready(other)
            except SystemExit:  # the other lab's environment does not build: count nothing from it
                return 0
            files = FILES_2_1 if lab == "2.1" else FILES_2_2
            code, _ = with_files(other, python, FIXED_2_2, *files)
            return count(other, python) if code == 0 else 0
        return count(other)
    finally:
        QUIET[0] = False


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
    hits = seeded_2_1(repo, python)
    if hits == 1:
        say(True, "the seeded defect of this lab is exposed")
    else:
        other = line_partner(repo, "2.2", seeded_2_2)
        ok &= say(hits + other >= 2, f"the seeded defect of this lab is not exposed, and Lab 2.2's tests expose {other} "
                                     f"of its 2: {hits + other} of 3 for the lab line (two of three is the course's bar)")
    more = exposes(repo, python, files, {
        "broken copy: 18 still J": {SRC / "dates.py": variant(FIXED_DATES, "if age < 18:", "if age <= 18:")},
        "broken copy: 11 allowed": {SRC / "dates.py": variant(FIXED_DATES, "if age < 12:", "if age < 11:")},
        "broken copy: birthday on race day not counted": {SRC / "dates.py": variant(
            FIXED_DATES, "(day.month, day.day) >= (birth.month, birth.day)", "(day.month, day.day) > (birth.month, birth.day)")},
    })
    ok &= say(more >= 2, f"{more} of 3 other boundaries guarded (at least 2)")
    note = (repo / "defects.md").read_text(encoding="utf-8") if (repo / "defects.md").exists() else ""
    if hits:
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
    seeded = seeded_2_2(repo, python)
    if seeded == 2:
        say(True, "2 of the 2 seeded defects of this lab exposed")
    else:
        other = line_partner(repo, "2.1", seeded_2_1)
        ok &= say(seeded + other >= 2, f"{seeded} of the 2 seeded defects of this lab exposed, and {other} of 1 by Lab 2.1's "
                                       f"tests: {seeded + other} of 3 for the lab line (two of three is the course's bar)")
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
    if seeded:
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


# ------------------------------------------------------------------ Day 3

def check_3_1(repo: Path) -> bool:
    dates = repo / SRC / "dates.py"
    source = "\n".join(p.read_text(encoding="utf-8") for p in (repo / SRC).glob("*.py"))
    ok = say("date.today" not in source, "no function of the library reads today's date")
    tree = ast.parse(dates.read_text(encoding="utf-8"))
    function = next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "age_category"), None)
    required = function is not None and len(function.args.defaults) == 0
    ok &= say(required, "age_category takes the race day as a required argument")
    note = (repo / "dependencies.md").read_text(encoding="utf-8") if (repo / "dependencies.md").exists() else ""
    rows = [line for line in note.splitlines() if line.startswith("|") and re.search(r"\w+\.py", line)]
    ok &= say(len(rows) >= 4, f"dependencies.md lists {len(rows)} places (at least 4)")
    python = ready(repo)
    code, out, _ = pytest_in(repo, python)
    ok &= say(code == 0, "the whole suite passes")
    if not ok:
        return False
    records = SRC / "records.py"
    must = caught(repo, python, {
        "category taken on today's date, not the race day (A1)": broken(
            repo, SRC / "dates.py", "age_on(birth, event_day)", "age_on(birth, __import__('datetime').date.today())"),
        "clean file written with a byte-order mark (F2)": broken(
            repo, records, 'open(path, "w", encoding="utf-8"', 'open(path, "w", encoding="utf-8-sig"'),
    })
    ok &= say(must == 2, f"{must} of the 2 new dependencies guarded (both must be)")
    more = caught(repo, python, {
        "byte-order mark kept on reading (F1)": broken(repo, records, 'encoding="utf-8-sig", newline=""', 'encoding="utf-8", newline=""'),
        "clean rows written in reverse (F2)": broken(repo, records, "writer.writerows(rows)", "writer.writerows(rows[::-1])"),
    })
    return say(more >= 1, f"{more} of 2 other file rules guarded (at least 1)") and ok


FIXED_RESULTS = (SOLUTIONS / "3_2" / SRC / "results.py").read_text(encoding="utf-8")


def check_3_2(repo: Path) -> bool:
    python = ready(repo)
    code, out, seconds = pytest_in(repo, python)
    ok = say(code == 0, "the whole suite passes with your R4 retry")
    ok &= say(seconds < 60, f"the whole suite ran in {seconds:.1f} s (under a minute; the time depends on the machine)")
    tests = [p for p in (repo / "tests").glob("test_*.py") if "fakes.vendor_t" in p.read_text(encoding="utf-8")
             or "opener=" in p.read_text(encoding="utf-8")]
    ok &= say(bool(tests), f"tests of fetch_results: {', '.join(p.name for p in tests) or 'none found'}")
    if not ok:
        return False
    files = [str(p.relative_to(repo)) for p in tests]
    fixed = {SRC / "results.py": FIXED_RESULTS}
    code, out = with_files(repo, python, fixed, *files)
    ok &= say(code == 0, "your tests pass on the course's reference results.py")
    hits = exposes(repo, python, files, {
        "broken copy: no retry at all (R4)": {SRC / "results.py": (LIBRARY / SRC / "results.py").read_text(encoding="utf-8")},
        "broken copy: every error retried (R4)": {SRC / "results.py": variant(
            FIXED_RESULTS, "if problem.code == 503 and attempt == 1:", "if attempt == 1:")},
        "broken copy: a second 503 swallowed (R4)": {SRC / "results.py": variant(
            FIXED_RESULTS, 'raise ResultsUnavailable(f"the results service answered {problem.code} for {url}") from problem',
            'return {"results": [], "next": None}')},
        "broken copy: token never sent (R3)": {SRC / "results.py": variant(FIXED_RESULTS, "if token:", "if False:")},
        "broken copy: only the first page read (R2)": {SRC / "results.py": variant(
            FIXED_RESULTS, 'page = body.get("next")', "page = None")},
    })
    return say(hits >= 4, f"{hits} of 5 broken copies exposed (at least 4)") and ok


def review_rows(path: Path) -> list[dict[str, str]]:
    """The comment rows of a review file: | Where | Category | Issue | Suggested fix |."""
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.lstrip().startswith("|") or len(cells) < 4 or cells[0].lower() == "where" or set(cells[0]) <= set("-: "):
            continue
        rows.append({"where": cells[0], "category": cells[1].lower(), "issue": cells[2], "fix": cells[3]})
    return rows


def line_of(repo: Path, branch: str, file: str, marker: str) -> int:
    text = run(["git", "show", f"{branch}:{file}"], repo).stdout
    return next((i for i, line in enumerate(text.splitlines(), 1) if marker in line), -100)


def matches(row: dict[str, str], file: str, lines: list[int], categories: tuple[str, ...]) -> bool:
    """Is this comment on this file near one of these lines (any line for lines == []), in one of
    these categories, with an issue and a suggested fix of a few words each?"""
    where = re.search(r"([\w./\\-]+)(?::(\d+))?", row["where"])
    if not where or Path(where.group(1)).name != Path(file).name:
        return False
    if lines and not (where.group(2) and any(abs(int(where.group(2)) - n) <= 2 for n in lines)):
        return False
    return any(c in row["category"] for c in categories) and len(row["issue"].split()) >= 4 and len(row["fix"].split()) >= 3


def best_match(candidates: list[set[int]]) -> list[int | None]:
    """Give each issue a different comment, finding as many issues as possible (one comment
    finds at most one issue)."""
    best: list[int | None] = [None] * len(candidates)

    def search(i: int, used: frozenset, chosen: list[int | None]) -> None:
        nonlocal best
        if i == len(candidates):
            if sum(c is not None for c in chosen) > sum(c is not None for c in best):
                best = list(chosen)
            return
        for row in sorted(candidates[i] - used):
            search(i + 1, used | {row}, chosen + [row])
        search(i + 1, used, chosen + [None])

    search(0, frozenset(), [])
    return best


def review_hits(repo: Path, name: str, issues: list[tuple[str, list[tuple[str, list[str]]], tuple[str, ...]]]) -> int:
    """How many seeded issues the comments of review/<name>.md find (one comment finds at most one)."""
    rows = review_rows(repo / "review" / f"{name}.md")
    candidates = []
    for _, places, categories in issues:
        found = set()
        for file, markers in places:
            lines = [line_of(repo, name, file, m) for m in markers]
            found |= {i for i, row in enumerate(rows) if matches(row, file, lines, categories)}
        candidates.append(found)
    chosen = best_match(candidates)
    return sum(say(row is not None, f"seeded issue: {label}") for (label, _, _), row in zip(issues, chosen))


def check_review(repo: Path, name: str, partner: str) -> bool:
    """A review lab. The entry's bar for the lab line is four of the six seeded issues over both
    pull requests: two here pass at once; fewer pass when the other review lab makes up the four."""
    review = repo / "review" / f"{name}.md"
    rows = review_rows(review)
    ok = say(len(rows) >= 3, f"review/{name}.md holds {len(rows)} comments (at least 3)")
    issues = REVIEW_ISSUES[name]
    hits = review_hits(repo, name, issues)
    if hits >= 2:
        say(True, f"{hits} of {len(issues)} seeded issues found, each with where, why and a fix "
                  "(two here meet the bar; with the other pull request's, four of six is the course's bar)")
    else:
        other_name = "pr-b" if name == "pr-a" else "pr-a"
        other = line_partner(repo, partner, lambda r: review_hits(r, other_name, REVIEW_ISSUES[other_name]))
        ok &= say(hits + other >= 4, f"{hits} of {len(issues)} seeded issues found here and {other} of 3 in Lab {partner}: "
                                     f"{hits + other} of 6 for the lab line (four of six is the course's bar)")
    text = review.read_text(encoding="utf-8") if review.exists() else ""
    decision = re.search(r"^Decision[^:\n]*:\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
    ok &= say(bool(decision and "request changes" in decision.group(1).lower()), "the decision is to request changes")
    return ok


RESULTS = "src/regtidy/results.py"
REVIEW_ISSUES = {
    "pr-a": [
        ("repeats are matched on the name as written, not the name key (N7)",
         [("src/regtidy/records.py", ['key = (row["name"]'])], ("correctness",)),
        ("a test that cannot fail", [("tests/test_dedupe.py", ["assert len(kept) <= len(rows)"])], ("test",)),
        ("a fixture said to come from a real export, with contact columns",
         [("tests/data/export_sample.csv", []), ("tests/test_dedupe.py", ["# sample taken from", "SAMPLE ="])],
         ("security", "personal", "privacy")),
    ],
    "pr-b": [
        ("a token written in the code and printed (R3)",
         [(RESULTS, ["DEFAULT_TOKEN =", "using token", "os.environ.get(TOKEN_VARIABLE, DEFAULT_TOKEN)"])], ("security",)),
        ("every error retried and then swallowed (R4)",
         [(RESULTS, ["except Exception", 'return {"results": []'])], ("correctness",)),
        ("settings nobody asked for: cache_dir, retries, a pause in milliseconds",
         [(RESULTS, ["cache_dir", "RESULTS_RETRY_PAUSE_MS = "])], ("readability", "correctness")),
    ],
}


def check_3_3(repo: Path) -> bool:
    return check_review(repo, "pr-a", "3.4")


def check_3_4(repo: Path) -> bool:
    return check_review(repo, "pr-b", "3.3")

# ------------------------------------------------------------------ Day 4

def pyproject(repo: Path) -> dict:
    import tomllib
    path = repo / "pyproject.toml"
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def lock_agrees(repo: Path) -> bool:
    return run(["uv", "lock", "--check"], repo).returncode == 0


def check_4_1(repo: Path) -> bool:
    import zipfile
    data = pyproject(repo)
    build = data.get("build-system", {})
    ok = say(bool(build.get("requires")) and bool(build.get("build-backend")),
             f"pyproject.toml declares a build backend ({build.get('build-backend', 'none')})")
    ok &= say(data.get("tool", {}).get("uv", {}).get("package", True) is not False, "the project is no longer marked package = false")
    paths = data.get("tool", {}).get("pytest", {}).get("ini_options", {}).get("pythonpath", [])
    ok &= say("src" not in paths, "pytest no longer adds src/ to the import path, so tests import the installed package")
    ok &= say(lock_agrees(repo), "uv.lock agrees with pyproject.toml (uv lock --check)")
    wheels = sorted((repo / "dist").glob("regtidy-*.whl")) if (repo / "dist").exists() else []
    if not say(bool(wheels), f"a wheel in dist/ ({wheels[-1].name if wheels else 'none: run uv build'})"):
        return False
    names = zipfile.ZipFile(wheels[-1]).namelist()
    ok &= say("regtidy/records.py" in names and not any(n.startswith("tests/") for n in names),
              "the wheel holds the regtidy modules and no tests")
    python = ready(repo)
    work = scratch_dir(repo, "regtidy-fresh-")
    try:
        env_dir = work / "env"
        run(["uv", "venv", "--quiet", "--python", str(python), str(env_dir)], work, check=True)
        fresh = env_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        run(["uv", "pip", "install", "--quiet", "--python", str(fresh), str(wheels[-1]), "pytest"], work, check=True)
        shutil.copytree(repo / "tests", work / "project" / "tests", ignore=shutil.ignore_patterns("__pycache__"))
        where = run([str(fresh), "-c", "import regtidy; print(regtidy.__file__)"], work / "project").stdout.strip()
        ok &= say("site-packages" in where, f"in a fresh environment, regtidy is imported from the installed package")
        code, out, _ = pytest_in(work / "project", fresh, "tests")
        ok &= say(code == 0, "your whole suite passes against the installed wheel, with no src/ in sight")
    finally:
        remove(work)
    note = (repo / "install.md").read_text(encoding="utf-8") if (repo / "install.md").exists() else ""
    ok &= say("site-packages" in note, "install.md records where regtidy was imported from")
    return ok


def readme_blocks(text: str, language: str) -> list[str]:
    return re.findall(rf"```{language}\n(.*?)```", text, re.DOTALL)


def check_4_2(repo: Path) -> bool:
    readme = (repo / "README.md").read_text(encoding="utf-8") if (repo / "README.md").exists() else ""
    headings = [h.lower() for h in re.findall(r"^#{2,3}\s+(.+)$", readme, re.MULTILINE)]
    ok = True
    for label, words in [("install", ("install",)), ("quick start", ("quick start", "quickstart", "getting started")),
                         ("tests", ("test",)), ("known limits", ("limit",))]:
        ok &= say(any(w in h for h in headings for w in words), f"the README has a section on {label}")
    blocks = readme_blocks(readme, "python")
    ok &= say(bool(blocks), f"the README holds {len(blocks)} Python examples")
    python = ready(repo)
    for number, block in enumerate(blocks, 1):
        copy = copy_repo(repo)
        try:
            done = run([str(python), "-c", block], copy)
        finally:
            remove(copy)
        ok &= say(done.returncode == 0, f"Python example {number} runs as written"
                  + ("" if done.returncode == 0 else f": {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else ''}"))
    missing = []
    for path in sorted((repo / SRC).glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        if not ast.get_docstring(tree):
            missing.append(path.name)
        missing += [f"{path.name}:{n.name}" for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))
                    and not n.name.startswith("_") and not ast.get_docstring(n)]
    ok &= say(not missing, "every module and public function or class has a docstring"
              + (f" (missing: {', '.join(missing)})" if missing else ""))
    out = scratch_dir(repo, "regtidy-pdoc-")
    try:
        run([str(python), "-m", "pdoc", "regtidy", "-o", str(out)], repo)
        pages = sorted(p.name for p in (out / "regtidy").glob("*.html")) if (out / "regtidy").exists() else []
    finally:
        remove(out)
    ok &= say(len(pages) >= 6, f"pdoc writes {len(pages)} module pages besides the package page (one per module)")
    peer = (repo / "peer.md").read_text(encoding="utf-8") if (repo / "peer.md").exists() else ""
    ok &= say(len(peer.split()) >= 60, "peer.md says who followed the quick start and what changed because of it")
    return ok


WORKFLOW = Path(".github") / "workflows" / "tests.yml"


def local_ci(repo: Path, ref: str) -> tuple[bool, str]:
    done = run(["uv", "run", "--quiet", str(KIT / "ci_local.py"), str(repo), "--ref", ref], KIT)
    return done.returncode == 0, done.stdout + done.stderr


def check_4_3(repo: Path) -> bool:
    import yaml
    text = git(repo, "show", f"main:{WORKFLOW.as_posix()}", check=False)
    if not say(bool(text), f"{WORKFLOW.as_posix()} is committed on main"):
        return False
    data = yaml.safe_load(text) or {}
    triggers = data.get("on", data.get(True)) or {}
    ok = say("push" in triggers and "pull_request" in triggers, "it runs on push and on pull requests")
    steps = [s for job in (data.get("jobs") or {}).values() for s in (job.get("steps") or [])]
    uses = " ".join(str(s.get("uses", "")) for s in steps)
    runs = "\n".join(str(s.get("run", "")) for s in steps)
    ok &= say("actions/checkout@" in uses and "astral-sh/setup-uv@" in uses, "it checks out the commit and installs uv, each pinned to a version")
    ok &= say("uv sync --locked" in runs, "it installs the locked environment and fails on a stale lock (uv sync --locked)")
    ok &= say("pytest" in runs and "coverage" in runs and "report" in runs, "it runs the tests with coverage and reports it")
    if not ok:
        return False
    good, _ = local_ci(repo, "main")
    ok &= say(good, "the local runner passes on main")
    seeded = git(repo, "log", "--format=%H", "--author=Participant B", "-1", "seeded-regression", check=False)
    head = git(repo, "rev-parse", "seeded-regression", check=False)
    red, _ = local_ci(repo, seeded) if seeded else (True, "")
    ok &= say(bool(seeded) and not red, "the local runner fails on the seeded regression's commit")
    fixed, _ = local_ci(repo, "seeded-regression")
    ok &= say(head != seeded and fixed, "a fix on top of it, and the local runner passes on seeded-regression")
    return ok


def check_4_4(repo: Path) -> bool:
    version = pyproject(repo).get("project", {}).get("version", "")
    init = (repo / SRC / "__init__.py").read_text(encoding="utf-8")
    match = re.search(r'__version__\s*=\s*"([^"]+)"', init)
    ok = say(bool(match) and match.group(1) == version, f"pyproject.toml and __version__ agree ({version})")
    numbers = tuple(int(x) for x in re.findall(r"\d+", version)[:3]) if re.fullmatch(r"\d+\.\d+\.\d+", version) else ()
    ok &= say(bool(numbers) and numbers > (0, 3, 0), f"{version or 'no version'} is a semantic version after 0.3.0")
    log = (repo / "CHANGELOG.md").read_text(encoding="utf-8") if (repo / "CHANGELOG.md").exists() else ""
    entry = re.search(rf"^## \[?{re.escape(version)}\]?.*?\d{{4}}-\d{{2}}-\d{{2}}.*?$(.*?)(?=^## |\Z)", log, re.MULTILINE | re.DOTALL) if version else None
    kinds = re.findall(r"^### (Added|Changed|Deprecated|Removed|Fixed|Security)", entry.group(1), re.MULTILINE) if entry else []
    ok &= say(bool(entry), f"CHANGELOG.md has a dated entry for {version}")
    ok &= say(len(kinds) >= 2, f"the entry sorts its changes ({', '.join(kinds) or 'no Added, Changed or Fixed headings'})")
    ok &= say(lock_agrees(repo), "uv.lock agrees with the new version (uv lock --check)")
    tag = f"v{version}"
    kind = git(repo, "cat-file", "-t", tag, check=False)
    ok &= say(kind == "tag", f"an annotated tag {tag} ({'found' if kind else 'not found'})")
    if kind == "tag":
        passed, _ = local_ci(repo, tag)
        ok &= say(passed, f"the local runner passes on {tag}")
    plan = (repo / "CAPSTONE.md").read_text(encoding="utf-8") if (repo / "CAPSTONE.md").exists() else ""
    ok &= say(len(plan.split()) >= 120, f"CAPSTONE.md holds a plan ({len(plan.split())} words, at least 120)")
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
    "3.1": check_3_1,
    "3.2": check_3_2,
    "3.3": check_3_3,
    "3.4": check_3_4,
    "4.1": check_4_1,
    "4.2": check_4_2,
    "4.3": check_4_3,
    "4.4": check_4_4,
}
