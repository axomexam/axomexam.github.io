# Batch 1084 — `data/exams/assam-police-combo/world-geography/world-political-economic-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 149 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 44 | The United States of America has its capital at: | Washington, D.C. is the capital of The United States of America. New York is the largest city,… | Washington, D.C. is the capital of the United States of America. New York is the largest city, but the seat of government is Wash… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/world-geography/world-political-economic-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
