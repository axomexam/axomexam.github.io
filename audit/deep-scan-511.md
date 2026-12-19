# Deep scan, batch 511 — partnership (42 questions)

Every question was solved from capital × time, then recomputed independently
from the stem's numbers; the key was never the starting point.

## Blocks

- Q1-Q6 simple two- and three-partner shares.
- Q7-Q15 capital × time, joining, leaving and withdrawal.
- Q16-Q19 missing total, missing capital and missing period.
- Q20-Q23 working and sleeping partners.
- Q24-Q34 ratio from profit, missing capital, equal-capital periods.
- Q35-Q36 loss sharing.
- Q37-Q40 joining after a delay and equal-profit periods.
- Q41-Q42 difference of shares and missing share.

## Findings

- Keys: **42/42 correct**.
- **Q6** printed Rs 3000 inside Rs 30000; C now invests Rs 36000 and profit is
  Rs 16500.
- **Q12** printed the answer Rs 12000 as A's capital; ratio changed to 3 : 1 and
  the answer is Rs 8000.
- No explanation, language or answer-field defect.
- **Positions**: A11 B11 C10 D10 → A11 B12 C10 D9, run 1.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **44/44**; coverage missing=[] extra=[].
- Independent recomputation **42/42**; blind **42/42** (seed 511).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
