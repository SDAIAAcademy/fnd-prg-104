# Changelog

All notable changes to regtidy. The format follows Keep a Changelog
(https://keepachangelog.com/en/1.1.0/), and versions follow Semantic Versioning
(https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-11-19

The first release for use outside the volunteer team. 1.0.0 because the race day is now a required
argument, which breaks every caller that left it out, and because from now on the public
functions keep their behaviour until the next major version.

### Changed

- `age_category`, `clean_registration` and `clean_file` take the race day as a required
  argument; they no longer use today's date when it is left out.
- The library is a package: install it with `uv sync`, or build a wheel with `uv build`.

### Added

- `fetch_results` retries a 503 answer once, after one second (rule R4), and takes a `sleep`
  argument for tests.
- `dedupe_registrations` drops repeated registrations of one runner in one race.
- A README with a quick start and known limits, reference pages from the docstrings, and a CI
  workflow that runs the tests with coverage on every push and pull request.

### Fixed

- Finish times with seconds over 59 are refused (T2), and a pace of 4:59.6 per km prints 5:00, not 4:60.
- A runner who is 40 on race day is M40, not O; 31 December is a date; the alef with a madda matches the bare
  alef in name keys (A3, D3, N6).
- Registration files whose header names are capitalised or spaced are read (F1); a name of only a
  tatweel and spaces is missing (N1); a short row is rejected with its reason instead of stopping
  the file (F3).

## [0.3.0]

The version the volunteer team used before the course: untested.
