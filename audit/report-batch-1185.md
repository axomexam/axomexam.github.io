# Batch 1185 — `data/exam-mock-sets/rrb-ntpc/set-18.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 98 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 45 | `question_en` | A starts a business with 40,000 rupees. After 4 months B joins with 60,000 and after 2 more months C joins wi… | A starts a business with forty thousand rupees. After 4 months B joins with 60,000 and after 2 more months C … |
| 45 | `question_as` | A য়ে 40,000 টকাৰে ব্যৱসায় আৰম্ভ কৰে। 4 মাহৰ পিছত B য়ে 60,000 ৰে আৰু 2 মাহৰ পিছত C য়ে 80,000 ৰে যোগ দিয়ে।… | A য়ে চল্লিশ হাজাৰ টকাৰে ব্যৱসায় আৰম্ভ কৰে। 4 মাহৰ পিছত B য়ে 60,000 ৰে আৰু 2 মাহৰ পিছত C য়ে 80,000 ৰে যোগ … |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 89 | Where is the headquarters of the Food and Agricultu… | The FAO has been based in Rome since 1951, when it moved there from Washington. It leads the U… | The Food and Agriculture Organization has sat in Rome since 1951, having begun in another city, and it leads the UN work on hunge… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/rrb-ntpc/set-18.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
