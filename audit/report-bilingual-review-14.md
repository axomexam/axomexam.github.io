# Batch bilingual-review-14 — `data/exams/assam-police/logical-reasoning/verbal-reasoning/number-alphabet-series/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **85** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 84 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 70 | `question_en` | Find the next letter in the series: A, C, F, J, O, ? | Using successive forward jumps of 2, 3, 4 and so on in the English alphabet, complete the series D, F, I, M, … |
| 70 | `question_as` | শ্ৰেণীটোৰ পৰৱৰ্তী আখৰটো নিৰ্ণয় কৰক: A, C, F, J, O, ? | ইংৰাজী বৰ্ণমালাত ক্ৰমে 2, 3, 4 আদি স্থানকৈ আগুৱাই শৃংখলাটো পূৰ কৰা। D, F, I, M, R, ___। |
| 70 | `options_en` | W / T / V / U | V / W / Y / X |
| 70 | `options_as` | W / T / V / U | V / W / Y / X |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 70 | Using successive forward jumps of 2, 3, 4 and so on… | In this series the gaps themselves grow by the same amount. The letters stand at A = 1, C = 3,… | D, F, I, M and R occupy positions 4, 6, 9, 13 and 18. Their successive differences grow from 2 to 5. The next jump is 6, reaching… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/logical-reasoning/verbal-reasoning/number-alphabet-series/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
