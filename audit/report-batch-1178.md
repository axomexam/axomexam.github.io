# Batch 1178 — `data/exams/dhs-dme-technical/technical-science/chemistry/organic-chemistry/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 29 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 23 | `question_en` | Functional isomers with the same molecular formula but different functional groups are called | Compounds that share one molecular formula but carry different functional groups, as ethanol and dimethyl eth… |
| 23 | `question_as` | একেই আণৱিক সূত্ৰ কিন্তু বেলেগ কাৰ্যকৰী গোট থকা সমাণুক কি বোলা হয় | একে আণৱিক সূত্ৰ কিন্তু ভিন্ন কাৰ্যকৰী গোট থকা যৌগ, যেনে ইথানল আৰু ডাইমিথাইল ইথাৰ, তেনে যৌগবোৰক কি বোলে? |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/chemistry/organic-chemistry/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
