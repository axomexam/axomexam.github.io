# Batch answer-evidence-5 — `data/exam-mock-sets/dhs-dme-grade-4/set-9.json`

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
| 14 | `question_en` | The Rang Ghar at Sivasagar was built under which Ahom king? | Which Ahom ruler commissioned the surviving masonry Rang Ghar at Sivasagar? |
| 14 | `question_as` | শিৱসাগৰৰ ৰংঘৰ কোন আহোম ৰজাৰ ৰাজত্বকালত নিৰ্মাণ হৈছিল? | শিৱসাগৰত এতিয়াও থকা ইটাৰে নিৰ্মিত ৰংঘৰটো কোনজন আহোম ৰজাৰ ৰাজত্বকালত সজা হৈছিল? |
| 14 | `correct` | 1 | 3 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 14 | Which Ahom ruler commissioned the surviving masonry… | Rudra Singha first built the Rang Ghar; Pramatta later rebuilt it in brick, so the keyed optio… | The Sivasagar district record attributes the surviving Rang Ghar to Pramatta Singha. The building provided an elevated place from… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/dhs-dme-grade-4/set-9.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
