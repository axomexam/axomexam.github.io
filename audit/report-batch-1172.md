# Batch 1172 — `data/exam-mock-sets/extra/rrb-ntpc/mathematics/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **90** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 89 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 75 | `question_en` | A starts a business with 40,000 rupees. After 4 months B joins with 60,000 and after 2 more months C joins wi… | A starts a business with ₹40,000. After 4 months B joins with ₹60,000 and after 2 more months C joins with ₹8… |
| 75 | `question_as` | A য়ে 40,000 টকাৰে ব্যৱসায় আৰম্ভ কৰে। 4 মাহৰ পিছত B য়ে 60,000 ৰে আৰু 2 মাহৰ পিছত C য়ে 80,000 ৰে যোগ দিয়ে।… | A য়ে ₹40,000 টকাৰে ব্যৱসায় আৰম্ভ কৰে। 4 মাহৰ পিছত B য়ে ₹60,000 ৰে আৰু 2 মাহৰ পিছত C য়ে ₹80,000 ৰে যোগ দিয… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/extra/rrb-ntpc/mathematics/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
