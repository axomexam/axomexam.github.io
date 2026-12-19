# Deep scan, batch 504 — data interpretation (56 questions)

Nine self-contained data sets. Every question was solved from its set; the key
was never the starting point.

## Sets

- Q1-Q10 shop sales (June/July): totals, differences, ratios, average, percentage.
- Q11-Q20 family budget: central angles, ratios, percentages, totals.
- Q21-Q29 player runs: totals, averages, differences, ratios.
- Q30-Q35 temperatures: ratios, range, average, rise and fall.
- Q36-Q44 villages: population and literacy totals, rates, ratios.
- Q45-Q51 class pass rates: counts, ratios, percentages.
- Q52 marks average; Q53-Q54 profit total and increase; Q55-Q56 car sales total and average.

## Findings

- Keys: **56/56 correct**. No second-true option.
- **10 stems printed their answer**: Q18, Q19, Q21, Q22, Q23, Q28, Q30, Q32,
  Q45, Q56. Q18/Q19/Q30/Q32 were caught by crosscheck; Q21/Q22/Q23/Q28/Q45/Q56
  are short answers that crosscheck skips. All ten were rebuilt as numeric
  questions (see the batch report for the arithmetic).
- **Q24** had the wrong explanation (difference text on a ratio question); fixed
  to 90:80 = 9:8.
- **14 explanations** were tautologies or too short: Q13, Q25, Q26, Q27, Q29,
  Q34, Q36, Q37, Q38, Q46, Q52, Q53, Q55 (Q24 above).
- **Positions**: A56 → A14 B14 C14 D14 (42 swaps, run 1).

## Final

- Gate: **PASS 56/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **56→56, 112→112**.
- Quotes **80/80**; coverage missing=[] extra=[].
- Blind **56/56** (seed 504; sample 25/25).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
