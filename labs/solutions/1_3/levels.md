# The cheapest test level for each report

R1: unit, the missing zero is made inside format_time alone; a test that calls it with 4025 seconds shows it
R2: unit, the age is computed inside age_on alone; a test with a birthday five days after race day shows it
R3: integration, each part works on its own terms; the defect is in how our code reads the service's pages (the key "next"), so only a test against the service, or a faithful fake of it, shows it
R4: integration, the text is right in memory; the defect appears only when the file is written and read back by another program, so the test writes to a file and reads it as UTF-8
R5: end-to-end, format, pace and run are each right when given 10 km; the command line passes 5, so only running the whole command shows it
