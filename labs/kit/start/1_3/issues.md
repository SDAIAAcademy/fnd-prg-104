# Five defects reported against the nightly results pipeline

The pipeline (`src/regtidy/pipeline.py`) cleans the registration file, reads the race's results
from the timing contractor's service, joins them on the bib and writes the results table. Each
issue below was sent by a member of the operations team after the 10 km race EV-26A. Each one
has exactly one cause in this version of the library.

**R1.** "A runner who finished in an hour, seven minutes and five seconds is shown as `1:7:05` in
the results table. Every time over an hour with fewer than ten minutes looks like that."

**R2.** "A runner born on 25 November 1986 is in category M40, but on race day (20 November 2026)
the runner was still 39."

**R3.** "The 10 km results table stops after 25 finishers. More than 40 runners finished; the
timing contractor's own page shows them all."

**R4.** "The bib printing desk opened the clean registration file and every Arabic name came out
as strange symbols. The English names are fine."

**R5.** "On the 10 km results table every pace is twice what it should be: a runner who ran
10 km in 50 minutes shows a pace of `10:00` per kilometre instead of `5:00`."

Your task: for each issue, the cheapest test level that would have caught it (unit, integration
or end-to-end), and why, in `levels.md`. Then write two of the tests in `tests/test_issues.py`.
