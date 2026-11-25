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


if __name__ == "__main__":
    main()
