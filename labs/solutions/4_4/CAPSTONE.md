# My capstone plan

- **The library:** regtidy, the course library, which cleans race registrations and results.
- **Tests now and to add:** the suite covers rules T, D, A, N, F and R with partitions,
  boundaries, files in temporary folders, the clock passed in and the fake results service. I will
  add tests for `build_table` (ranking ties within a category) and an end-to-end test of
  `pipeline.run` with a temporary folder and the fake service.
- **CI:** the workflow from Lab 4.3, on a public GitHub repository, running on every push to main
  and every pull request; coverage reported in the log.
- **README and reference pages:** a section on the command line (`python -m regtidy.pipeline`)
  with one full example, and a docstring example for `name_key`.
- **Release:** v1.0.1 if I only fix and document; v1.1.0 if I add the ranking tie rule as a
  feature. Every change in the change log, for registration desk staff, not developers.
- **Generated code:** I will use an assistant for the end-to-end test's set-up code. Each piece
  goes through a pull request reviewed by a peer against the course checklist, and I must be able
  to explain every line in the defence.
- **Known limits to document:** Gregorian dates only; names in other scripts are not matched;
  one retry only on the results service.
