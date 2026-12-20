# Deep scan — batch 558, `data/content/reasoning/shape-construction-grouping.json`

50 questions: 25 shape-construction joins and 25 grouping-of-nine questions. **0 wrong keys.**
The defects were 15 grouping sources that did not contain nine figures in three classes, and 16
explanations below the length gate.

| Q | Type | Key | Verdict |
|---|---|---|---|
| 0 | shape_construction | A | explanation lengthened |
| 1 | shape_construction | B | explanation lengthened |
| 2 | shape_construction | D | ok |
| 3 | shape_construction | C | ok |
| 4 | shape_construction | C | explanation lengthened |
| 5 | shape_construction | C | explanation lengthened |
| 6 | shape_construction | D | ok |
| 7 | shape_construction | B | explanation lengthened |
| 8 | shape_construction | C | explanation lengthened |
| 9 | shape_construction | A | explanation lengthened |
| 10 | shape_construction | A | ok |
| 11 | shape_construction | A | ok |
| 12 | shape_construction | D | explanation lengthened |
| 13 | shape_construction | A | explanation lengthened |
| 14 | shape_construction | A | ok |
| 15 | shape_construction | C | explanation lengthened |
| 16 | shape_construction | A | explanation lengthened |
| 17 | shape_construction | B | explanation lengthened |
| 18 | shape_construction | A | ok |
| 19 | shape_construction | D | ok |
| 20 | shape_construction | C | explanation lengthened |
| 21 | shape_construction | C | explanation lengthened |
| 22 | shape_construction | C | ok |
| 23 | shape_construction | C | explanation lengthened |
| 24 | shape_construction | A | explanation lengthened |
| 25 | grouping_identical_figures | B | source rebuilt to 3 classes |
| 26 | grouping_identical_figures | A | source rebuilt to 3 classes |
| 27 | grouping_identical_figures | A | ok |
| 28 | grouping_identical_figures | A | ok |
| 29 | grouping_identical_figures | A | source rebuilt to 3 classes |
| 30 | grouping_identical_figures | D | source rebuilt to 3 classes |
| 31 | grouping_identical_figures | A | source rebuilt to 3 classes |
| 32 | grouping_identical_figures | C | source rebuilt to 3 classes |
| 33 | grouping_identical_figures | A | ok |
| 34 | grouping_identical_figures | B | source rebuilt to 3 classes |
| 35 | grouping_identical_figures | B | ok |
| 36 | grouping_identical_figures | A | ok |
| 37 | grouping_identical_figures | A | source rebuilt to 3 classes |
| 38 | grouping_identical_figures | C | source rebuilt to 3 classes |
| 39 | grouping_identical_figures | A | ok |
| 40 | grouping_identical_figures | B | source rebuilt to 3 classes |
| 41 | grouping_identical_figures | A | ok |
| 42 | grouping_identical_figures | D | ok |
| 43 | grouping_identical_figures | B | ok |
| 44 | grouping_identical_figures | B | source rebuilt to 3 classes |
| 45 | grouping_identical_figures | C | source rebuilt to 3 classes |
| 46 | grouping_identical_figures | B | source rebuilt to 3 classes |
| 47 | grouping_identical_figures | B | ok |
| 48 | grouping_identical_figures | C | source rebuilt to 3 classes |
| 49 | grouping_identical_figures | D | source rebuilt to 3 classes |

## Construction (Q0-Q24)

The eight-item cycle repeats three times. For each keyed option the shape was identified from its SVG
(circle, arc path, rect proportions, polygon vertex count) and the other options were checked so that
only one has the required shape:

- semicircles -> circle (Q0, Q8, Q16, Q24)
- quarter circles -> semicircle (Q1, Q9, Q17)
- isosceles right triangles -> square (Q2, Q10, Q18)
- right triangles -> rectangle (Q3, Q11, Q19)
- equilateral triangles -> rhombus (Q4, Q12, Q20; Q4's parallelogram distractor has sides 48/33, not a rhombus)
- trapeziums -> hexagon (Q5, Q13, Q21)
- triangle on square -> pentagon (Q6, Q14, Q22)
- four squares -> larger square (Q7, Q15, Q23)

## Grouping (Q25-Q49)

Each source was parsed into nine shape signatures (circle radius, rect dimensions, polygon points).
A grouping is valid only when every triple has one signature and the three triples have three
different signatures. **Q25 and Q26** had 9 figures but 2 and 4 classes; **Q29, Q30, Q31, Q32, Q34,
Q37, Q38, Q40, Q44, Q45, Q46, Q48 and Q49** had 12 figures, so the nine-figure options could not be
read off the source. All 15 sources were rebuilt from the keyed triples: positions in one triple get
one shape, the next triple another, and so on. Re-checking confirms the keyed partition is valid and
every distractor mixes shapes.

## Gate

`audit_file.py --check` **PASS 50/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 50->50, 200->200;
`verified_coverage.py` PASS; `verify_quotes.py` 65/65 OK (50 confirmed + 15 corrected).
Positions A19 B11 C13 D7, run 4, already inside R16.
