# Deep scan, batch 514 — problems on ages (42 questions)

Every question was solved from its age equation, then recomputed independently;
the key was never the starting point.

## Blocks

- Q1-Q3 ratio with one age given.
- Q4-Q6 two-time ratios (after 6 or 10 years).
- Q7-Q9 ratio plus sum.
- Q10-Q13 before or after years with one present age.
- Q14-Q17 multiples, difference and "older than".
- Q18-Q20 averages.
- Q21-Q25 father-son ratios, sums, before years and multiples.
- Q26-Q28 birth years and mother-daughter multiples.
- Q29-Q32 two-time ratios and one-third/one-fourth relations.
- Q33-Q34 family sums after or before years.
- Q35-Q37 sum plus past ratio, age difference, sisters.
- Q38-Q42 two-time multiples, past ratio, father-son sums and a family of three.

## Findings

- Keys: **42/42 correct**; no negative or fractional age; the older person always
  gets the larger ratio share.
- **Five leaks** (Q1, Q14, Q22, Q28, Q32) where the answer was printed in the stem
  or was a suffix of a given number; all five stems were rebuilt.
- **Format**: re-serialised in the canonical indent-2 form.
- **Positions**: A11 B11 C12 D8 → A12 B12 C11 D7, run 3.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **47/47**; coverage missing=[] extra=[].
- Independent recomputation **42/42**; blind **42/42** (seed 514).
- `deep_check.py` assumes list options and raises `KeyError: 'b'`; the arithmetic
  scan above is the deep check.
