# Batch 558 — `data/content/reasoning/shape-construction-grouping.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **31** |
| — answer / options / question text fixed | 0 |
| — source figures rebuilt | 15 |
| — explanation rewritten | 16 |
| Questions already correct (no change) | 19 |
| Questions removed | **0** |

## Explanations rewritten

16 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which of the following figures can be formed by joi… | When the two semicircles are joined along their straight edges they form a complete circle. | Each piece is a semicircle with a straight diameter edge. Joining the two pieces along those straight edges brings the two curved… |
| 1 | Which of the following figures can be formed by joi… | Two quarter-circle pieces joined along their straight radii form a semicircle. | Each piece is a quarter circle bounded by two radii and one arc. Placing the two pieces so that a radius of one meets a radius of… |
| 4 | Which of the following figures can be formed by joi… | Two identical equilateral triangles joined along one of their sides form a rhombus. | Each piece is an equilateral triangle, so all three of its sides are equal. Joining two of them along one common side leaves the … |
| 5 | Which of the following figures can be formed by joi… | Two identical trapezoidal pieces joined along their longest side form a hexagon. | Each piece is a trapezium with one long parallel side. Joining the two pieces along their long sides puts the four sloping sides … |
| 7 | Which of the following figures can be formed by joi… | Arranging the four small squares in two rows of two forms one large square. | The four pieces are equal squares. Placing two squares in each of two rows makes a two-by-two block whose outer boundary is a lar… |
| 8 | Which of the following figures can be formed by joi… | When the two semicircles are joined along their straight edges they form a complete circle. | Each piece is a semicircle with a straight diameter edge. Joining the two pieces along those straight edges brings the two curved… |
| 9 | Which of the following figures can be formed by joi… | Two quarter-circle pieces joined along their straight radii form a semicircle. | Each piece is a quarter circle bounded by two radii and one arc. Placing the two pieces so that a radius of one meets a radius of… |
| 12 | Which of the following figures can be formed by joi… | Two identical equilateral triangles joined along one of their sides form a rhombus. | Each piece is an equilateral triangle, so all three of its sides are equal. Joining two of them along one common side leaves the … |
| 13 | Which of the following figures can be formed by joi… | Two identical trapezoidal pieces joined along their longest side form a hexagon. | Each piece is a trapezium with one long parallel side. Joining the two pieces along their long sides puts the four sloping sides … |
| 15 | Which of the following figures can be formed by joi… | Arranging the four small squares in two rows of two forms one large square. | The four pieces are equal squares. Placing two squares in each of two rows makes a two-by-two block whose outer boundary is a lar… |
| 16 | Which of the following figures can be formed by joi… | When the two semicircles are joined along their straight edges they form a complete circle. | Each piece is a semicircle with a straight diameter edge. Joining the two pieces along those straight edges brings the two curved… |
| 17 | Which of the following figures can be formed by joi… | Two quarter-circle pieces joined along their straight radii form a semicircle. | Each piece is a quarter circle bounded by two radii and one arc. Placing the two pieces so that a radius of one meets a radius of… |
| 20 | Which of the following figures can be formed by joi… | Two identical equilateral triangles joined along one of their sides form a rhombus. | Each piece is an equilateral triangle, so all three of its sides are equal. Joining two of them along one common side leaves the … |
| 21 | Which of the following figures can be formed by joi… | Two identical trapezoidal pieces joined along their longest side form a hexagon. | Each piece is a trapezium with one long parallel side. Joining the two pieces along their long sides puts the four sloping sides … |
| 23 | Which of the following figures can be formed by joi… | Arranging the four small squares in two rows of two forms one large square. | The four pieces are equal squares. Placing two squares in each of two rows makes a two-by-two block whose outer boundary is a lar… |
| 24 | Which of the following figures can be formed by joi… | When the two semicircles are joined along their straight edges they form a complete circle. | Each piece is a semicircle with a straight diameter edge. Joining the two pieces along those straight edges brings the two curved… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/shape-construction-grouping.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 558)

**0 wrong keys.** The 25 construction joins were checked by identifying the keyed option's shape from
its SVG (circle, arc path, rect proportions, polygon vertex count) and confirming it is the only option
of that shape. Q4's parallelogram distractor has sides 48 and 33, so it is not the rhombus formed by
two equilateral triangles.

The 25 grouping questions were parsed into nine shape signatures (circle radius, rect dimensions,
polygon points). A grouping is valid only when every triple has one signature and the three triples
have three different signatures. Fifteen sources failed this:

| Q | Defect |
|---|---|
| 25 | 9 figures but only 2 classes (6 triangles, 3 hexagons) |
| 26 | 9 figures but 4 classes (two rectangle orientations, square, star) |
| 29,30,31,32,34,37,38,40,44,45,46,48,49 | 12 figures, so the nine-figure options could not be read off the source |

All fifteen sources were rebuilt from the keyed triples: the three positions of one triple get one
shape, the next triple another, and the third triple a third shape. Re-checking confirms the keyed
partition is valid and every distractor mixes shapes. Sixteen construction explanations were below the
100-character gate and were rewritten in EN and AS with the joining rule and the keyed letter.

### Checks

`audit_file.py --check` **PASS 50/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 50→50, 200→200;
`verified_coverage.py` PASS; `verify_quotes.py` 65/65 OK. Positions A19 B11 C13 D7, run 4, already
inside R16. Source: https://en.wikipedia.org/wiki/Shape — quote: "a shape is a graphical representation
of an object's form or its external boundary, outline, or external surface".
