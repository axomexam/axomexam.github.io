# Batch answer-evidence-28 — `data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **459** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 458 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 38 | `question_en` | How many districts does the Bodoland Territorial Region have? | How many districts form the Bodoland Territorial Region in Assam’s Lok Bhavan list including Tamulpur? |
| 38 | `question_as` | বড়োলেণ্ড আঞ্চলিক অঞ্চলত কিমানটা জিলা আছে? | তামুলপুৰ অন্তৰ্ভুক্ত অসমৰ লোক ভৱনৰ তালিকা অনুসৰি বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়নত কিমানখন জিলা আছে? |
| 38 | `correct` | 3 | 0 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 38 | How many districts form the Bodoland Territorial Re… | The Bodoland Territorial Region has four districts, and the 2020 accord enlarged Kokrajhar and… | Kokrajhar, Baksa, Chirang and Udalguri made up the earlier four-district arrangement. Tamulpur is now listed separately, taking t… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
