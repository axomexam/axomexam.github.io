# Batch bilingual-review-10 — `data/exams/assam-police-combo/elementary-mathematics/problems-on-ages/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **120** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 119 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 100 | `question_en` | A teacher is 4 times as old as a student. Their ages differ by 45 years. Find the student's age. | A teacher is three times as old as a student. Their ages differ by 34 years. How old is the student? |
| 100 | `question_as` | শিক্ষক এজন ছাত্ৰতকৈ 4 গুণ ডাঙৰ। তেওঁলোকৰ বয়সৰ পাৰ্থক্য 45 বছৰ। ছাত্ৰজনৰ বয়স উলিয়াওক। | এগৰাকী শিক্ষকৰ বয়স এজন শিক্ষাৰ্থীৰ বয়সৰ তিনিগুণ। দুয়োৰে বয়সৰ পাৰ্থক্য 34 বছৰ। শিক্ষাৰ্থীৰ বয়স কিমান? |
| 100 | `options_en` | 16 years / 14 years / 15 years / 17 years | 16 years / 18 years / 17 years / 34 years |
| 100 | `options_as` | 16 বছৰ / 14 বছৰ / 15 বছৰ / 17 বছৰ | 16 বছৰ / 18 বছৰ / 17 বছৰ / 34 বছৰ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 100 | A teacher is three times as old as a student. Their… | The difference is the number of multiple parts taken away from the whole, so it splits by one … | If the student is x years old, the teacher is 3x. Their difference is 2x, so 2x = 34 gives x = 17. Ages 16, 18 and 34 would give … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/elementary-mathematics/problems-on-ages/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
