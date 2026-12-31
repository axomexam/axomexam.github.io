# Batch 1416 — `data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **1** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `question_en` |  | In a figure series the number of sides of a polygon increases by one in each step: triangle, square, pentagon… |
| 0 | `question_as` |  | এটা চিত্ৰ শৃংখলাত প্ৰতিটো পদত বহুভুজৰ বাহুৰ সংখ্যা এটা এটাকৈ বাঢ়ে: ত্ৰিভুজ, বৰ্গ, পঞ্চভুজ, … পৰৱৰ্তী চিত্ৰটো… |
| 0 | `correct` |  | 0 |
| 0 | `options_en` |  | Hexagon (6 sides) / Heptagon (7 sides) / Octagon (8 sides) / Pentagon (5 sides) |
| 0 | `options_as` |  | ষড়ভুজ (6 বাহু) / সপ্তভুজ (7 বাহু) / অষ্টভুজ (8 বাহু) / পঞ্চভুজ (5 বাহু) |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | In a figure series the number of sides of a polygon… |  | The series counts the sides of each polygon: the triangle has 3, the square 4 and the pentagon 5, so every step adds one side and… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
