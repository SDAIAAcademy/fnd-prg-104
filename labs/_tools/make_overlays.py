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


def main() -> None:
    for name, replacements in DEFECTS_13.items():
        write(OVERLAY_13 / name, changed(SRC / name, replacements))
    print(f"lab 1.3 overlay: {len(DEFECTS_13)} files")
    write(SOL / "1_2" / "src" / "regtidy" / "times.py", changed(SRC / "times.py", FIX_T2))
    write(SOL / "1_4" / "src" / "regtidy" / "times.py", changed(SRC / "times.py", FIX_T2 + FIX_PACE))
    print("lab 1.2 and 1.4 fixes of times.py")


if __name__ == "__main__":
    main()
