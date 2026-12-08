# Three bug reports from the registration desks

**BR-1.** "We cleaned the file from the 5 km sign-up desk and every one of its rows was rejected
with 'the name is missing'. Every row has a name. The desk's spreadsheet writes its header row as
`Reg_Code,Name,Birth_Date,Event,Bib`."

**BR-2.** "A registration whose name cell held only a tatweel and a space went through cleaning,
and the bib printer printed a bib with an empty name."

**BR-3.** "Cleaning stopped with `AttributeError: 'NoneType' object has no attribute 'strip'` on a
file in which one row ends after the birth date, and nothing was written at all."

For each report: the smallest test that fails for the reason in the report, then the fix, then
the whole suite. Keep each test in `tests/test_regressions.py`.
