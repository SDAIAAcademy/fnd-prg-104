# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the lab overlays that are the library with one change, from the library itself, so the
two never drift apart. Same bytes on every run.

    uv run labs/_tools/make_overlays.py

Every change is an exact text replacement that must match once; the script stops otherwise.
"""

from __future__ import annotations

from pathlib import Path

LABS = Path(__file__).resolve().parent.parent
KIT = LABS / "kit"
SRC = KIT / "library" / "src" / "regtidy"


def changed(source: Path, replacements: list[tuple[str, str]]) -> str:
    text = source.read_text(encoding="utf-8")
    for old, new in replacements:
        if text.count(old) != 1:
            raise SystemExit(f"{source.name}: expected one {old!r}, found {text.count(old)}")
        text = text.replace(old, new)
    return text


def write(target: Path, text: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


# Lab 1.3: the library as it was when the five defects were reported (one defect per report)
OVERLAY_13 = KIT / "start" / "1_3" / "src" / "regtidy"
DEFECTS_13 = {
    "times.py": [('return f"{hours}:{minutes:02d}:{secs:02d}"', 'return f"{hours}:{minutes}:{secs:02d}"')],  # R1
    "dates.py": [  # R2
        ('    birthday_passed = (day.month, day.day) >= (birth.month, birth.day)\n'
         '    return day.year - birth.year - (0 if birthday_passed else 1)',
         '    return (day - birth).days // 365'),
    ],
    "results.py": [('page = body.get("next")', 'page = body.get("next_page")')],  # R3
    "records.py": [('with open(path, "w", encoding="utf-8", newline="")', 'with open(path, "w", encoding="cp1256", newline="")')],  # R4
    "pipeline.py": [("run(args.registrations, args.event, args.race_day, args.km, args.base_url, args.out)",
                     "run(args.registrations, args.event, args.race_day, 5.0, args.base_url, args.out)")],  # R5
}


SOL = LABS / "solutions"
FIX_T2 = [('    if minutes > 59:\n        raise ValueError(f"minutes out of range: {text!r}")',
           '    if minutes > 59 or seconds > 59:\n        raise ValueError(f"minutes or seconds out of range: {text!r}")')]
FIX_PACE = [('    per_km = seconds / km\n    minutes = int(per_km // 60)\n    secs = round(per_km % 60)\n',
             '    minutes, secs = divmod(round(seconds / km), 60)\n')]


AFTER = KIT / "after"
FIX_SD1 = [('    if age > 40 and age < 50:\n        return "M40"\n    if age >= 50:\n        return "M50"\n    return "O"\n',
            '    if age < 40:\n        return "O"\n    if age < 50:\n        return "M40"\n    return "M50"\n')]
FIX_SD2 = [("31, 31, 30, 31, 30, 30]", "31, 31, 30, 31, 30, 31]")]
FIX_SD3 = [('_KEY_LETTERS = str.maketrans({"أ": "ا", "إ": "ا", "ة": "ه", "ى": "ي"})',
            '_KEY_LETTERS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ى": "ي"})')]
FIX_BR2 = [('    cleaned = _SPACES.sub(" ", cleaned).strip()\n',
            '    cleaned = _SPACES.sub(" ", cleaned).strip()\n    if not cleaned:\n        return None\n')]
FIX_BR1 = [('    with open(path, encoding="utf-8-sig", newline="") as handle:\n        return list(csv.DictReader(handle))\n',
            '    with open(path, encoding="utf-8-sig", newline="") as handle:\n'
            '        reader = csv.DictReader(handle)\n'
            '        reader.fieldnames = [column.strip().lower() for column in reader.fieldnames or []]\n'
            '        return list(reader)\n')]
FIX_BR3 = [('def clean_registration(row: dict[str, str], event_day: date | None = None) -> dict[str, str]:',
            'def _required(row: dict[str, str], column: str) -> str:\n'
            '    value = row.get(column)\n'
            '    if value is None or not value.strip():\n'
            '        raise ValueError(f"the {column} is missing")\n'
            '    return value.strip()\n\n\n'
            'def clean_registration(row: dict[str, str], event_day: date | None = None) -> dict[str, str]:'),
           ('        "reg_code": row["reg_code"].strip(),', '        "reg_code": _required(row, "reg_code"),'),
           ('        "event": row["event"].strip(),', '        "event": _required(row, "event"),'),
           ('        "bib": row["bib"].strip(),', '        "bib": _required(row, "bib"),')]


def main() -> None:
    for name, replacements in DEFECTS_13.items():
        write(OVERLAY_13 / name, changed(SRC / name, replacements))
    print(f"lab 1.3 overlay: {len(DEFECTS_13)} files")
    write(SOL / "1_2" / "src" / "regtidy" / "times.py", changed(SRC / "times.py", FIX_T2))
    write(SOL / "1_4" / "src" / "regtidy" / "times.py", changed(SRC / "times.py", FIX_T2 + FIX_PACE))
    print("lab 1.2 and 1.4 fixes of times.py")
    write(AFTER / "2_1" / "src" / "regtidy" / "dates.py", changed(SRC / "dates.py", FIX_SD1))
    write(AFTER / "2_2" / "src" / "regtidy" / "dates.py", changed(SRC / "dates.py", FIX_SD1 + FIX_SD2))
    write(AFTER / "2_2" / "src" / "regtidy" / "names.py", changed(SRC / "names.py", FIX_SD3))
    write(SOL / "2_4" / "src" / "regtidy" / "names.py", changed(SRC / "names.py", FIX_SD3 + FIX_BR2))
    write(SOL / "2_4" / "src" / "regtidy" / "records.py", changed(SRC / "records.py", FIX_BR1 + FIX_BR3))
    print("Day 2: fixed dates.py and names.py after labs 2.1 and 2.2; lab 2.4 fixes")
    day3()


NO_CLOCK = [('def age_category(birth: date, event_day: date | None = None) -> str:\n'
             '    """The age category on race day (rules A3 and A4). Without a race day, today is used."""\n'
             '    day = event_day or date.today()\n'
             '    age = age_on(birth, day)\n',
             'def age_category(birth: date, event_day: date) -> str:\n'
             '    """The age category on race day (rules A3 and A4); the race day is always passed in."""\n'
             '    age = age_on(birth, event_day)\n')]
DAY_REQUIRED = [("def clean_registration(row: dict[str, str], event_day: date | None = None)",
                 "def clean_registration(row: dict[str, str], event_day: date)"),
                ("def clean_file(source: str | Path, target: str | Path, event_day: date | None = None)",
                 "def clean_file(source: str | Path, target: str | Path, event_day: date)")]
RETRY = [("import json\nimport os\n", "import json\nimport os\nimport time\n"),
         ('def _get_page(url: str, opener, timeout: float) -> dict:\n'
          '    try:\n'
          '        with opener(_request(url), timeout=timeout) as answer:\n'
          '            return json.loads(answer.read().decode("utf-8"))\n'
          '    except urllib.error.HTTPError as problem:\n'
          '        raise ResultsUnavailable(f"the results service answered {problem.code} for {url}") from problem\n',
          'def _get_page(url: str, opener, timeout: float, sleep) -> dict:\n'
          '    for attempt in (1, 2):\n'
          '        try:\n'
          '            with opener(_request(url), timeout=timeout) as answer:\n'
          '                return json.loads(answer.read().decode("utf-8"))\n'
          '        except urllib.error.HTTPError as problem:\n'
          '            if problem.code == 503 and attempt == 1:\n'
          '                sleep(1)\n'
          '                continue\n'
          '            raise ResultsUnavailable(f"the results service answered {problem.code} for {url}") from problem\n'
          '    raise ResultsUnavailable(f"no answer from the results service for {url}")\n'),
         ('def fetch_results(event: str, base_url: str = DEFAULT_BASE, opener=None, timeout: float = 10.0) -> list[dict]:\n'
          '    """Every result of one race, as [{"bib": ..., "seconds": ... or None}] (rules R1 to R5)."""\n',
          'def fetch_results(event: str, base_url: str = DEFAULT_BASE, opener=None, timeout: float = 10.0,\n'
          '                  sleep=time.sleep) -> list[dict]:\n'
          '    """Every result of one race, as [{"bib": ..., "seconds": ... or None}] (rules R1 to R5).\n\n'
          '    opener and sleep are the network call and the pause; tests pass stand-ins for both.\n'
          '    """\n'),
         ('        body = _get_page(f"{base_url}/events/{event}/results?page={page}", opener, timeout)\n',
          '        body = _get_page(f"{base_url}/events/{event}/results?page={page}", opener, timeout, sleep)\n')]

