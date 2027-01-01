# Batch answer-evidence-13 — `data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/yandabo-british-rule/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **184** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 183 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 89 | `question_en` | The Assam Railway and Trading Company was established in which year? | In which year was the Assam Railways and Trading Company formed, according to the North East Economic Corrido… |
| 89 | `question_as` | অসম ৰে'লৱে এণ্ড ট্ৰেডিং কোম্পানী কোন বছৰত প্ৰতিষ্ঠা হৈছিল? | নৰ্থ ইষ্ট ইকনমিক কৰিডৰ প্ৰতিবেদন অনুসৰি আছাম ৰে’লৱেজ এণ্ড ট্ৰেডিং কোম্পানী কোন চনত গঠন কৰা হৈছিল? |
| 89 | `correct` | 2 | 1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 89 | In which year was the Assam Railways and Trading Co… | The Assam Railway and Trading Company was established in 1882, and it worked the tea and trans… | The report dates the formation of the company to 1881. Its commercial activities linked railway development with coal and tea in … |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/yandabo-british-rule/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
