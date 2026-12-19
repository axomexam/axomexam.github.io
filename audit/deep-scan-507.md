# Deep scan, batch 507 — mensuration 2D (93 questions)

Every question was solved from its formula; the key was never the starting point.

## Blocks

- Q1-Q8 rectangle area; Q9-Q16 rectangle perimeter.
- Q17-Q24 square area; Q25-Q30 square perimeter; Q31-Q34 side from area.
- Q35-Q42 circle area; Q43-Q48 circumference.
- Q49-Q56 triangle area; Q57-Q60 equilateral triangle; Q61-Q66 parallelogram.
- Q67-Q72 trapezium; Q73-Q78 rhombus; Q79-Q84 sector; Q85-Q87 semicircle.
- Q88-Q93 circular ring.

## Findings

- Keys: **93/93 correct**. No second-true option.
- **24 explanations** were tautologies or under 100 characters: Q17-Q24 (EN+AS),
  Q25-Q30 (AS), Q31-Q34 (EN+AS), Q43-Q48 (AS). Each now states the formula in
  words and then the calculation.
- **Q57-Q60** Assamese options used the English unit `cm²`; now `ছেমি²`.
- **178 answer fields** across 89 questions carried a unit while the options were
  bare numbers; all now equal the keyed option text (R47).
- **Positions**: already balanced at A23 B18 C27 D25, run 4.

## Final

- Gate: **PASS 93/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **93→93, 186→186**.
- Quotes **121/121**; coverage missing=[] extra=[].
- Blind **93/93** (seed 507; option-shuffle uniqueness 93/93).
- `deep_check.py` assumes list options and raises `KeyError: 'c'`; the arithmetic
  scan above is the deep check.
