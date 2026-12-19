# Batch 545 — `data/content/reasoning/image-classification.json`

## Summary

| | |
|---|---|
| Questions audited | **24** |
| Questions corrected | **7** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 7 |
| Questions already correct (no change) | 17 |
| Questions removed | **0** |

## Explanations rewritten

7 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 9 | Three of these figures open towards the same direct… | Chevrons A, B and C have their vertex pointing to the right. D has its vertex pointing to the … | Chevrons A, C and D have their vertex pointing to the right. Chevron B has its vertex pointing to the left, so B is the odd one o… |
| 10 | Three of these circles are of the same size. Which … | Circles A, C and D have the same radius. Circle B is bigger, so B is the odd one out. | Circles A, C and D have the same radius of 36 units. Circle B has a larger radius of 46 units, so B is different in size and is t… |
| 17 | Three of these figures have four sides. Which figur… |  |  |
| 20 | Three figures are divided into two equal halves. In… | A, B and C are each cut into two equal halves by a line through the centre. In D the vertical … | A, B and D are each cut into two equal halves by a line through the centre. In C the vertical line is not at the centre, so the t… |
| 21 | Three triangles point in the same direction. Which … | Triangles A, B and C point upward. Triangle D points downward, so D is the odd one out. | Triangles A, B and C point upward, with their apex at the top. Triangle D points downward, with its apex at the bottom, so D is t… |
| 22 | Three squares are of the same size. Which square is… | Squares B, C and D are equal in size. Square A is bigger, so A is the odd one out. | Squares B, C and D each have a side of 50 units and are equal in size. Square A has a side of 76 units, so A is bigger and is the… |
| 23 | Three of these figures are equilateral triangles (a… |  |  |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/image-classification.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 545 (1-based question numbers)

Every question asks for the odd one out. The keyed figure was checked for the
stated property and every distractor was checked to fail it.

| Questions | Property | Keyed figure |
|---|---|---|
| Q1 | side count | C triangle (3 vs 4) |
| Q2 | line symmetry | C parallelogram (none) |
| Q3 | open/closed | B open polyline |
| Q4 | curved boundary | A oval |
| Q5 | line symmetry | D parallelogram |
| Q6 | side count | B hexagon (6 vs 5) |
| Q7 | diagonal direction | C opposite diagonal |
| Q8 | equal parts | A four parts |
| Q9 | line position | D off-centre line |
| Q10 | chevron direction | B left (others right) |
| Q11 | circle radius | B 46 vs 36 |
| Q12 | regular pentagon | C house pentagon |
| Q13 | side count | A triangle (3 vs 4) |
| Q14 | line symmetry | D asymmetric quadrilateral |
| Q15 | open/closed | B open zigzag |
| Q16 | curved boundary | D oval |
| Q17 | line symmetry | D parallelogram |
| Q18 | side count | B hexagon (6 vs 4) |
| Q19 | diagonal direction | A opposite diagonal |
| Q20 | equal parts | A four parts |
| Q21 | line position | C off-centre line |
| Q22 | triangle direction | D down (others up) |
| Q23 | size | A side 76 vs 50 |
| Q24 | equilateral triangle | C right triangle |

### Result: 0 wrong keys

Two keys moved only for position balance: **Q10 D→B** and **Q21 D→C**. The
keyed figures did not change. Seven explanations were lengthened: Q10, Q11,
Q18, Q21, Q22, Q23 and Q24 (five were AS-only).

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 24/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A6 B6 C6 D6 |
| `no_removal.py` | **24→24, 96→96** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **31/31 OK** (24 confirmed + 7 corrected) |
| independent property scan | **24/24**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
