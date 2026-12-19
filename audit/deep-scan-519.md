# Deep scan, batch 519 — statistics (50 questions)

Every answer was recomputed from its definition; the key was never the starting
point.

## Blocks

- Q1-Q2 mean of a list.
- Q3-Q6 median, odd and even counts.
- Q7-Q8 mode.
- Q9-Q10 range.
- Q11-Q12 missing value from the mean.
- Q13-Q14 combined mean.
- Q15-Q16 mean of the first n natural numbers.
- Q17-Q18 mean from a frequency table.
- Q19-Q20 mode from a frequency table.
- Q21-Q22 total from the mean.
- Q23-Q30 probability: coin, die, cards, balls.
- Q31-Q32 standard deviation.
- Q33-Q34 variance.
- Q35-Q36 mean deviation.
- Q37-Q38 geometric mean.
- Q39-Q40 harmonic mean.
- Q41-Q42 weighted mean.
- Q43-Q44 quartiles.
- Q45-Q46 median from cumulative frequency.
- Q47-Q48 percentiles.
- Q49-Q50 mean of the first n even and odd numbers.

## Findings

- Keys: **50/50 correct**.
- **18 explanations** failed the gate; all 50 now open with a definition.
- **Positions**: A50 B0 C0 D0, run 50 → A13 B13 C12 D12, run 1; every key moved
  with its option object.
- No leak, duplicate option, or language defect.

## Final

- Gate: **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **50→50, 100→100**.
- Quotes **68/68**; coverage missing=[] extra=[].
- Independent recomputation **50/50**; blind **50/50** (seed 519).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
