"""Finish times and paces.

The organiser's specification, section T (finish times):

T1. A finish time is written "h:mm:ss" or "mm:ss". Spaces around it are ignored.
T2. Minutes and seconds are two digits from 00 to 59. Hours are one or two digits.
T3. Arabic-Indic digits (٠ to ٩) count as the digits 0 to 9.
T4. "DNF" (did not finish) and "DNS" (did not start), in any case, give None.
T5. Anything else raises ValueError, and the message repeats the text it was given.
T6. A finish time of zero raises ValueError: nobody finishes in no time.
"""

from __future__ import annotations

import re

_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
_PATTERN = re.compile(r"^(?:(\d{1,2}):)?(\d{2}):(\d{2})$")


def parse_finish_time(text: str) -> int | None:
    """Return a finish time in whole seconds, or None for DNF and DNS (rules T1 to T6)."""
    cleaned = text.strip().translate(_ARABIC_DIGITS)
    if cleaned.upper() in ("DNF", "DNS"):
        return None
    match = _PATTERN.match(cleaned)
    if not match:
        raise ValueError(f"not a finish time: {text!r}")
    hours = int(match.group(1) or 0)
    minutes = int(match.group(2))
    seconds = int(match.group(3))
    if minutes > 59 or seconds > 59:
        raise ValueError(f"minutes or seconds out of range: {text!r}")
    total = hours * 3600 + minutes * 60 + seconds
    if total == 0:
        raise ValueError(f"a finish time cannot be zero: {text!r}")
    return total


def format_time(seconds: int) -> str:
    """Write whole seconds as "h:mm:ss", or "mm:ss" under one hour."""
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def pace_per_km(seconds: int, km: float) -> str:
    """The average pace as "m:ss" per kilometre, rounded to the nearest second."""
    per_km = seconds / km
    minutes = int(per_km // 60)
    secs = round(per_km % 60)
    return f"{minutes}:{secs:02d}"
