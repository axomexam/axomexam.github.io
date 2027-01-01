# Batch answer-evidence-26 — `data/exam-mock-sets/assam-police/set-4.json`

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
| 31 | `question_en` | The Bodoland Territorial Region comprises how many districts? | How many districts are listed for the Bodoland Territorial Region by Assam’s Lok Bhavan when Tamulpur is incl… |
| 31 | `question_as` | বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়ন কিমানখন জিলাৰে গঠিত? | তামুলপুৰসহ অসমৰ লোক ভৱনৰ তালিকাত বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়নৰ মুঠ কিমানখন জিলা আছে? |
| 31 | `correct` | 3 | 1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 31 | How many districts are listed for the Bodoland Terr… | BTR comprises Kokrajhar, Chirang, Baksa and Udalguri. This fact is recorded in the standard re… | The five districts are Kokrajhar, Chirang, Baksa, Udalguri and Tamulpur. The older four-district count groups Tamulpur with Baksa… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police/set-4.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
