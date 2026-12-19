# Deep scan, batch 513 — pipes and cisterns (42 questions)

Every question was solved from its rate formula, then recomputed independently;
the key was never the starting point.

## Blocks

- Q1-Q3 fraction filled in Y hours.
- Q4-Q6 two filling pipes together.
- Q7-Q12 fill and leak, including three pipes and the zero net rate.
- Q13-Q17 missing pipe, and a full tank emptied by a faster pipe.
- Q18-Q21 fill plus leak with three pipes.
- Q22-Q24 capacity and rate, litres per hour.
- Q25-Q27 leak from the extra time taken.
- Q28-Q30 half-full, alternate hours.
- Q31-Q33 efficiency and time ratios.
- Q34-Q36 one pipe closed after some hours.
- Q37-Q39 fractional rates.
- Q40-Q42 leak plus filling pipe from empty.

## Findings

- Keys: **41/42 correct**; **Q4 was wrong** (3 hours keyed, 4 hours correct).
- **Seven leaks** (Q7, Q19, Q20, Q28, Q40, Q41, Q42) where the answer equalled the
  leak or empty time printed in the stem; all seven stems were rebuilt.
- **Format**: the file was re-serialised in the canonical indent-2 form.
- **Positions**: A11 B11 C10 D10 → A11 B12 C10 D9, run 2.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **50/50**; coverage missing=[] extra=[].
- Independent recomputation **42/42**; blind **42/42** (seed 513).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
