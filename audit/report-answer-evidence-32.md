# Batch answer-evidence-32 — `data/exam-mock-sets/assam-police-si/set-2.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 99 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 36 | `question_en` | Which is the largest town of the Brahmaputra valley besides Guwahati? | Which town became the last capital of the Ahom kingdom in the late eighteenth century? |
| 36 | `question_as` | গুৱাহাটীৰ বাহিৰে ব্ৰহ্মপুত্ৰ উপত্যকাৰ আটাইতকৈ বৃহৎ নগৰ কোনখন? | অষ্টাদশ শতিকাৰ শেষভাগত কোনখন চহৰ আহোম ৰাজ্যৰ শেষ ৰাজধানী হৈছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 36 | Which town became the last capital of the Ahom king… | The population list ranks Jorhat's urban agglomeration at 229,136, ahead of Dibrugarh at 154,2… | Jorhat became the last Ahom capital in the late eighteenth century. Its historical role as a seat of government is different from… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police-si/set-2.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
