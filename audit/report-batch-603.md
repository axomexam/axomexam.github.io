# Batch 603 — `data/current-affairs/economy-banking/question-002.json`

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
| 0 | By how much did the RBI raise the repo rate at its … | The Monetary Policy Committee announced the decision on 4 December 2026 after its 64th meeting… | The Monetary Policy Committee raised the repo rate by 50 basis points from 5.50 per cent to 6.00 per cent on 4 December 2026 afte… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/economy-banking/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
