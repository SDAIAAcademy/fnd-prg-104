# Where the library touches the world outside the code

For each place, the file and function, what it depends on (file system, clock or network), and
how a test can control it (a temporary folder, a value passed in, a stand-in, the fake service).

| Where | Depends on | How a test controls it |
|---|---|---|
| dates.py, age_category | clock: date.today() when no race day is given | make the race day a required argument; tests pass a fixed day |
| records.py, read_registrations | file system: opens the registration file | write a small file in tmp_path |
| records.py, write_clean and clean_file | file system: writes the clean file | write into tmp_path and read it back |
| results.py, fetch_results | network: Vendor T over HTTP | pass a stand-in opener in unit tests; the fake service on 127.0.0.1 in integration tests |
| results.py, _request | environment: the token variable | monkeypatch.setenv and monkeypatch.delenv |
| results.py, the R4 retry (lab 3.2) | clock: a pause of one second | pass a stand-in sleep that records the pause |
| pipeline.py, run | all of the above | an end-to-end test with tmp_path and the fake service |
