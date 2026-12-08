---
course: "Software Testing, Code Review and Documentation"
code: "FND-PRG-104"
version: "2027.1.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-104/slides/day3.html"
---

# Software Testing, Code Review and Documentation

## Day 3: Isolating and reviewing

Test doubles for files, the clock and the network, then reviews that find real issues

#### [day3#title] Isolating and reviewing

*SDAIA Academy · Software Testing, Code Review and Documentation*

Day 3: Test doubles for files, the clock and the network, then reviews that find real issues

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FND-PRG-104

#### [day3#agenda] Isolating and reviewing

*Today*

- **Session 1 · Test doubles for files and the clock**: A test that touches a real file or reads today's date can fail for reasons that are not defects
- **Session 2 · Test doubles for the network**: Unit tests replace the network with a stub; integration tests talk to a fake of the real service
- **Session 3 · Checklists and small pull requests**: A review checks correctness, tests, readability and security, one small change at a time, and every comment carries a fix
- **Session 4 · Code drafted with an assistant**: Code drafted with an assistant meets the same checklist and needs a reader who can explain every line

#### [day3#review-day2] Which case is missing from the volunteer desk's tests?

*Review of Day 2*

**Question:** Rule S5: a volunteer must be 16 or older on the day of the shift. The tests cover 15, 30 and 70.

- A. 40
- B. 16
- C. 0
- D. The same three cases, parametrised

### Session 1: Test doubles for files and the clock

#### [day3#s1] Test doubles for files and the clock

*Session 1*

- Write file tests in a temporary folder
- Take the clock out of a function by passing the day in
- Name the kinds of test double: stub, fake, mock

#### [day3#outside-world] A test that touches the world outside the code can fail when nothing is wrong

*Why tests fail for no reason*

- **Files.** A file left by the last run, a folder that is not there on the build machine, two runs writing the same path.
- **The clock.** An age, a deadline or "this week" that changes answer on the day the test runs.
- **The network.** A service that is slow, down, rate-limited, or answers with someone else's data.

#### [day3#tmp-path] Each test writes its own small file in its own temporary folder

*Files*

```python
# file: test_stock_file.py
def test_stock_file_with_a_byte_order_mark(tmp_path):
    path = tmp_path / "stock.csv"
    path.write_text("item,count\nbottle,12\n", encoding="utf-8-sig")
    assert read_stock(path) == {"bottle": 12}
```

- `tmp_path` is new for every test and kept out of your project
- The file holds exactly the rows the case needs, so a reader sees the input

#### [day3#clock-as-argument] Take the clock out: pass the day in

*The clock*

- **Hidden clock.**
  ```python
  def can_volunteer(birth):
      return age_on(birth, date.today()) >= 16
  ```
  The answer changes on someone's birthday, with no change of code.
- **Day passed in.**
  ```python
  def can_volunteer(birth, shift_day):
      return age_on(birth, shift_day) >= 16
  ```
  The test chooses the day, and so does the caller.

The rule said "on the day of the shift" all along; the code now says it too.

#### [day3#doubles] A test double stands in for something the test should not depend on

*Test doubles*

- **Stub.** Gives fixed answers. A function that returns one page of stock counts.
- **Fake.** A working, simpler version: an HTTP server on your own computer that follows the real contract.
- **Mock.** Records how it was called, so the test can check the calls. Use sparingly.

#### [day3#monkeypatch] monkeypatch changes a setting for one test and puts it back

*monkeypatch*

```python
# file: test_mailer.py
def test_the_mailer_uses_the_key_from_the_environment(monkeypatch):
    monkeypatch.setenv("KITSTORE_MAIL_KEY", "fprg104_demo_mail")
    assert mail_headers()["X-Key"] == "fprg104_demo_mail"
```

- Environment variables, attributes, dictionary entries: set or removed for one test
- Undone after the test, even when it fails
- The value is invented and plainly a test value: never a real key

#### [day3#check-clock] Which test catches a version that reads today's date?

