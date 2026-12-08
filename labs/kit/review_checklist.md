# The course's review checklist

Use it on every pull request, whoever or whatever wrote the code. Read the description first, then
the tests, then the code, file by file.

## Correctness

- Does the change do what its description says, and only that?
- Does it follow the specification's rules? Name the rule when it does not.
- What happens with empty, missing and mixed-script input, and at each boundary?
- Are errors raised where the rules ask, with a message that says what was wrong, and never
  swallowed?

## Tests

- Is there a test for each new behaviour, and does each fail without the change?
- Are expected values worked out from the rules, not copied from a run of the code?
- Are files, the clock and the network kept out of unit tests (temporary folders, passed-in days,
  stubs or the fake service)?
- Is every fixture small, synthetic and free of secrets and personal data?

## Readability

- Can you say what each function does from its name and docstring?
- Are there magic numbers, unused parameters, dead code, or settings nobody asked for?
- Is the change small enough to review in one sitting? If not, ask for it to be split.

## Security and personal data

- Is any key, token or password written in the code, a fixture or a log?
- Is any real person's data, or a copy of a real export, in the repository?
- Does any log or error message print a secret or personal data?

## Writing a comment

One comment per issue: where (file and line), what is wrong and why (the rule, the input, the
evidence), and a suggested fix. Ask questions when you are unsure; say what is good, too. Review
the code, not its author.

In the labs, comments go in a table:

| Where | Category | Issue | Suggested fix |
|---|---|---|---|
| src/regtidy/example.py:12 | correctness | ... | ... |
