# Batch answer-evidence-29 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-polity-economy/panchayati-raj-autonomous-councils/question-001.json`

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
| 20 | `question_en` | How many districts does the Bodoland Territorial Region have? | From which district was Tamulpur carved out in the Bodoland Territorial Region? |
| 20 | `question_as` | বড়োলেণ্ড আঞ্চলিক অঞ্চলত কিমানটা জিলা আছে? | বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়নত কোনখন জিলাৰ এটা অংশ পৃথক কৰি তামুলপুৰ জিলা গঠন কৰা হৈছিল? |
| 20 | `options_en` | 4 / 6 / 3 / 5 | Baksa / Kokrajhar / Chirang / Udalguri |
| 20 | `options_as` | 4 / 6 / 3 / 5 | বাক্সা / কোকৰাঝাৰ / চিৰাং / ওদালগুৰি |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 20 | From which district was Tamulpur carved out in the … | The Bodoland Territorial Region has 4 districts: Kokrajhar, Chirang, Baksa and Udalguri. The B… | The territory of Tamulpur was formerly administered within Baksa. Creating a separate district changed the division of administra… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-polity-economy/panchayati-raj-autonomous-councils/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