*Checkpoint*

**Question:** `can_volunteer(birth, shift_day)` should use the shift day. A later edit makes it use `date.today()` again.

- A. A shift next week, for a volunteer who is 30 years old
- B. A test that the answer is a bool
- C. The same test run twice in a row
- D. A shift in 2040, a volunteer born in 2020

#### [day3#lab-3-1] Isolate file, clock and network dependencies (part 1 of 2)

Lab 3.1 · 35 min

Test the file code on files in a temporary folder, and pass the race day to age_category instead of reading the clock

[D3_1_files_and_clock.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_1_files_and_clock.html)

- [ ] Find every place the code touches a file or the clock (5 min)
- [ ] Test read_registrations with and without a byte-order mark (7 min)
- [ ] Test clean_file in a temporary folder, rejected rows included (8 min)
- [ ] Make the race day a required argument and update the callers (8 min)
- [ ] Run the suite and the check (7 min)
- [ ] ✱ Stretch: Write the clock test with monkeypatch instead of an argument, and say which design you would keep

### Session 2: Test doubles for the network

#### [day3#s2] Test doubles for the network

*Session 2*

- Unit-test code that calls a web service with a stub
- Integration-test it against a fake service that keeps the real contract
- Test retries and errors without waiting

#### [day3#network-two-levels] Unit tests replace the network; integration tests talk to a fake of the service

*The network*

- **Unit: a stand-in opener.** No socket at all. Fast, exact, and each answer is chosen by the test, errors included.
- **Integration: a fake service.** Real HTTP on 127.0.0.1. Shows that requests, headers and pages fit together.

> **Never in a test.** The real service: it is slow, it can be down, and it holds real data.

#### [day3#stand-in-opener] A function that takes its opener can be tested without a network

*Passing the network in*

```python
# file: stock.py
def stock_level(item, base_url, opener=urllib.request.urlopen, sleep=time.sleep):
    for attempt in (1, 2):
        try:
            with opener(f"{base_url}/stock/{item}", timeout=5) as answer:
                return json.loads(answer.read())["count"]
        except urllib.error.HTTPError as problem:
            if problem.code == 503 and attempt == 1:
                sleep(1)
                continue
            raise
```

The test passes an opener that returns `io.BytesIO` with the body, or raises the error it wants to see.

#### [day3#fake-contract] A fake is only useful if it keeps the real service's contract

*A fake service*

- Same paths, same JSON shape, same status codes as the contract says
- Can be told to fail: the first answer a 503, or a token it expects
- Counts requests, so a test can check how many were made
- When the real contract changes, the fake changes first, and the tests show what breaks

#### [day3#no-waiting] A stand-in pause turns a one-second retry into no wait at all

*A real run*

```text
# file: terminal
1.00s call     test_stock.py::test_retry_waiting_for_real
2 passed in 1.25s
```

The same retry, tested twice: once with the real `time.sleep`, once with `sleep=pauses.append`. Only the first appears in the slowest durations; the second also checks that the pause was one second.

#### [day3#secrets-in-tests] A token lives in the environment, never in code, tests or logs

*Tokens*

- Code reads it from an environment variable; no default value
- Tests set an invented value with `monkeypatch.setenv`, with a prefix that is plainly a test's
- Nothing prints it: not the code, not a failing test's message

#### [day3#under-a-minute] The whole suite runs on a clean checkout in under a minute

*The suite*

- Fast enough to run before every commit and on every pull request
- No network, no real pauses, no files outside temporary folders

#### [day3#over-mocking] A test that replaces everything tests only its own doubles

*What goes wrong*

> **The trap.** Stub the opener, the JSON reader and the parser, and the test checks that the stubs agree with each other.

> **The remedy.** Replace only the edge (the network, the clock, the pause); run the real code in between, and keep one integration test against the fake.

#### [day3#check-network] Which test shows that a 404 is not retried?

*Checkpoint*

**Question:** `stock_level` must retry a 503 once and raise at once on any other error.

