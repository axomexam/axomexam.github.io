# Deep scan, batch 520 — surds and indices (86 questions)

Every expression was evaluated numerically and the keyed option was compared to
the value of the stem. The key was never the starting point.

## Blocks

- Q1-Q10 multiplication of surds.
- Q11-Q18 division of surds.
- Q19-Q28 rationalising the denominator.
- Q29-Q38 product law of indices.
- Q39-Q48 power of a power.
- Q49-Q58 quotient law of indices.
- Q59-Q64 cube roots.
- Q65-Q74 simplifying √N to a√b.
- Q75-Q80 comparing surds by squaring.
- Q81-Q86 difference of squares.

## Findings

- **8 wrong keys**: Q66, Q67, Q68, Q70, Q71, Q72, Q73, Q74.
- **1 wrong figure**: Q62 (16^(1/3) answered as 3); now 216^(1/3) = 6.
- **2 wrong explanations**: Q65 and Q69.
- **5 duplicated cube-root workings**: Q59-Q61, Q63-Q64.
- **6 AS option sets** left in English: Q75-Q80.
- **Positions**: A75 B3 C6 D2, run 58 → A22 B22 C21 D21, run 1.

## Final

- Gate: **PASS 86/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **86→86, 172→172**.
- Quotes **108/108**; coverage missing=[] extra=[].
- Numeric recomputation **86/86**, keyed value unique; blind **86/86** (seed 520).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the numeric
  scan above is the deep check.
