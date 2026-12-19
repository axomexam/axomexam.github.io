# Deep scan, batch 512 — percentage (50 questions)

Every question was solved from its formula, then recomputed independently; the
key was never the starting point.

## Blocks

- Q1-Q3 direct percentage and what percent; Q4-Q6 increase, part/whole, fraction.
- Q7-Q12 original value, small percentages, salary, increase and decrease.
- Q13-Q20 mixed fractions, marks, price change, original value.
- Q21-Q25 more/less comparison, maximum marks, successive percentages,
  consumption, 120%.
- Q26-Q32 girls, fraction to percent, ratio from percentages, original value,
  rounding, savings, successive percentages.
- Q33-Q38 population, 40% less, election margin, discount, unit conversion,
  depreciation.
- Q39-Q44 reverse comparison, fraction, consumption, small percentage, total
  marks, boys/girls.
- Q45-Q50 percentage change, difference of percentages, fraction, compound
  growth, mixture, 20% less.

## Findings

- Keys: **50/50 correct**.
- **46 explanations** failed the gate; all 50 were rewritten with a concept
  sentence, the full calculation and a conclusion.
- **6 answer fields** across Q9, Q20 and Q28 did not match the option text; fixed
  (R47).
- **Positions**: A13 B13 C12 D12, run 1.

## Final

- Gate: **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **50→50, 100→100**.
- Quotes **103/103**; coverage missing=[] extra=[].
- Independent recomputation **50/50**; blind **50/50** (seed 512).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
