# Defects found by the cases

| Failing test | Input | Expected by the rule | Got | Rule |
|---|---|---|---|---|
| test_thirty_first_of_december_is_accepted | 31/12/1990 | 1990-12-31 | ValueError "no such day" | D3 |
| test_key_unifies_alef_with_madda | آبرونيز قرطيز and ابرونيز قرطيز | the same key | two keys: the alef with madda stays | N6 |

Causes: the table of month lengths gives December 30 days, so a real date is refused; the key's
letter table maps the alef with a hamza above and below but not the alef with a madda. 31 April is
refused, as the rule asks: the boundary on that side is right.
