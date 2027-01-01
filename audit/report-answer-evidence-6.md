# Batch answer-evidence-6 — `data/exam-mock-sets/dhs-dme-grade-4/set-5.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 49 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 29 | `question_en` | Which Ahom king built the Rang Ghar at Sivasagar? | Which Ahom ruler commissioned the surviving masonry Rang Ghar at Sivasagar? |
| 29 | `question_as` | শিৱসাগৰৰ ৰঙ্গঘৰ কোন আহোম ৰজাই নিৰ্মাণ কৰিছিল? | শিৱসাগৰত এতিয়াও থকা ইটাৰে নিৰ্মিত ৰংঘৰটো কোনজন আহোম ৰজাৰ ৰাজত্বকালত সজা হৈছিল? |
| 29 | `correct` | 3 | 1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 29 | Which Ahom ruler commissioned the surviving masonry… | Rudra Singha first built the Rang Ghar with bamboo and wood; Pramatta later rebuilt it in bric… | The Sivasagar district record attributes the surviving Rang Ghar to Pramatta Singha. The building provided an elevated place from… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/dhs-dme-grade-4/set-5.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
