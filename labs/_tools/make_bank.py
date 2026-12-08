# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write assessments/bank.json from the question list below (practice questions only).

    uv run labs/_tools/make_bank.py            # writes assessments/bank.json of this course

This script is the source of the bank: edit the questions here, then run it. Same bytes on every run.

Each item: (id, lo, day, session, type, prompt, options, correct index, explanation, misconceptions)
Scenarios use other desks of the organiser or other teams, never a lab's own answer.
"""
import json
import sys
from pathlib import Path

Q = []


def q(qid, lo, day, session, prompt, options, correct, explanation, why, kind="single", level="apply"):
    assert len(options) == len(why)
    assert why[correct] == ""
    assert all(w for i, w in enumerate(why) if i != correct)
    Q.append({"id": qid, "type": kind, "prompt": prompt, "options": options, "correct": [correct],
              "explanation": explanation, "misconceptions": why, "lo": lo, "day": day, "session": session,
              "level": level, "pool": "practice", "weight": 1})


# ---------------------------------------------------------------- Day 1
q("d1-expected-from-code", ["LO3"], "day1", 1,
  "A volunteer tests the kit store's pack_weight function by writing expected = pack_weight(items) and then assert pack_weight(items) == expected. What does this test show?",
  ["That pack_weight gives the same answer twice in a row",
   "That pack_weight follows the store's weighing rule for every item",
   "That pack_weight is correct for the items chosen",
   "That pack_weight cannot raise an error"],
  0, "The expected value came from the code under test, so the test only checks that the code agrees with itself.",
  ["", "Assumes the code's output follows the rule, which is the thing to be tested",
   "Treats a value produced by the code as a value worked out by hand",
   "Confuses a repeated call with a test of the error rules"])

q("d1-empty-suite", ["LO3"], "day1", 1,
  "A new repository's CI step runs pytest. The log ends with 'no tests ran' and pytest's exit code is 5. What should the team conclude?",
  ["The suite passed, since nothing failed",
   "pytest crashed while importing one of the project's plugins",
   "No test was collected, so nothing was checked",
   "Some tests were skipped on purpose"],
  2, "Exit code 5 means no tests were collected; an empty suite checks nothing and must not count as a pass.",
  ["Reads the absence of failures as success",
   "Confuses exit code 5 with an internal error or a usage error",
   "",
   "Confuses collecting no tests with skipping collected ones"])

q("d1-one-reason", ["LO3"], "day1", 2,
  "A test of the volunteer desk's shift_minutes holds six asserts, one per rule, and fails at the second. What do you not know from this failure?",
  ["Which rule of the specification the second assert was checking",
   "Whether the rules checked by the last four asserts hold",
   "That at least one rule is broken",
   "Which input the second assert used"],
  1, "pytest stops a test at its first failing assert, so the four rules after it were never checked in that run.",
  ["The failing line shows its assert and the rule it stands for",
   "",
   "A failure always shows that something is broken",
   "The failure report prints the input of the failing assert"])

q("d1-change-code-not-test", ["LO3", "LO2"], "day1", 2,
  "The ticket desk's rule says a discount code has 8 characters. A test that expects ValueError for a 9-character code fails with 'DID NOT RAISE'. The rule is right. What is the next step?",
  ["Change the test so that it expects no error for 9 characters",
   "Remove the test until the rule is discussed again",
   "Add a second assert to the same test",
   "Change the code so that it refuses codes longer than 8"],
  3, "The test stands for a rule that is right, so the code is what has to change; the test stays as a guard.",
  ["Bends the test to the code although the rule is right",
   "Throws away the only evidence of the defect",
   "Adds a second reason to fail without fixing the first",
   ""])

q("d1-level-unit", ["LO1"], "day1", 3,
  "The ticket desk reports that a 15% discount on 39.99 shows 5.99 instead of 6.00 (5.9985 rounded to the nearest cent). The discount function cuts off instead of rounding. What is the cheapest test level that catches this?",
  ["A unit test of the discount function",
   "An integration test with the payment file",
   "An end-to-end test of the whole booking",
   "A manual check of the printed receipts"],
  0, "The defect lives inside one function, so a unit test with the input 39.99 and the expected 6.00 catches it fastest and points straight at it.",
  ["", "Looks for a boundary that the defect does not involve",
   "Would catch it, at the highest cost and without pointing to the rounding",
   "Relies on a person noticing, which is not a test that can be rerun"])

q("d1-level-wiring", ["LO1"], "day1", 3,
  "Every function of the kit store's nightly packing job passes its tests, and the job reads and writes its files correctly. The scheduler starts the job with last week's folder. Which level of test is the cheapest that catches this?",
  ["A unit test of the packing function",
   "An integration test of reading the order file from the right folder",
   "An end-to-end test that runs the job as the scheduler does",
   "A unit test of the folder-name function"],
  2, "Each part is right; only the wiring that starts the job is wrong, so only a test of the whole job as it is started sees it.",
  ["Tests a part that already works",
   "Tests a boundary that already works",
   "",
   "Tests a function that returns the right name when called correctly"])

q("d1-line-vs-branch", ["LO3"], "day1", 4,
  "100% line coverage of a function means that every branch of its if statements has run.",
  ["True", "False"],
  1, "A line can run while one branch out of it never does: an if whose body always runs gives 100% lines and a missing branch.",
  ["Confuses running every line with taking every path between lines", ""], kind="tf", level="understand")

q("d1-coverage-hides", ["LO1", "LO3"], "day1", 4,
  "The volunteer desk's meals_needed(volunteers) returns volunteers // 10 + 1 boxes. One test with 25 volunteers expects 3 and passes, and the function has 100% coverage. What is the most useful next test?",
  ["A second test with 25 volunteers",
   "A test with 30 volunteers, an exact multiple of 10",
   "A test that meals_needed returns an int",
   "A test with 1,000 volunteers to check speed"],
  1, "At an exact multiple the formula gives one box too many (4 for 30); full coverage could not show it, a boundary case does.",
  ["Repeats a case that already passes", "",
   "Checks the type, not the rule; 4 is an int too",
   "Tests speed, which is not the risk in this formula"])


# ---------------------------------------------------------------- Day 2
q("d2-partitions-count", ["LO2"], "day2", 1,
  "The volunteer desk's rule: a shift of 15 to 59 minutes is SHORT, 60 to 240 is STANDARD, 241 to 480 is LONG; anything else is refused. How many equivalence partitions does the rule make?",
  ["Three", "Four", "Five", "Six"],
  2, "Three accepted ranges and two refused ones, below 15 and above 480: five partitions.",
  ["Forgets the refused inputs, which the code must also handle",
   "Counts only one refused partition, though inputs can fall off either end",
   "",
   "Counts a boundary as a partition of its own"])

q("d2-boundary-pair", ["LO2"], "day2", 1,
  "Under the same rule, which pair of cases tests the edge between STANDARD and LONG?",
  ["120 and 360", "240 and 241", "241 alone", "60, 240 and 480"],
  1, "The edge lies between 240 and 241; one case on each side shows whether it moved either way.",
  ["Both cases sit inside partitions, far from the edge",
   "",
   "Tests one side only, so an edge moved the other way goes unseen",
   "Tests other edges, not this one"])

q("d2-trace", ["LO2"], "day2", 1,
  "A reviewer reads test_shift_240_is_standard and wants to know whether it is right. What lets the reviewer check it without asking the author?",
  ["A note in the test of which rule and which boundary it tests",
   "A higher coverage figure for the module",
   "A longer test name",
   "The test's run time"],
  0, "Tracing the case to its rule lets anyone compare the expected value with the rule's text.",
  ["", "Coverage says lines ran, not which rule a case stands for",
   "A longer name can still leave the rule unsaid",
   "Speed says nothing about whether the expected value is right"])

q("d2-three-nothings", ["LO2"], "day2", 2,
  "The kit store's label matcher has tests for None and for an empty string. Which input is still a separate partition of 'no label'?",
  ["A label of one Latin letter", "A label in capitals", "A string of three spaces", "A label with a tatweel"],
  2, "A string of spaces looks empty and is not; code that tests for '' alone lets it through.",
  ["Is a short label, not an empty one",
   "Is a letter-case variant, a different partition",
   "",
   "Is an Arabic writing variant, not an empty value"])

q("d2-alef-key", ["LO2"], "day2", 2,
  "A matching key must give one key for every way of writing a word. Tests cover أ against ا and إ against ا. Which case is still missing from the alef partition?",
  ["آ against ا", "ة against ه", "ى against ي", "ـ removed from a word"],
  0, "The alef with a madda is the remaining alef form; the other options belong to other partitions.",
  ["", "Belongs to the final-letter partition, not the alef one",
   "Belongs to the final-letter partition, not the alef one",
   "Is the tatweel, a different variant"])

q("d2-silent", ["LO2"], "day2", 2,
  "A cleaning function never raises an error on Arabic names, so the team concludes it handles them correctly.",
  ["True", "False"],
  1, "Text defects often fail silently: a wrong key or a dropped mark raises nothing and still harms the runner.",
  ["Takes the absence of errors as evidence of correct output", ""], kind="tf", level="understand")

q("d2-parametrize", ["LO3"], "day2", 3,
  "A colleague tests twelve shirt sizes with a for loop inside one test. The third case fails. What does the run not show?",
  ["Which line failed", "Whether cases four to twelve pass", "That at least one size is wrong", "The value the third case returned"],
  1, "An assert failure ends the test, so the cases after it never run; parametrize gives each case its own result.",
  ["The failure report gives the line", "", "Any failure shows that something is wrong",
   "pytest prints both sides of the failing assert"])

q("d2-tmp-path", ["LO3"], "day2", 3,
  "A fixture writes its sample file to a fixed path in the system's temporary folder. Two test runs start at the same moment on a shared build machine. What is the risk?",
  ["None: the system's temporary folder is cleaned on restart",
   "The runs read and overwrite each other's file",
   "pytest refuses to run fixtures that write files",
   "The test becomes an end-to-end test"],
  1, "A fixed path is shared; tmp_path gives each test its own folder.",
  ["Confuses being temporary with being private to one run", "",
   "pytest allows fixtures to write files; tmp_path exists for that",
   "Where a file is written does not change the test's level"])

q("d2-red-first", ["LO3"], "day2", 4,
  "After fixing a reported defect, a developer writes a regression test, and it passes on the first run. What is still unknown?",
  ["Whether the test would have failed without the fix",
   "Whether pytest is installed",
   "Whether the fix compiles",
   "Whether the new test file is collected by pytest at all"],
  0, "A regression test proves the fix only if it fails without it; undo the fix briefly and watch it go red.",
  ["", "A passing run shows pytest ran", "A passing run shows the code imports and runs",
   "A passing run shows the test was collected"])

q("d2-not-a-bug", ["LO2"], "day2", 4,
  "A runner reports that the birth date 2001-3-14 was refused. Rule D1 asks for a two-digit month in that form. What should happen?",
  ["Change the code to accept one-digit months",
   "Add a test that the date is refused, and answer the runner with the rule",
   "Ignore the report, since the code is right",
   "Delete rule D1 from the specification"],
  1, "The code follows the rule, so the case becomes a test documenting the rule and the reporter gets an answer; changing the rule is its owner's decision.",
  ["Changes behaviour against the rule without its owner", "",
   "Loses the case and leaves the runner without an answer",
   "Changes a rule nobody asked to change"])


# ---------------------------------------------------------------- Day 3
q("d3-clock-flake", ["LO3"], "day3", 1,
  "The volunteer desk's test of can_volunteer(birth) passed for months and fails today, with no change to the code or the test. What is the most likely cause?",
  ["pytest was upgraded overnight",
   "The test file's encoding changed",
   "Tests run in a random order",
   "The function reads today's date"],
  3, "A function that reads the clock gives another answer when the day changes, such as a volunteer's birthday; pass the day in instead.",
  ["An upgrade would change many tests, and nothing was upgraded",
   "An encoding change would stop the file from importing, not change one answer",
   "pytest runs tests in file order unless a plugin changes it",
   ""])

q("d3-fake", ["LO3"], "day3", 1,
  "A small HTTP server on 127.0.0.1 answers like the stock service's contract, counts requests, and can be told to answer 503 first. What kind of test double is it?",
  ["A mock", "A stub", "A fixture", "A fake"],
  3, "A fake is a working, simpler version of the real thing that keeps its contract.",
  ["A mock is judged by the calls it records, not by serving a contract",
   "A stub returns fixed answers inside the process; it does not run a service",
   "A fixture is how pytest provides an object to a test, not a kind of double",
   ""], level="understand")

q("d3-day-argument", ["LO3"], "day3", 1,
  "Passing the day into a function, instead of reading the clock inside it, lets a test choose the day without patching anything.",
  ["True", "False"],
  0, "The day becomes an ordinary argument: the test passes any day it likes, and so does every caller.",
  ["", "Assumes the clock must always be patched to control it"], kind="tf", level="understand")

q("d3-no-wait", ["LO3"], "day3", 2,
  "A test of the kit store's retry takes one second because the code really pauses before retrying. What is the best change?",
  ["Mark the test as slow and skip it in the default run",
   "Lower the pause in the code to 0.01 s",
   "Run the tests in parallel",
   "Pass in a stand-in sleep that records the pause"],
  3, "The pause becomes an argument; the test passes a stand-in, waits for nothing, and can check the pause was one second.",
  ["A skipped test checks nothing", "Changes the behaviour the rule asks for, to suit a test",
   "Hides the wait without removing it, and slows every machine with few cores", ""])

q("d3-fake-only", ["LO1", "LO3"], "day3", 2,
  "Which question can the integration test against the fake service answer, and a unit test with a stand-in opener cannot?",
  ["Whether real HTTP requests, headers and pages fit together",
   "Whether a 404 raises the right error",
   "Whether the pause before a retry is one second",
   "Whether each page's JSON is read into the right result fields"],
  0, "Only a test over real HTTP exercises the request building, the headers and the paging together.",
  ["", "A stand-in that raises the 404 answers this faster",
   "A stand-in sleep answers this without any network",
   "A stand-in that returns the JSON body answers this"])

q("d3-test-token", ["LO3", "LO4"], "day3", 2,
  "A test of the kit store's mailer needs the mail key, which the code reads from an environment variable. Where should the test's value come from?",
  ["The team's real key, stored as a CI secret",
   "A constant in the test file, copied from the real configuration file",
   "monkeypatch.setenv with an invented value such as fprg104_demo_mail",
   "The developer's own key, set in their shell"],
  2, "An invented value set for the one test is enough to check the code reads the variable, and exposes nothing.",
  ["Tests should not need a real key at all", "Puts a real secret in the repository",
   "", "Makes the test depend on one person's machine and secret"])

q("d3-split", ["LO4"], "day3", 3,
  "A reviewer may send back a pull request that is too large to read in one sitting, asking for it to be split.",
  ["True", "False"],
  0, "A change too large to read gets a skim, not a review; asking for smaller pull requests is a fair comment.",
  ["", "Assumes a reviewer must accept whatever size is sent"], kind="tf", level="understand")

q("d3-fixture-data", ["LO4"], "day3", 3,
  "A pull request adds a fixture of 200 rows described as 'last month's sign-ups, names shortened'. The test reads only the event column. What is the main review comment?",
  ["Readability: the file is long",
   "Personal data: use a few invented rows with only the columns the test reads",
   "Tests: add more assertions on the names",
   "Correctness: shortened names may not match"],
  1, "Real people's data, even shortened, does not belong in a repository; a test needs only synthetic rows and the columns it reads.",
  ["Length is the smallest problem with this file", "",
   "Asserting on real names makes the personal data problem worse",
   "Treats the data as fit for use and misses why it should not be there"])

q("d3-roles", ["LO4"], "day3", 3,
  "In a team of three, a developer opened a pull request and approved it themselves. What should happen next?",
  ["Merge it, since it is approved",
   "Another team member reviews it, and someone other than the author merges",
   "The author merges and asks for a review afterwards",
   "The author approves it a second time after rereading it"],
  1, "The author does not approve or merge their own change: a reviewer decides and someone other than the author merges.",
  ["Counts the author's own approval as a review", "",
   "A review after the merge cannot stop a defect from shipping",
   "A second look by the same person is not a second reader"])

q("d3-broad-except", ["LO4"], "day3", 4,
  "An assistant-drafted change wraps the kit store's stock_level in except Exception: return 0. What is the strongest comment?",
  ["Readability: add a comment explaining the except",
   "Tests: add a test that 0 is returned on error",
   "Correctness: an outage now reads as 'out of stock'; catch the specific error and raise",
   "Security: log the exception with its full details"],
  2, "Swallowing every error turns a failure into a wrong answer; the fix is to catch only what the rule names and let the rest raise.",
  ["Explains the problem without fixing it", "Locks the wrong behaviour in with a test", "",
   "Logging does not stop the wrong answer, and full details can leak data"])

q("d3-owner", ["LO4"], "day3", 4,
  "A participant opened a pull request whose code they drafted with an assistant. Who answers the review comments?",
  ["The reviewer, who found the issues",
   "Nobody: generated code is accepted or rejected as a whole",
   "The participant who opened it",
   "The assistant, through a new prompt"],
  2, "The person who opens the pull request is its author and owns every line, however it was drafted.",
  ["The reviewer asks; the author answers", "Generated code is reviewed line by line like any other", "",
   "A tool can help draft an answer, but the author is accountable for it"])

q("d3-claims", ["LO4"], "day3", 4,
  "A pull request description says the change is 'thoroughly tested'. What should the reviewer do with that claim?",
  ["Find the test that would fail if the change were wrong",
   "Accept it, since the author knows the change better than the reviewer",
   "Ask the author to remove the word",
   "Count the new tests"],
  0, "A claim is checked against the code: a test that would fail on a wrong change is the evidence.",
  ["", "Fluency or confidence in a description is not evidence",
   "Changes the wording, not the evidence",
   "A number of tests says nothing about whether they can fail"])


# ---------------------------------------------------------------- Day 4
q("d4-installed", ["LO5"], "day4", 1,
  "The volunteer desk builds a shiftplan wheel and wants to know whether what users install works. Which run shows it?",
  ["pytest in the project folder, after the build",
   "uv build a second time, to check the build is repeatable",
   "Opening the wheel to check its file list",
   "pytest in a folder holding only the tests, with a fresh environment where only the wheel and pytest are installed"],
  3, "Only a fresh environment with the tests alone forces the import to come from the installed wheel.",
  ["The project folder's source can be imported instead of the wheel",
   "A repeatable build says nothing about whether the result works",
   "A file list shows what is there, not that it works", ""])

q("d4-wheel-content", ["LO5"], "day4", 1,
  "A wheel built from the standard metadata holds the package's tests, so users can run them after installing.",
  ["True", "False"],
  1, "A wheel holds the package's modules and its metadata; tests, data and the lock file stay in the repository.",
  ["Confuses the wheel with the source repository", ""], kind="tf", level="understand")

q("d4-build-backend", ["LO5"], "day4", 1,
  "Which table of pyproject.toml tells a build tool how to turn the source into a wheel?",
  ["[project]", "[dependency-groups]", "[tool.pytest.ini_options]", "[build-system]"],
  3, "[build-system] names the build backend and the versions of it the build may use.",
  ["Holds the metadata: name, version, dependencies",
   "Holds what developers need, such as pytest",
   "Configures one tool, pytest, and nothing about building", ""], level="remember")

q("d4-quick-start", ["LO5"], "day4", 2,
  "A README's quick start reads: 'from shiftplan import load_week; load_week(\"my_roster.csv\")'. A peer tries it and gets FileNotFoundError. What should change?",
  ["Nothing: the peer should create their own roster file",
   "Add a sentence telling readers to adapt the path to a roster file of their own",
   "Remove the quick start, since examples go out of date",
   "Use a file the repository ships, and show the output it gives"],
  3, "A quick start must run exactly as written on a fresh clone, and show what the reader should see.",
  ["Blames the reader for a gap in the README",
   "Still leaves the reader without a file to try",
   "Removes the part strangers need most", ""])

q("d4-docstring", ["LO5"], "day4", 2,
  "Which docstring of the kit store's shirt_size(chest_cm) tells a caller what it promises?",
  ["\"Returns the size.\"",
   "\"Shirt size for a chest in whole cm: S 70-91, M 92-99, L 100-107, XL 108-120; ValueError outside 70-120 (K1, K2).\"",
   "\"Written in 2025 by the kit team; see the code for details.\"",
   "\"Uses if statements to compare the chest with the size limits.\""],
  1, "A promise states what goes in, what comes out, what raises, and the rules; the body is not needed to use it.",
  ["Says nothing about inputs, outputs or errors", "",
   "History and a pointer to the code are not a promise",
   "Describes how the code works, not what it promises"])

q("d4-limits", ["LO5"], "day4", 2,
  "The README's known limits section is the place to say which inputs the code refuses or handles wrongly.",
  ["True", "False"],
  0, "Known limits tell users, especially those affected, where the code may fail them.",
  ["", "Assumes limits belong only in an issue tracker, out of users' sight"], kind="tf", level="understand")

q("d4-locked", ["LO6"], "day4", 3,
  "A CI run fails at 'uv sync --locked'. The tests pass on the developer's laptop. What is the most likely cause?",
  ["A test fails only on the operating system of the CI machine, not on the laptop",
   "The checkout action fetched the wrong branch",
   "pyproject.toml was changed and the updated uv.lock was not committed",
   "pytest is missing from the CI machine"],
  2, "--locked refuses a lock file that no longer matches pyproject.toml; run uv lock and commit the result.",
  ["Tests run after this step, so none has run yet",
   "A wrong branch would still have a matching lock file",
   "", "pytest comes from the lock file, which this step installs"])

q("d4-ci-clean", ["LO6"], "day4", 3,
  "Why does CI start each run from a fresh checkout instead of the developer's folder?",
  ["So that it shows the committed code works without anything only one machine has",
   "Because a fresh checkout is faster than copying a folder",
   "Because CI services cannot read a folder that contains a .venv or other local files",
   "So that the developer's tests are skipped"],
  0, "Uncommitted files, a local .venv and local settings can make code pass on one machine only; a fresh checkout has none of them.",
  ["", "Speed is not the reason; a fresh install is often slower",
   "Treats a design choice as a technical limit", "CI runs the tests; it does not skip them"])

q("d4-required-check", ["LO6"], "day4", 3,
  "A team wants no pull request merged while its tests fail. What does that?",
  ["A reminder in the README",
   "A rule that reviewers run the tests by hand",
   "A workflow that runs on every pull request and posts its result on the pull request",
   "A workflow on pull requests, made a required status check of the main branch"],
  3, "The workflow produces the result; making it a required check is what blocks the merge.",
  ["A reminder relies on people remembering",
   "Hand runs are skipped under time pressure",
   "Without being required, a red run can still be merged", ""])

q("d4-semver", ["LO6"], "day4", 4,
  "The kit store's label library 3.4.2 gains a new optional argument; every existing call keeps working. What is the next version?",
  ["4.0.0", "3.5.0", "3.4.3", "3.4.2.1"],
  1, "A new feature that breaks nothing is a minor version: 3.5.0.",
  ["A major version signals that something breaks", "",
   "A patch is for fixes only, not new features", "Semantic versions have three numbers"], level="apply")

q("d4-changelog", ["LO6"], "day4", 4,
  "Which line belongs in a change log entry under Fixed?",
  ["Refactored the _parse helper into two smaller helpers for readability",
   "Merged branch 'fix-70'",
   "A shift written '1h 70m' is now refused, as rule S2 says",
   "Bumped version"],
  2, "A change log tells users what changed for them; this line names the behaviour and the rule.",
  ["An internal change users do not see", "A commit message, not a change for users", "",
   "The version is the entry's heading, not a change"])

q("d4-tag-order", ["LO6"], "day4", 4,
  "When should the release tag be created?",
  ["Before the CI run, so CI can test the tag",
   "On any commit, since tags can be moved later",
   "Before writing the change log, so the log can name the tag",
   "After the commit that sets the version has passed CI"],
  3, "A tag marks the release users get; it belongs on a commit that is known to pass.",
  ["Tags a commit that may still fail", "Moving a published tag breaks users who fetched it",
   "The change log is part of the release commit, before the tag", ""])


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
    path = root / "assessments" / "bank.json"
    data = {"format": "academy-bank", "version": 1, "questions": Q}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    keys = [x["correct"][0] for x in Q if x["type"] == "single"]
    singles = [x for x in Q if x["type"] == "single"]
    lengths = [[len(o) for o in x["options"]] for x in singles]
    longest = sum(1 for x, l in zip(singles, lengths) if l[x["correct"][0]] == max(l))
    shortest = sum(1 for x, l in zip(singles, lengths) if l[x["correct"][0]] == min(l))
    print(f"key longest in {longest}, shortest in {shortest} of {len(singles)} single-answer items")
    print(f"{len(Q)} questions; key positions {[keys.count(i) for i in range(4)]}; tf keys {[x['correct'][0] for x in Q if x['type'] == 'tf']}")


if __name__ == "__main__":
    main()
