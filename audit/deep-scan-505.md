# Deep scan, batch 505 — geometry (63 questions)

Every question was solved from its stem; the key was never the starting point.

## Blocks

- Q1-Q10 triangle angle sum (180°).
- Q11-Q16 exterior angle = sum of the two interior opposite angles.
- Q17-Q22 parallel lines and a transversal; same-side interior angles are supplementary.
- Q23-Q30 angle at the centre = 2 × angle at the circumference.
- Q31-Q36 cyclic quadrilateral; opposite angles are supplementary.
- Q37-Q44 Pythagoras (3-4-5, 6-8-10, 5-12-13, 9-12-15, 8-15-17, 7-24-25, 12-16-20, 15-20-25).
- Q45-Q50 regular-polygon interior angle (n−2)×180/n.
- Q51-Q56 isosceles base angles; Q57 equilateral; Q58 triangle inequality.
- Q59 straight-line 3x + 6x; Q60 complement; Q61 supplement; Q62 quadrilateral 360°; Q63 vertically opposite.

## Findings

- Keys: **63/63 correct**. No second-true option.
- **6 stems printed their answer** as one of the given angles: Q2, Q5, Q7, Q8,
  Q36, Q53. Each was rebuilt with new data (see the batch report).
- **Q58** Assamese options were untranslated English strings; translated.
- **Q60/Q61** Assamese explanations were 89/96 characters; rewritten over 100.
- **115 answer fields** carried a unit while the options were bare numbers; all
  now equal the keyed option text (R47).
- **Positions**: already balanced; Q36 moved A→B with its content fix, giving
  A16 B18 C16 D13, run 5.

## Final

- Gate: **PASS 63/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **63→63, 126→126**.
- Quotes **72/72**; coverage missing=[] extra=[].
- Blind **63/63** (seed 505; sample 25/25).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
