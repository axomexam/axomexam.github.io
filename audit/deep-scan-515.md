# Deep scan, batch 515 — profit and loss (50 questions)

Every question was solved from its profit-and-loss formula, then recomputed
independently; the key was never the starting point.

## Blocks

- Q1-Q6 profit and loss percent, CP from SP.
- Q7-Q10 discount, profit percent, CP.
- Q11-Q15 two-article gain/loss, articles bought and sold, successive discounts.
- Q16-Q20 CP less than SP, broken eggs, equal-SP gain and loss, single discount,
  marked price.
- Q21-Q25 article counts, repairs, dozen bananas, discount.
- Q26-Q30 CP from loss, oranges, marked price, loss percent.
- Q31-Q35 target gain, loss, discount with gain, pens, marked price.
- Q36-Q40 target SP, rice, doubled SP, mixture, CP.
- Q41-Q45 loss percent, article counts, target gain, equal-SP loss, apples.
- Q46-Q50 discount, article counts, CP with gain, cycle, sugar.

## Findings

- Keys: **50/50 correct**.
- **Q48** was a year-check false positive: CP Rs 1500 and answer Rs 1680 were both
  read as years. It now uses CP Rs 800 and answer Rs 896.
- No explanation, language or answer-field defect.
- **Positions**: A13 B13 C12 D12 → A13 B13 C13 D11, run 2.

## Final

- Gate: **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **50→50, 100→100**.
- Quotes **51/51**; coverage missing=[] extra=[].
- Independent recomputation **50/50**; blind **50/50** (seed 515).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