- A. A stub that answers 404; assert the error, one request and no pause
- B. A call to the real stock service, asking for an item that does not exist
- C. A stub that answers 503 twice
- D. A stub that answers 404; assert only that an error is raised

#### [day3#lab-3-2] Isolate file, clock and network dependencies (part 2 of 2)

Lab 3.2 · 35 min

Unit-test fetch_results with a stub, integration-test it against the fake service, and add the R4 retry

[D3_2_network.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_2_network.html)

- [ ] Read section R of the specification (3 min)
- [ ] Write a stub that serves two pages and test R1 and R2 (8 min)
- [ ] Test R3 with the token set by monkeypatch (5 min)
- [ ] Write an integration test against the fake results service (8 min)
- [ ] Test R4, then add the retry with an injected pause (8 min)
- [ ] Run the check (3 min)
- [ ] ✱ Stretch: Test that a second 503 raises ResultsUnavailable after exactly two requests

### Session 3: Checklists and small pull requests

#### [day3#s3] Checklists and small pull requests

*Session 3*

- Review a diff against a checklist
- Write a comment that names the problem, the evidence and a suggested fix
- Spot personal data and secrets in code and fixtures

#### [day3#what-review-checks] A review checks four things, in every change

*Code review*

- **Correctness.** Does it follow the rules, at the edges and with empty or mixed-script input?
- **Tests.** Is there a test for each new behaviour, and can it fail?
- **Readability.** Can the next person tell what each part does and why it is there?
- **Security and personal data.** No secrets, no real people's data, nothing printed that should not be.

#### [day3#small-prs] A small pull request gets a real review; a large one gets a skim

*Small changes*

- One purpose per pull request, described in a few lines
- Small enough to read in one sitting
- If it is not, ask for it to be split: that is a fair review comment

#### [day3#reading-order] Read the description, then the tests, then the code

*How to read*

1. **1 · Description** What it claims to do
2. **2 · Tests** What it proves, and what it would miss
3. **3 · Code** File by file, against the rules

> **Then run it.** Switch to the branch, run the whole suite, and try one case the author did not.

#### [day3#good-comment] A useful comment says where, what is wrong and why, and how to fix it

*Writing comments*

- **Not actionable.** "This looks wrong."
- **Actionable.** `shirts.py:9`, correctness: 100 cm returns M, but rule K1 says L. Suggest `chest_cm < 100`, and a test for 99 and 100.

The author can check every part of the second one without asking you.

#### [day3#data-in-fixtures] Look at the data in a change, not only at the code

*Responsible review*

- Everything in a change stays in the repository's history, data files included
- For each file of test data, ask where it came from and what each value is for
- The checklist's last section is for data: read every file of the change against it

#### [day3#giving-receiving] Review the code, not the person

*Tone*

- **Giving**: evidence first, a question when unsure, say what is good
- **Receiving**: answer every comment, with a change or a reason

- **Instead of.** "You forgot the edge again." Write: "Rule K1 puts 100 in L; the test table has no case at 100."

#### [day3#three-roles] The author does not approve or merge their own change

*Who does what*

- **Author.** Writes the change and answers the comments.
- **Reviewer.** Reads it against the checklist and decides.
- **Merger.** Merges once the reviewer approves; a third person where the team is large enough.

#### [day3#check-comment] Which comment can the author act on without asking?

*Checkpoint*

**Question:** A reviewer of the ticket desk's discount code has found a rounding defect.

- A. "The rounding here seems off to me."
- B. "`discount.py:14`: please check."
- C. "`discount.py:14`: 15% of 39.99 gives 5.99; the ticket rule rounds to 6.00. Suggest `round()` and a test at 39.99."
- D. "You always get rounding wrong."

#### [day3#lab-3-3] Review a peer's and an assistant's pull requests (part 1 of 2)

Lab 3.3 · 35 min

Review the colleague's pull request A against the course checklist for correctness, tests, readability and security, and write comments that each carry a suggested fix

