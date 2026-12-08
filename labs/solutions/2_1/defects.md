# Defects found by the cases

| Failing test | Input | Expected by the rule | Got | Rule |
|---|---|---|---|---|
| test_forty_is_m40 | born 1986-11-20, race day 2026-11-20 (age 40) | M40 | O | A3 |

Cause: `age_category` tests `age > 40` for M40, so a runner who is exactly 40 on race day falls
through to O. Every other partition and boundary passed.
