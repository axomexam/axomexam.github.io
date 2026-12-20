# Batch 590 — `data/exams/assam-police/assam-history-geography-culture.json`

## Summary

| | |
|---|---|
| Questions audited | **1** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Who founded the Ahom kingdom in Assam in 1228 AD? | Sukapha, a Tai prince, crossed the Patkai hills and established the Ahom kingdom in 1228 AD wi… | Sukapha, a Tai prince, crossed the Patkai hills and established the Ahom kingdom in 1228 AD; Charaideo became his first permanent… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/assam-history-geography-culture.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
