# Batch answer-evidence-16 — `data/exam-mock-sets/adre-grade-4/set-1.json`

## Summary

| | |
|---|---|
| Questions audited | **135** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 134 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 62 | `question_en` | Which is the largest district of India by area? | Which district in Gujarat covers about 45,674 square kilometres and includes the Rann along India’s western f… |
| 62 | `question_as` | মাটিকালিৰে ভাৰতৰ আটাইতকৈ ডাঙৰ জিলা কোনটো? | ভাৰতৰ পশ্চিম সীমাত ৰণ অঞ্চল থকা গুজৰাটৰ কোনখন জিলাৰ মাটিকালি প্ৰায় 45,674 বৰ্গ কিলোমিটাৰ? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 62 | Which district in Gujarat covers about 45,674 squar… | Kutch covers 45,674 sq km and Leh 45,110 sq km, so Kutch is the largest district and the keyed… | Kutch, also written Kachchh, covers a large tract of western Gujarat that includes the Rann. Leh lies in Ladakh. Barmer and Jaisa… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-4/set-1.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
