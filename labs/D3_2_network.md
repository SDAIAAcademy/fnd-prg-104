---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
lab: "3.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_2_network.html"
---

# Lab 3.2 · Isolate file, clock and network dependencies (part 2 of 2)

Unit-test fetch_results with a stub, integration-test it against the fake service, and add the R4 retry

Day 3 · Session 2: Test doubles for the network

### Goal

Tests of `fetch_results` that never touch the real results service: unit tests with a stand-in for the network, integration tests against the fake service on your own computer, and the retry of rule R4 added with a pause that tests can replace.

## What you need

- The lab's folder: the library after Lab 3.1, and the fake service in `tests/fakes/vendor_t.py`
- AI policy: **off** for the stub and your first test; **tutor** afterwards

### Read section R of the specification 3 min

```bash
# file: terminal
uv run labs/kit/lab.py start 3.2       # in the course folder
cd ../regtidy-labs/3.2/regtidy
```

Rules R1 to R5 are at the top of `src/regtidy/results.py`. `fetch_results` takes an `opener`: the function that makes the request.

### Write a stub that serves two pages and test R1 and R2 8 min

In `tests/test_results.py`, a small class whose instances are called like `urlopen(request, timeout)`: each call takes the next answer from a list and records the request. Answer with a file-like object (`io.BytesIO`) holding the JSON of a page. Assert the results and the two URLs requested.

### Test R3 with the token set by monkeypatch 5 min

Set `REGTIDY_RESULTS_TOKEN` with `monkeypatch.setenv` to a value that starts `fprg104_demo_`, and read the header from the recorded request. A second test removes it with `monkeypatch.delenv`. Never put a real token in a test.

### Write an integration test against the fake results service 8 min

```python
# file: tests/test_results.py
from tests.fakes.vendor_t import serve

with serve(page_size=10) as service:
    results = fetch_results("EV-26B", service.base_url)
```

The fake runs on 127.0.0.1 for the length of the block. How many results and requests do you expect? Work it out from the data file, not from a run.

### Test R4, then add the retry with an injected pause 8 min

A stub that raises `urllib.error.HTTPError` with code 503 once, then answers. The test fails: R4 is not written yet. Add the retry to `_get_page`, and give `fetch_results` a `sleep` argument (default `time.sleep`) so your test passes a stand-in that records the pause instead of waiting. Then a second 503, and a 404.

### Run the check 3 min

```bash
# file: terminal
uv run labs/kit/lab.py check 3.2       # in the course folder
```

### ✱ Stretch

Test that a second 503 raises `ResultsUnavailable` after exactly two requests, with the fake service (`serve(fail_first=2)`) and its `requests` counter.

## Check yourself

1. Which of your tests would still pass if the real service changed its page format, and which would not?
2. How long would the suite take if the retry slept for real? How long does it take now?
3. What is the difference between your stub and the fake service, and when do you need each?
