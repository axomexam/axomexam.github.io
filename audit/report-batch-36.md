# Batch 36 — `data/content/articles/science.json`

## Summary

| | |
|---|---|
| Questions audited | **18** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 14 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 3 | `answer_en` | Sound is a form of energy that is produced by vibrations and travels in the form of longitudinal waves. Sound… | Sound is a form of energy that is produced by vibrations and travels in the form of longitudinal waves. Sound… |
| 6 | `answer_en` | Anything that has mass and occupies space is called matter. Matter is made up of very tiny particles called a… | Anything that has mass and occupies space is called matter. Matter is made up of very tiny particles called a… |
| 6 | `answer_as` | যিকোনো বস্তু যাৰ ভৰ আছে আৰু স্থান অধিকাৰ কৰে, তাকে পদাৰ্থ বোলা হয়। পদাৰ্থ পৰমাণু আৰু অণু নামৰ অতি সৰু কণাৰে … | যিকোনো বস্তু যাৰ ভৰ আছে আৰু স্থান অধিকাৰ কৰে, তাকে পদাৰ্থ বোলা হয়। পদাৰ্থ পৰমাণু আৰু অণু নামৰ অতি সৰু কণাৰে … |
| 10 | `answer_en` | Elements can be divided into metals and non-metals on the basis of their properties. Metals are generally shi… | Elements can be divided into metals and non-metals on the basis of their properties. Metals are generally shi… |
| 10 | `answer_as` | ধাতু আৰু অধাতু এই দুটা ভাগত ধৰ্মৰ ভিত্তিত মৌলবোৰ ভাগ কৰিব পাৰি। ধাতুবোৰ সাধাৰণতে চিকচিকিয়া, কঠিন, আঘাতযোগ্য … | ধাতু আৰু অধাতু এই দুটা ভাগত ধৰ্মৰ ভিত্তিত মৌলবোৰ ভাগ কৰিব পাৰি। ধাতুবোৰ সাধাৰণতে চিকচিকিয়া, কঠিন, আঘাতযোগ্য … |
| 14 | `answer_en` | The human body is made up of several organ systems that work together to keep us alive and healthy. The skele… | The human body is made up of several organ systems that work together to keep us alive and healthy. The skele… |

## Verification

```
python3 audit/audit_file.py data/content/articles/science.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