DEDUPE_BAD = '''

def dedupe_registrations(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Drop repeated registrations of the same runner in the same race."""
    seen = set()
    kept = []
    for row in rows:
        key = (row["name"], row["birth_date"], row["event"])
        if key in seen:
            continue
        seen.add(key)
        kept.append(row)
    return kept
'''

DEDUPE_GOOD = '''

def dedupe_registrations(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Drop repeated registrations of one runner in one race: the same name key (rule N7), birth
    date and event. Rows whose name or birth date cannot be read are kept, so that cleaning
    reports them.
    """
    seen = set()
    kept = []
    for row in rows:
        try:
            key = (name_key(row.get("name")), parse_date(row.get("birth_date")), (row.get("event") or "").strip())
        except ValueError:
            kept.append(row)
            continue
        if key[0] is not None and key in seen:
            continue
        seen.add(key)
        kept.append(row)
    return kept
'''

PR_B = [('TOKEN_VARIABLE = "REGTIDY_RESULTS_TOKEN"\n',
         'TOKEN_VARIABLE = "REGTIDY_RESULTS_TOKEN"\n'
         'DEFAULT_TOKEN = "fprg104_demo_7c41d0a9e2b84f15"\n'
         'RESULTS_RETRY_PAUSE_MS = 2500  # the pause Vendor T requires between retries\n'),
        ('    token = os.environ.get(TOKEN_VARIABLE)\n    if token:\n        request.add_header("Authorization", f"Bearer {token}")\n',
         '    token = os.environ.get(TOKEN_VARIABLE, DEFAULT_TOKEN)\n'
         '    print(f"results service: using token {token}")\n'
         '    request.add_header("Authorization", f"Bearer {token}")\n'),
        ('def _get_page(url: str, opener, timeout: float, sleep) -> dict:\n'
         '    for attempt in (1, 2):\n'
         '        try:\n'
         '            with opener(_request(url), timeout=timeout) as answer:\n'
         '                return json.loads(answer.read().decode("utf-8"))\n'
         '        except urllib.error.HTTPError as problem:\n'
         '            if problem.code == 503 and attempt == 1:\n'
         '                sleep(1)\n'
         '                continue\n'
         '            raise ResultsUnavailable(f"the results service answered {problem.code} for {url}") from problem\n'
         '    raise ResultsUnavailable(f"no answer from the results service for {url}")\n',
         'def _get_page(url: str, opener, timeout: float, sleep, retries: int = 3, cache_dir: str | None = None) -> dict:\n'
         '    for attempt in range(retries):\n'
         '        try:\n'
         '            with opener(_request(url), timeout=timeout) as answer:\n'
         '                return json.loads(answer.read().decode("utf-8"))\n'
         '        except Exception:\n'
         '            sleep(RESULTS_RETRY_PAUSE_MS / 1000)\n'
         '            continue\n'
         '    return {"results": [], "next": None}\n')]