[D3_3_review_colleague.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_3_review_colleague.html)

- [ ] Start the lab and read the pull request description (3 min)
- [ ] Read the diff, file by file (8 min)
- [ ] Run its tests and try one case the author did not (7 min)
- [ ] Write the comments in review/pr-a.md, each with a suggested fix (12 min)
- [ ] Run the check (5 min)
- [ ] ✱ Stretch: Rewrite your sharpest comment so that the author would want to act on it

### Session 4: Code drafted with an assistant

#### [day3#s4] Code drafted with an assistant

*Session 4*

- Review a diff drafted with an assistant against the same checklist
- Check each claim of a generated change against the code and the rules
- Decide to approve, comment or request changes, and say why

#### [day3#same-standard] Code drafted with an assistant meets the same checklist, and has a human author

*Assistant-drafted code*

- The person who opens the pull request owns every line in it
- The reviewer reviews the change, not the tool
- Someone must be able to explain each line; if no one can, it does not merge

#### [day3#typical-failures] A draft nobody read line by line needs the whole checklist, every time

*How to read it*

- Generated code is fluent: it looks finished before anyone has checked it
- So skip no heading of the checklist because the code reads well
- Trace one input through each changed function: a good one, an edge, and a failure

- **The kit store.** A draft of `stock_level` reads cleanly. Tracing a 404 for an unknown item through it is what shows whether the caller sees the error.

#### [day3#claims-vs-code] Check each claim of the description against the code

*Fluent descriptions*

- "More robust": against which failure, and what happens then?
- "Tested": which test fails if the change is wrong?
- "Works out of the box": by assuming what?

- **A habit.** List the claims first. Tick each one only when you have seen the line that makes it true.

#### [day3#whole-suite] Run the whole suite on the branch, not only the new tests

*Run it*

- A change can pass its own tests and break the ones already there
- On Day 4, CI does this on every pull request

#### [day3#decision] End every review with a decision and its reason

*Deciding*

- **Approve.** Ready to merge; small remarks only.
- **Comment.** Questions to answer before you decide.
- **Request changes.** Must not merge as it is; say which comment decides it.

#### [day3#check-assistant] What should the reviewer do?

*Checkpoint*

**Question:** An assistant-drafted change to the kit store's `stock_level` has a clear description and one new test, which passes. Two older tests fail on the branch.

- A. Approve, since the new test passes
- B. Reject it because an assistant wrote it
- C. Approve once the two older tests are deleted, since they no longer fit the change
- D. Request changes, citing the two failing tests and the rules they check

#### [day3#lab-3-4] Review a peer's and an assistant's pull requests (part 2 of 2)

Lab 3.4 · 35 min

Review pull request B, drafted with an assistant, against the same checklist: correctness, tests, readability and security

[D3_4_review_assistant.html](https://sdaiaacademy.github.io/fnd-prg-104/labs/D3_4_review_assistant.html)

- [ ] Start the lab and read the pull request description (3 min)
- [ ] Read the diff and ask what each line is for (8 min)
- [ ] Run its tests and read them as a reviewer (6 min)
- [ ] Write the comments in review/pr-b.md, each with a suggested fix (12 min)
- [ ] Run the check (6 min)
- [ ] ✱ Stretch: Decide to approve, comment or request changes, and write the paragraph a merger reads first

#### [day3#exposed] A secret that reached a commit is exposed, even if the branch is deleted

*After the review*

- Have it replaced by its owner; removing it from the code is not enough
- Then remove it from the code, and ask whether the history needs cleaning

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Replace only the edges.** Pass the day, the opener and the pause in; run the real code in between.
- **Comments carry evidence and a fix.** Where, what is wrong and why, and what to do.
- **One standard for all code.** Drafted by a colleague or with an assistant, it meets the same checklist.

#### [day3#next] Day 4: documenting, packaging and CI

*Next*

Before then (about 30 minutes): follow the README of a Python library you have not used, and note where you got stuck. Bring the note.
