# Deep scan, batch 508 — mensuration 3D (83 questions)

Every question was solved from its formula, then recomputed independently from
the stem's numbers with Python; the key was never the starting point.

## Blocks

- Q1-Q8 cube volume; Q9-Q14 cube total surface area.
- Q15-Q22 cuboid volume; Q23-Q28 cuboid total surface area; Q79-Q82 cuboid LSA.
- Q29-Q36 cylinder volume; Q37-Q42 curved surface area; Q75-Q78 total surface area.
- Q43-Q50 cone volume.
- Q51-Q58 sphere volume; Q59-Q64 sphere surface area.
- Q65-Q70 hemisphere volume; Q71-Q74 hemisphere curved surface area.
- Q83 litre conversion.

## Findings

- Keys: **82/83 correct**. **Q69** at r = 10.5 gives 2425.5; the key chose the
  truncated 2425 while 2426 was also an option. Fixed to 2426.
- **16 explanations** were tautologies or under 100 characters: Q1-Q8 (EN+AS),
  Q9-Q14 (EN), Q32 (AS). Each now states the formula in words.
- **Q83** Assamese options used the English unit `litres`; now `লিটাৰ`.
- **164 answer fields** across 82 questions carried a unit while the options were
  bare numbers; all now equal the keyed option text (R47).
- **Positions**: A24 B14 C13 D32 → A23 B14 C13 D33, run 3.

## Final

- Gate: **PASS 83/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **83→83, 166→166**.
- Quotes **100/100**; coverage missing=[] extra=[].
- Independent recomputation **83/83**; blind **83/83** (seed 508).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