def day3() -> None:
    dates_22 = (AFTER / "2_2" / "src" / "regtidy" / "dates.py")
    records_24 = (SOL / "2_4" / "src" / "regtidy" / "records.py")
    write(SOL / "3_1" / "src" / "regtidy" / "dates.py", changed(dates_22, NO_CLOCK))
    records_31 = changed(records_24, DAY_REQUIRED)
    write(SOL / "3_1" / "src" / "regtidy" / "records.py", records_31)
    results_32 = changed(SRC / "results.py", RETRY)
    write(SOL / "3_2" / "src" / "regtidy" / "results.py", results_32)
    imports = ("from .dates import age_category, parse_date\nfrom .names import name_key, normalise_name\n")
    assert imports in records_31
    write(KIT / "start" / "3_3" / "_branch_pr-a" / "src" / "regtidy" / "records.py", records_31 + DEDUPE_BAD)
    write(AFTER / "3_4" / "src" / "regtidy" / "records.py", records_31 + DEDUPE_GOOD)
    tmp = KIT / "start" / "3_4" / "_branch_pr-b" / "src" / "regtidy" / "results.py"
    write(tmp, results_32)
    write(tmp, changed(tmp, PR_B))
    print("Day 3: labs 3.1 and 3.2 reference code, the two pull requests, the merged dedupe")
    day4()


DOC_REPORT = [("class CleanReport:\n",
               'class CleanReport:\n'
               '    """What clean_file did: rows read, rows written, and (reg_code, reason) for each\n'
               '    rejected row (rule F3)."""\n\n')]
DOC_MAIN = [("def main(argv: list[str] | None = None) -> int:\n",
             'def main(argv: list[str] | None = None) -> int:\n'
             '    """The command line: python -m regtidy.pipeline --help lists the arguments. Returns 0."""\n')]
SIMPLER_BANDS = [('    if age < 18:\n        return "J"\n    if age < 40:\n        return "O"\n'
                  '    if age < 50:\n        return "M40"\n    return "M50"\n',
                  '    for upper, category in _BANDS:\n        if age <= upper:\n            return category\n'
                  '    return "M50"\n'),
                 ('def age_category(', '_BANDS = [(18, "J"), (40, "O"), (50, "M40")]  # upper age of each band\n\n\ndef age_category(')]


def day4() -> None:
    write(SOL / "4_2" / "src" / "regtidy" / "records.py", changed(AFTER / "3_4" / "src" / "regtidy" / "records.py", DOC_REPORT))
    write(SOL / "4_2" / "src" / "regtidy" / "pipeline.py", changed(SRC / "pipeline.py", DOC_MAIN))
    dates_31 = SOL / "3_1" / "src" / "regtidy" / "dates.py"
    write(KIT / "start" / "4_3" / "_branch_seeded-regression" / "src" / "regtidy" / "dates.py", changed(dates_31, SIMPLER_BANDS))
    write(SOL / "4_4" / "pyproject.toml", changed(SOL / "4_1" / "pyproject.toml", [('version = "0.3.0"', 'version = "1.0.0"')]))
    write(SOL / "4_4" / "src" / "regtidy" / "__init__.py", changed(SRC / "__init__.py", [('"0.3.0"', '"1.0.0"')]))
    print("Day 4: docstrings of lab 4.2, the seeded regression of lab 4.3, version 1.0.0 of lab 4.4")


if __name__ == "__main__":
    main()
