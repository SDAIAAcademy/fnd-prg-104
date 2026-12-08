# regtidy

Cleans the race registrations and results of the running events organiser: finish times, birth
dates and age categories on race day, runner names in Arabic and English, the registration file,
and the results from the timing contractor's results service. Python 3.11 or later, standard
library only.

## Install

You need [uv](https://docs.astral.sh/uv/). In a copy of this repository:

```bash
uv sync
```

This creates `.venv/` with the library's environment, from `uv.lock`, and installs `regtidy`
in it. To use the library in another project, build a wheel with `uv build` and install the file
from `dist/` there.

## Quick start

Clean the sample registration file for the race on 20 November 2026. Start `uv run python` in the
folder of this README and type:

```python
from datetime import date

from regtidy.records import clean_file

report = clean_file("data/registrations.csv", "clean.csv", date(2026, 11, 20))
print(f"{report.read} read, {report.written} written, {len(report.rejected)} rejected")
for reg_code, reason in report.rejected[:3]:
    print(reg_code, reason)
```

You should see `73 read, 69 written, 4 rejected`, then the first three rejected rows with their
reasons. `clean.csv` holds the clean rows; the input is never changed.

The pieces can be used on their own:

```python
from datetime import date

from regtidy.dates import age_category, parse_date
from regtidy.names import name_key, normalise_name
from regtidy.times import format_time, parse_finish_time

parse_finish_time("٤١:٠٧")                       # 2467 seconds
age_category(parse_date("20/11/1986"), date(2026, 11, 20))   # "M40"
name_key(normalise_name("  آبرونيز "))           # "ابرونيز"
```

## The rules

Each module starts with the part of the organiser's specification it follows: section T (finish
times) in `times.py`, D and A (dates and categories) in `dates.py`, N (names) in `names.py`, F
(files) in `records.py`, R (the results service) in `results.py`. The tests name the rule each
case checks.

## Reference pages

```bash
uv run pdoc regtidy -o docs/reference
```

writes the reference pages from the docstrings; open `docs/reference/index.html`. The folder is
not committed.

## Tests

```bash
uv run pytest
uv run coverage run --branch -m pytest && uv run coverage report
```

The suite needs no network and no real files: tests write into temporary folders, pass the race
day in, and talk to a fake results service on 127.0.0.1 (`tests/fakes/vendor_t.py`). It runs in a
few seconds.

## Known limits

- Dates are Gregorian only. A year from 1300 to 1500 is refused with "looks like a Hijri year"
  (rule D4); it is not converted.
- Names are matched by `name_key` (rule N6): alef forms, taa marbuta and alef maqsura, letter case
  and spacing. Two spellings that differ in other letters, or a name written in Arabic by one
  runner and in Latin letters by another, are not matched.
- A name holding a digit is refused as a form error (N5), even if that is how the runner writes it.
- The results service is retried once on a 503 (R4); a longer outage raises `ResultsUnavailable`.
- All data in this repository is synthetic: codes and invented names, no real runners.

## Who to ask

Open an issue in this repository. Changes come as small pull requests, reviewed by someone other
than their author.
