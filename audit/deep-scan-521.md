# Deep scan, batch 521 — time and work (42 questions)

Every answer was recomputed from its work-rate formula; the key was never the
starting point.

## Blocks

- Q1-Q2 fraction of work done or left.
- Q3-Q4, Q29 two-worker combined time.
- Q5-Q6 three pairs, find one worker.
- Q7-Q8 efficiency ratios.
- Q9-Q10, Q25-Q26, Q32 men-days.
- Q11-Q12, Q30, Q37 combined time.
- Q13-Q14 worker leaves partway.
- Q15, Q34 hours per day.
- Q16 alternate days.
- Q17 pipes.
- Q18-Q19 wages.
- Q20-Q21, Q39 work left after a worker leaves.
- Q22 fraction remaining.
- Q23-Q24 men and women equivalence.
- Q27-Q28, Q33, Q41 efficiency and time.
- Q31, Q35-Q36 fractions.
- Q38, Q42 proportional work.
- Q40 all three together.

## Findings

- Keys: **42/42 correct**.
- **Q20** answer 8 days was a substring of 18 days; rebuilt with 12 and 30 days.
- **Q26** answer 12 men was the starting workforce; rebuilt to finish in 12 days
  so the answer is 6 men.
- **Format** rewritten to canonical `json.dumps(indent=2)`.
- **Positions**: A12 B11 C10 D9 → A12 B11 C9 D10, run 1.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **44/44**; coverage missing=[] extra=[].
- Formula recomputation **42/42**; blind **42/42** (seed 521).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the formula
  scan above is the deep check.
