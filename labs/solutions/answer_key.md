# Answer key of the labs

The reference work of every lab is in `labs/solutions/<lab>/`; `uv run labs/solutions/run.py all`
starts each lab in a temporary folder, applies it, and runs the lab's check. This page lists what
each lab is meant to find, for trainers and for participants checking their work after a lab.
Defects and issues are named by the rule of the specification they break.

## Day 1

- **1.1** (AI-off) First tests for `parse_finish_time` from rules T1, T3 and T4. The check breaks
  T1 (mm:ss refused), T3 (Arabic-Indic digits ignored) and T4 (DNF and DNS only in capitals); two of
  three must be caught.
- **1.2** The defect: `parse_finish_time` checks the minutes but not the seconds, so `"41:75"` is
  accepted (T2). The fix checks both. The error tests must fail on the library as it was.
- **1.3** (Addition) Levels: R1 unit (`format_time` drops the zero of the minutes), R2 unit
  (`age_on` counts days // 365), R3 integration (the code reads the key `next_page`; the service
  sends `next`), R4 integration (the clean file is written in another encoding), R5 end-to-end (the
  command line passes 5 km for every race). Four of five right is the bar (LO1).
- **1.4** Coverage of `times.py`: 84% with the tests of 1.1 and 1.2, 97% after the missing
  branches, 100% line and branch. What 100% hid: `pace_per_km` printed `4:60` for 2996 s over
  10 km; a boundary test at a pace that rounds up to the next minute shows it.

## Day 2

- **2.1** Seeded defect 1, rule A3: a runner who is exactly 40 on race day is O, not M40
  (`age > 40`). The check also tries three other broken boundaries: 18 still J, 11 allowed, a
  birthday on race day not counted.
- **2.2** Seeded defect 2, rule D3: the month table gives December 30 days, so 31 December is
  refused. Seeded defect 3, rule N6: the matching key does not unify the alef with a madda (آ) with
  the bare alef. Two of the three seeded defects of 2.1 and 2.2 is the course's bar (LO2).
- **2.3** (Addition) The tables of 2.1 and 2.2 as parametrised tests with ids naming the rule; a
  fixture `registration_file` in `tests/conftest.py` writing four rows with a byte-order mark into
  `tmp_path`, used by two tests of `clean_file`.
- **2.4** (Addition) BR-1: header names are not stripped and lower-cased, so `Name` is not `name`
  (F1). BR-2: a name of a tatweel and a space becomes "" instead of None (N1, N3). BR-3: a short
  row raises AttributeError and stops the file instead of being rejected (F3).

## Day 3

- **3.1** `age_category` reads today's date when no race day is given; the race day becomes a
  required argument of `age_category`, `clean_registration` and `clean_file`. A test with a race
  day years from today catches a version that reads the clock. File tests in `tmp_path`: F1 with
  and without a byte-order mark, F2 no mark in the clean file and the row order kept, F3 a rejected
  row reported and not written.
- **3.2** Unit tests with a stand-in opener (R1, R2, R5), the token through `monkeypatch` (R3),
  integration tests against the fake service (`serve()`; EV-26B has 28 results, three pages of 10),
  and the R4 retry added with an injectable `sleep`: one 503 retried after one second, a second 503
  raises, a 404 is not retried.
- **3.3** Pull request A (Participant B, `dedupe_registrations`), three seeded issues:
  1. correctness, `records.py`, the key line: repeats are matched on the name as written, not on
     `name_key` (N7), and on the birth date as written, not as a date (D1);
  2. tests, `tests/test_dedupe.py`, `assert len(kept) <= len(rows)`: a test that cannot fail;
  3. security and personal data, `tests/data/export_sample.csv` and the comment above `SAMPLE`: a
     fixture described as taken from last season's export, with contact columns the test never
     reads.
- **3.4** Pull request B (Participant C, drafted with an assistant; written by the course in that
  style), three seeded issues:
  1. security, `results.py`: a token written in the code as a default, and printed on every request
     (R3);
  2. correctness, `results.py`: `except Exception` retries every error, then returns an empty page,
     so an outage reads as a race with no results (R4); five tests of the suite fail on the branch;
  3. readability, `results.py`: settings nobody asked for (`retries`, an unused `cache_dir`) and a
     pause of 2500 ms with a comment claiming a requirement that is not in the specification.
  Four of the six issues of 3.3 and 3.4, each with a suggested fix, is the course's bar (LO4).
  Reference decision for both: request changes. In both reviews the author, the reviewer and the
  merger are three different people.
- After 3.4 the course merges a corrected `dedupe_registrations` (`labs/kit/after/3_4/`), with a
  test per partition; pull request B is not merged.

## Day 4

- **4.1** `[build-system]` with `uv_build`, `package = false` and `pythonpath = ["src"]` removed,
  `uv lock`, `uv build`; the wheel holds the seven modules and its metadata, no tests. In a fresh
  environment with only the wheel and pytest, `regtidy.__file__` is under `site-packages` and the
  whole suite passes.
- **4.2** A README with install, quick start (`73 read, 69 written, 4 rejected` on the course
  data), the rules, reference pages, tests and known limits; docstrings for the two public names
  without one (`CleanReport`, `pipeline.main`); `uv run pdoc regtidy -o docs/reference`.
- **4.3** The workflow: `actions/checkout@v7`, `astral-sh/setup-uv@v10.4.0`, `uv sync --locked`,
  `uv run coverage run --branch -m pytest -q`, `uv run coverage report -m`. The seeded regression
  ("Simplify the age category bands") uses inclusive upper ages, so 18, 40 and 50 fall one
  category too low; five tests fail. The fix restores the comparisons of rule A3 on the branch.
- **4.4** (Addition) Version 1.0.0 (the race day became a required argument: a breaking change,
  and the first stable release), in `pyproject.toml` and `__init__.py`; `uv lock`; a change log
  entry with Changed, Added and Fixed; the annotated tag `v1.0.0` on a commit the local runner
  passed; a capstone plan.
