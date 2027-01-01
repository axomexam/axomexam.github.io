# Batch answer-evidence-14 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/transport-demography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **200** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 199 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 165 | `question_en` | The Assam Railway and Trading Company was established in which year? | In which year was the Assam Railways and Trading Company formed, according to the North East Economic Corrido… |
| 165 | `question_as` | অসম ৰে'লৱে এণ্ড ট্ৰেডিং কোম্পানী কোন বছৰত প্ৰতিষ্ঠা হৈছিল? | নৰ্থ ইষ্ট ইকনমিক কৰিডৰ প্ৰতিবেদন অনুসৰি আছাম ৰে’লৱেজ এণ্ড ট্ৰেডিং কোম্পানী কোন চনত গঠন কৰা হৈছিল? |
| 165 | `correct` | 2 | 1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 165 | In which year was the Assam Railways and Trading Co… | The Assam Railway and Trading Company was established in 1882. In 1882 the Assam Railways and … | The report dates the formation of the company to 1881. Its commercial activities linked railway development with coal and tea in … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/transport-demography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
