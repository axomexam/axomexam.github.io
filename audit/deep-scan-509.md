# Deep scan, batch 509 — mixture and alligation (42 questions)

Every question was solved from its formula, then recomputed independently with
Python `Fraction` values from the stem's numbers.

## Blocks

- Q1-Q4, Q33, Q34, Q37, Q38: alligation ratio from two prices/values and a mean.
- Q5-Q8: mean price from a given ratio.
- Q9-Q12, Q15, Q16, Q41, Q42: add water or milk to reach a new ratio.
- Q13, Q14, Q39, Q40: percentage dilution.
- Q17-Q20: replacement with water.
- Q21, Q22, Q24, Q35: equal quantities of two mixtures.
- Q23: weighted mixture in ratio 2 : 1.
- Q25-Q28: profit alligation.
- Q29-Q32: share of a total quantity.
- Q36: adding copper to a gold-copper alloy.

## Findings

- Keys: **42/42 correct**.
- **Q15** printed 4 litres inside "24 litres"; total changed to 30, answer 5.
- **Q41** printed 5 litres inside "45 litres"; total changed to 54, answer 6.
- No explanation or language defect; no answer-field mismatch.
- **Positions**: A11 B11 C10 D10 → A10 B10 C11 D11, run 2.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **44/44**; coverage missing=[] extra=[].
- Independent recomputation **42/42**; blind **42/42** (seed 509).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
