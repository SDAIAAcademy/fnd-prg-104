# Review of pull request A

Reviewer: Participant A. Author: Participant B. Whoever merges is a third person (the desk lead),
after the author has answered every comment: the author does not approve or merge their own change.

One row per issue. Where is a file and line on the branch, such as src/regtidy/records.py:12.
Category is one of: correctness, tests, readability, security and personal data.

| Where | Category | Issue | Suggested fix |
|---|---|---|---|
| src/regtidy/records.py:93 | correctness | The key uses the name as written, so "Zindrup Quarvel" and "zindrup  quarvel", or أزبوقة and ازبوقه, count as two runners (rule N7 says one key). The same birth date written as 1984-07-09 and 09/07/1984 also counts twice (D1). | Build the key from name_key(name), parse_date(birth_date) and the stripped event; add one test per variant. |
| src/regtidy/records.py:93 | correctness | row["name"] raises KeyError on a short row, and a row whose name or date cannot be read is not handled, so one bad row stops the run (the same shape as BR-3). | Use row.get, catch ValueError and keep such rows so that cleaning reports them (rule F3). |
| tests/test_dedupe.py:14 | tests | len(kept) <= len(rows) holds for any function that returns a subset, including one that drops nothing; the test cannot fail. On the branch it passes although the export sample holds two repeats. | Assert the exact rows kept: one per runner per race, with the expected reg_codes. |
| tests/test_dedupe.py:7 | security and personal data | The comment says the sample is taken from last season's export of the sign-up form. A copy of a real export must not be in the repository, even partly edited. | Replace it with rows written for the test (codes and pseudo-names) and remove the comment; ask the desk lead whether the old file needs to be purged from history. |
| tests/data/export_sample.csv:1 | security and personal data | The file has contact_email and emergency_contact columns that dedupe never reads: contact data with no purpose in a test. | Drop both columns; keep only reg_code, name, birth_date, event and bib (rule F1). |
| tests/test_dedupe.py:20 | tests | Only an exact repeat is tested; the cases that make deduplication hard (spacing, letter case, alef forms, date forms, the same runner in another race) are missing. | Add parametrised cases for each partition, with the rule in each id. |

What is good about the change: the feature is small and on its own branch, the description says
why it is needed, and keeping the first registration is a clear rule.

Decision (approve, or request changes): request changes.
