"""Runner names, in Arabic, English or both.

The organiser's specification, section N (names). normalise_name gives the name printed on the
bib and the results; name_key gives the key used to find the same runner twice.

N1. None, an empty name or a name of spaces only is missing: normalise_name returns None.
N2. Spaces around the name are removed; a run of spaces or tabs inside it becomes one space.
N3. Arabic diacritics (fatha, damma, kasra, shadda, sukun, tanwin) and the tatweel are removed.
N4. Each Latin word starts with a capital letter and continues in small letters.
N5. A name that holds a digit (Western or Arabic-Indic) raises ValueError: a form error.
N6. name_key also writes every alef with a hamza or a madda (أ إ آ) as a bare alef (ا), the
    taa marbuta (ة) as haa (ه) and the alef maqsura (ى) as yaa (ي), and small Latin letters.
N7. Two names with the same name_key are the same name.
"""

from __future__ import annotations

import re

_DIACRITICS = re.compile("[ً-ْ]")
_TATWEEL = "ـ"
_SPACES = re.compile(r"\s+")
_DIGIT = re.compile(r"[0-9٠-٩]")
_KEY_LETTERS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ى": "ي"})


def _latin_word(word: str) -> str:
    if word.isascii():
        return word[:1].upper() + word[1:].lower()
    return word


def normalise_name(text: str | None) -> str | None:
    """The name as printed on the bib (rules N1 to N5)."""
    if text is None or not text.strip():
        return None
    if _DIGIT.search(text):
        raise ValueError(f"a name cannot hold a digit: {text!r}")
    cleaned = _DIACRITICS.sub("", text).replace(_TATWEEL, "")
    cleaned = _SPACES.sub(" ", cleaned).strip()
    if not cleaned:
        return None
    return " ".join(_latin_word(w) for w in cleaned.split(" "))


def name_key(text: str | None) -> str | None:
    """The key that finds the same runner twice (rules N6 and N7)."""
    name = normalise_name(text)
    if name is None:
        return None
    return name.translate(_KEY_LETTERS).lower()
