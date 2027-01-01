# Batch answer-evidence-38 — `data/exam-mock-sets/assam-police/set-3.json`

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
| 13 | `question_en` | The Kopili Hydro Electric Project is located in which district? | In which Assam district is NEEPCO’s Kopili Hydro Power Station at Umrangso located? |
| 13 | `question_as` | কপিলী জলবিদ্যুৎ প্ৰকল্প কোন জিলাত অৱস্থিত? | উমৰাংছুত থকা নিপকোৰ কপিলী জলবিদ্যুৎ কেন্দ্ৰ অসমৰ কোনখন জিলাত অৱস্থিত? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 13 | In which Assam district is NEEPCO’s Kopili Hydro Po… | The Kopili Hydro Electric Project at Umrangso is in Dima Hasao district, so the keyed option i… | NEEPCO identifies Umrangso in Dima Hasao as the location of the Kopili station. A river can cross district boundaries, so a river… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police/set-3.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
