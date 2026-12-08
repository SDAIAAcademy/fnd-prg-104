# Pull request A: Add dedupe for repeated registrations

Branch `pr-a` into `main`. Author: Participant B (a colleague on the registration desk team).

## What

Some runners sign up twice for the same race, so they get two bibs. This adds
`dedupe_registrations(rows)` to `records.py`, which keeps the first registration of each runner in
each race and drops the repeats.

## Tests

`tests/test_dedupe.py`, two tests. All tests pass. I used a sample of last season's export so the
test sees realistic rows.

## How to read it

    git log --oneline main..pr-a
    git diff main...pr-a
    git switch pr-a        # to run the tests on the branch; git switch main to come back
