# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Statistics of the practice questions and the decks' checkpoints, for the item-writing rules.

    uv run labs/_tools/bank_stats.py

Prints, for assessments/bank.json and for the checkpoints in slides/: the number of items per
day, where the key sits (A to D), how often the key is the longest or the shortest option, and
the true/false keys.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def report(name: str, items: list[tuple[list[str], int, str]]) -> None:
    singles = [(o, k) for o, k, t in items if t == "single"]
    positions = Counter("ABCD"[k] for _, k in singles)
    longest = sum(1 for o, k in singles if len(o[k]) == max(map(len, o)))
    shortest = sum(1 for o, k in singles if len(o[k]) == min(map(len, o)))
    tf = Counter(o[k] for o, k, t in items if t == "tf")
    print(f"{name}: {len(items)} items, {len(singles)} single-answer")
    print(f"  key position: " + ", ".join(f"{p} {positions[p]}" for p in "ABCD"))
    print(f"  key is the longest option in {longest}, the shortest in {shortest} (ties count)")
    if tf:
        print(f"  true/false keys: " + ", ".join(f"{k} {v}" for k, v in sorted(tf.items())))


def bank() -> None:
    data = json.loads((ROOT / "assessments" / "bank.json").read_text(encoding="utf-8"))
    questions = data["questions"]
    print("bank per day: " + ", ".join(f"{d} {n}" for d, n in sorted(Counter(q["day"] for q in questions).items())))
    report("bank", [(q["options"], q["correct"][0], q["type"]) for q in questions])


def checkpoints() -> None:
    items = []
    for deck in sorted((ROOT / "slides").glob("day*.html")):
        for quiz in re.findall(r'<div class="quiz"[^>]*>(.*?)<div class="callout', deck.read_text(encoding="utf-8"), re.DOTALL):
            options = re.findall(r'<div class="opt"([^>]*)>(.*?)</div>', quiz, re.DOTALL)
            texts = [unescape(re.sub(r"<[^>]+>", "", text)).strip() for _, text in options]
            key = next(i for i, (attrs, _) in enumerate(options) if "data-ok" in attrs)
            items.append((texts, key, "single"))
    report("deck checkpoints", items)


if __name__ == "__main__":
    bank()
    checkpoints()
