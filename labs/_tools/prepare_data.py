# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the synthetic case data of the course (seed 104). Same bytes on every run.

    uv run labs/_tools/prepare_data.py

Writes:
  labs/kit/library/data/registrations.csv   the registration file of two races (with a BOM)
  labs/kit/fakes/results_EV-26A.json        the timing results the fake results service serves
  labs/kit/fakes/results_EV-26B.json

Names are pseudo-names made of a fixed, hand-written list of eleven invented words that are not
names (web-searched before the first commit); no real name is generated. Codes carry letter
prefixes (REG-K, BIB-A, BIB-B). There are no phone numbers, identity numbers or e-mail addresses.
"""

from __future__ import annotations

import csv
import io
import json
import random
from datetime import date, timedelta
from pathlib import Path

LABS = Path(__file__).resolve().parent.parent
SEED = 104
RACE_DAY = date(2026, 11, 20)

LATIN = ["Vorquel", "Tazmirk", "Pellunox", "Quarvel", "Zindrup", "Mobrexa"]
ARABIC = ["أزبوقة", "إندريب", "آبرونيز", "قرطيز", "دوزناق"]
EVENTS = {"EV-26A": ("A", 10.0, 40), "EV-26B": ("B", 5.0, 24)}

ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def pseudo_name(rng: random.Random) -> str:
    if rng.random() < 0.5:
        return f"{rng.choice(LATIN)} {rng.choice(LATIN)}"
    return f"{rng.choice(ARABIC)} {rng.choice(ARABIC)}"


def messy_name(name: str, rng: random.Random) -> str:
    roll = rng.random()
    if roll < 0.15:
        return "  " + name.upper() + " "
    if roll < 0.25:
        return name.replace(" ", "   ")
    if roll < 0.32 and not name.isascii():
        return name.replace("ز", "ـز", 1)  # a tatweel
    if roll < 0.40 and not name.isascii():
        return name.replace("و", "ُ" + "و", 1)  # a damma
    if roll < 0.48:
        return name.lower()
    return name


def written_date(day: date, rng: random.Random) -> str:
    roll = rng.random()
    if roll < 0.45:
        return day.isoformat()
    text = f"{day.day:02d}/{day.month:02d}/{day.year}"
    if roll < 0.60:
        return text.translate(ARABIC_DIGITS)
    if roll < 0.70:
        return " " + text + " "
    return text


def registrations(rng: random.Random) -> list[dict[str, str]]:
    rows = []
    serial = 410
    for event, (letter, _km, count) in EVENTS.items():
        for i in range(count):
            serial += 1
            age_days = rng.randint(14 * 365, 66 * 365)
            birth = RACE_DAY - timedelta(days=age_days)
            rows.append({
                "reg_code": f"REG-K{serial:05d}",
                "name": messy_name(pseudo_name(rng), rng),
                "birth_date": written_date(birth, rng),
                "event": event,
                "bib": f"BIB-{letter}{i + 1:04d}",
            })
    # planted rows, each found by a named lab (see labs/solutions/answer_key.md)
    planted = [
        ("Vorquel Zindrup", "1986-11-20", "EV-26A"),       # turns 40 on race day: category M40 (lab 2.1)
        ("Pellunox Quarvel", "31/04/1990", "EV-26A"),      # 31 April does not exist: rightly rejected (rule D3)
        ("Zindrup Pellunox", "31/12/1990", "EV-26A"),      # 31 December exists: wrongly rejected (lab 2.2)
        ("آبرونيز قرطيز", "1979-05-02", "EV-26A"),         # madda alef: same key as the next row (lab 2.2)
        ("ابرونيز قرطيز", "1979-05-02", "EV-26B"),
        ("", "2001-03-14", "EV-26B"),                      # missing name (rule N1)
        ("Mobrexa Tazmirk", "2016-01-09", "EV-26B"),       # under 12 on race day (rule A4)
        ("دوزناق إندريب", "1404-07-15", "EV-26B"),         # a Hijri-looking year (rule D4, a known limit)
        ("Quarvel Mobrexa", "29/02/1988", "EV-26A"),       # born on 29 February (rule A2)
    ]
    counters = {"EV-26A": 40, "EV-26B": 24}
    for name, birth, event in planted:
        serial += 1
        counters[event] += 1
        letter = EVENTS[event][0]
        rows.append({"reg_code": f"REG-K{serial:05d}", "name": name, "birth_date": birth,
                     "event": event, "bib": f"BIB-{letter}{counters[event]:04d}"})
    return rows


def results(rows: list[dict[str, str]], rng: random.Random) -> dict[str, list[dict]]:
    out = {}
    for event, (_letter, km, _count) in EVENTS.items():
        items = []
        for row in rows:
            if row["event"] != event:
                continue
            roll = rng.random()
            if roll < 0.05:
                items.append({"bib": row["bib"], "time": "DNF"})
                continue
            if roll < 0.08:
                items.append({"bib": row["bib"], "time": "DNS"})
                continue
            per_km = rng.randint(240, 480)  # 4 to 8 minutes per km
            secs = int(per_km * km)
            h, rest = divmod(secs, 3600)
            m, s = divmod(rest, 60)
            items.append({"bib": row["bib"], "time": f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"})
        items.sort(key=lambda it: it["bib"])
        out[event] = items
    return out


def main() -> None:
    rng = random.Random(SEED)
    rows = registrations(rng)
    data = LABS / "kit" / "library" / "data"
    data.mkdir(parents=True, exist_ok=True)
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=["reg_code", "name", "birth_date", "event", "bib"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    (data / "registrations.csv").write_bytes(b"\xef\xbb\xbf" + buffer.getvalue().encode("utf-8"))
    fakes = LABS / "kit" / "fakes"
    fakes.mkdir(parents=True, exist_ok=True)
    for event, items in results(rows, rng).items():
        (fakes / f"results_{event}.json").write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} registrations; results for {', '.join(EVENTS)}")


if __name__ == "__main__":
    main()
