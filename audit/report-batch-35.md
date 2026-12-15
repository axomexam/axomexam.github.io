# Batch 35 — `data/content/articles/reasoning.json`

## Summary

| | |
|---|---|
| Questions audited | **14** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 12 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 7 | `answer_en` | Seating arrangement questions ask you to arrange people in a row or around a circle according to given condit… | Seating arrangement questions ask you to arrange people in a row or around a circle according to given condit… |
| 7 | `answer_as` | আসন বিন্যাস প্ৰশ্নত দিয়া চৰ্ত অনুযায়ী মানুহক এটা শাৰীত বা বৃত্তত সজাবলৈ কোৱা হয়। প্ৰথম স্তৰ হৈছে দিয়া দিশ… | আসন বিন্যাস প্ৰশ্নত দিয়া চৰ্ত অনুযায়ী মানুহক এটা শাৰীত বা বৃত্তত সজাবলৈ কোৱা হয়। প্ৰথম স্তৰ হৈছে দিয়া দিশ… |
| 10 | `answer_en` | Mathematical operations questions give a false equation and ask you to find the correct order of operations, … | Mathematical operations questions give a false equation and ask you to find the correct order of operations, … |
| 10 | `answer_as` | গাণিতিক কাৰ্য্য প্ৰশ্নত এটা ভুল সমীকৰণ দিয়া হয় আৰু শুদ্ধ কাৰ্য্য ক্ৰম বিচাৰিবলৈ, বা সমীকৰণ সত্য কৰিবলৈ চিন … | গাণিতিক কাৰ্য্য প্ৰশ্নত এটা ভুল সমীকৰণ দিয়া হয় আৰু শুদ্ধ কাৰ্য্য ক্ৰম বিচাৰিবলৈ, বা সমীকৰণ সত্য কৰিবলৈ চিন … |

## Verification

```
python3 audit/audit_file.py data/content/articles/reasoning.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
