# What coverage showed, and what it hid

1. At the start, the 17 tests gave `times.py` 84% line coverage: 5 of its 31 statements never
   ran, the "under an hour" return of format_time and the four lines of pace_per_km.
2. One pace test with a round time (3000 seconds over 10 km, "5:00") took it to 97%. The line
   still missing was format_time under an hour: the R1 test only ever gives it more than an hour.
3. A test of 41:07 (2467 seconds) took `times.py` to 100% line coverage, and to 100% with branch
   coverage on as well. Every test passed.
4. At 100% the pace defect was still there: 2996 seconds over 10 km is 299.6 seconds per km, and
   the library printed 4:60. Coverage says a line ran, not that its result was checked at the
   value where it goes wrong. The boundary case found it; the fix rounds the whole seconds first,
   then splits them into minutes and seconds.
