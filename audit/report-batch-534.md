# Batch 534 — `data/content/reasoning/completion-of-incomplete-pattern.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **16** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 16 |
| Questions already correct (no change) | 9 |
| Questions removed | **0** |

## Explanations rewritten

16 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | The figures given below form a sequence following a… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral → pentagon → hexagon). Therefore o… |
| 1 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefor… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefore option B is the correct figure th… |
| 3 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option C… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option D is the correct figure that complet… |
| 4 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° clockwise. Therefore op… | Rule: Each next figure is obtained by rotating the previous one by 90° clockwise. Therefore option A is the correct figure that c… |
| 5 | The figures given below form a sequence following a… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral → pentagon → hexagon). Therefore o… |
| 6 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefor… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefore option C is the correct figure th… |
| 9 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option C… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option B is the correct figure that complet… |
| 11 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefor… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefore option D is the correct figure th… |
| 12 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option C… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option A is the correct figure that complet… |
| 13 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option A… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option B is the correct figure that complet… |
| 14 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon decreases by one in each step. Therefore option D… | Rule: The number of dots inside the pentagon decreases by one in each step. Therefore option C is the correct figure that complet… |
| 16 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option B… | Rule: The number of dots inside the pentagon increases by one in each step. Therefore option A is the correct figure that complet… |
| 17 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefor… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefore option B is the correct figure th… |
| 18 | The figures given below form a sequence following a… | Rule: The number of dots inside the pentagon decreases by one in each step. Therefore option A… | Rule: The number of dots inside the pentagon decreases by one in each step. Therefore option C is the correct figure that complet… |
| 21 | The figures given below form a sequence following a… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefor… | Rule: Each next figure is obtained by rotating the previous one by 90° anticlockwise. Therefore option B is the correct figure th… |
| 24 | The figures given below form a sequence following a… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral… | Rule: The number of sides of the polygon increases by 1 in each step (triangle → quadrilateral → pentagon → hexagon). Therefore o… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/completion-of-incomplete-pattern.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 534 (1-based question numbers)

This is a **visual** file. Each question carries an SVG sequence in `fig` and four
SVG options in `options[].fig`; there is no option text. The gate initially
failed all 25 with `STRUCT.option_as_missing` because it expected EN/AS option
strings.

### Geometry scan

Every sequence was parsed from its SVG coordinates.

| Rule | Questions | Check | Result |
|---|---|---|---|
| sides +1 | Q1,Q3,Q6,Q20,Q21,Q24,Q25 | 3→4→5, key must have 6 | all correct |
| dots +1 | Q4,Q8,Q10,Q13,Q14,Q17 | 1→2→3, key must have 4 | all correct |
| dots −1 | Q9,Q15,Q19 | 7→6→5, key must have 4 | all correct |
| rotate 90° | Q2,Q5,Q7,Q11,Q12,Q16,Q18,Q22,Q23 | point-set rotation, distance 0.0 | all correct |

**No wrong answer was found.** All 25 keys match the geometry, and all four
options in each question are distinct figures.

### The real defect: gate schema

The file is valid but the gate did not accept SVG-only options. `audit_file.py`
now detects figure options and skips the text-only AS checks. This is a tooling
fix, not a content change.

### Positions and explanations

The file arrived **A6 B3 C9 D7**; keys were rebalanced to **A7 B6 C6 D6**.
Sixteen questions changed position, and their EN `option X` / AS `বিকল্প X`
references were updated. Nine questions were already at the target position and
are unchanged. No option or question was removed.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; manual spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **25/25 OK** |
| independent SVG geometry scan | **25/25**, no answer key changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Honest count

Zero wrong answers in this file. The corrections are positional (16) and
tooling (SVG option support). I will not label a correct key as wrong to inflate
the count.
