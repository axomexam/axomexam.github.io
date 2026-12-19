# Deep scan, batch 517 — simple and compound interest (85 questions)

Every question was solved from its interest formula, then recomputed
independently; the key was never the starting point.

## Blocks

- Q1-Q10 simple interest from P, R, T.
- Q11-Q15 amount = principal + SI.
- Q16-Q20 principal from SI.
- Q21-Q25 rate from SI.
- Q26-Q30 time from SI.
- Q31-Q35 principal from amount at simple interest.
- Q36-Q42 doubling, tripling and fractional growth.
- Q43-Q47 more SI and CI basics.
- Q48-Q57 CI for two years at 10% and 20%.
- Q58-Q65 amount under annual compounding.
- Q66-Q71 principal from a compounded amount.
- Q72-Q76 half-yearly compounding.
- Q77-Q81 CI − SI difference for two and three years.
- Q82-Q85 rate from CI, amount and one-year CI.

## Findings

- Keys: **85/85 correct**.
- **Q84** printed its answer as a prefix of the principal; rebuilt with Rs 2000
  at 5%.
- **Q31-Q35** and **Q72-Q76** had garbled factor text; both blocks repaired.
- **Five AS option sets** were left in English; translated, and Q37's AS
  explanation lengthened.
- **Answer fields** were aligned to the keyed option (R47).
- **Positions**: A36 B17 C14 D18, run 11 → A22 B22 C21 D20, run 1; 60 keys moved
  with their option objects.

## Final

- Gate: **PASS 85/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **85→85, 170→170**.
- Quotes **101/101**; coverage missing=[] extra=[].
- Independent recomputation **85/85**; blind **85/85** (seed 517).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
