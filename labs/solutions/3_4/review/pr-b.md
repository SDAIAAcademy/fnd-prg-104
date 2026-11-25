# Review of pull request B

Reviewer: Participant A. Author: Participant C, who drafted the change with an assistant and
remains its author: the comments go to Participant C, not to the tool. Whoever merges is a third
person (the desk lead); neither the author nor the assistant approves the change.

One row per issue. Where is a file and line on the branch, such as src/regtidy/results.py:30.
Category is one of: correctness, tests, readability, security and personal data.

| Where | Category | Issue | Suggested fix |
|---|---|---|---|
| src/regtidy/results.py:27 | security and personal data | A token is written in the code and sent whenever the variable is not set. Rule R3 says the token is never written into code; anything in the repository is readable by everyone with access, and stays in its history. | Remove DEFAULT_TOKEN; send the header only when REGTIDY_RESULTS_TOKEN is set, as before. Treat the value as exposed and have it replaced. |
| src/regtidy/results.py:38 | security and personal data | The token is printed on every request, so it lands in the nightly job's logs (R3: never in logs). | Delete the print; if a log line is needed, log that a token is set, not its value. |
| src/regtidy/results.py:48 | correctness | except Exception retries every error, including 404 and errors in our own code, three times; rule R4 retries a 503 once only. | Catch urllib.error.HTTPError, retry once when the code is 503, raise ResultsUnavailable otherwise. |
| src/regtidy/results.py:51 | correctness | After the retries an empty page is returned, so a service outage reads as a race with no results and the pipeline writes an empty table without an error (R4: raise ResultsUnavailable). On the branch, five tests of the suite fail because of this. | Raise ResultsUnavailable with the status code and the URL. |
| src/regtidy/results.py:43 | readability | retries and cache_dir are settings nobody asked for; cache_dir is never used. | Remove both; add them in their own pull request when a rule asks for them. |
| src/regtidy/results.py:28 | readability | A pause of 2500 ms contradicts R4 (one second), and the comment claims a requirement of Vendor T that is not in the specification. | Use sleep(1) as R4 says, or ask the organiser to change the rule first. |
| tests/test_results_resilience.py:10 | tests | The test asserts the behaviour the rules forbid (an outage gives []), so it would fail on a correct implementation. | Replace it with tests of R4: one 503 retried after one second, a second 503 raises, a 404 is not retried. |

What is good about the change: it is small, it keeps the stand-in sleep so tests need not wait,
and the description lists each change, which made every claim quick to check against the code.

Decision (approve, or request changes): request changes.
