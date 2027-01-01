# Batch answer-evidence-11 — `data/exam-mock-sets/adre-grade-3/set-5.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 149 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 134 | `question_en` | Statement I: The hospital got new equipment. Statement II: More patients were treated successfully. | I. A hospital installs a scanner that it previously lacked. II. As a direct result, it begins offering those … |
| 134 | `question_as` | বিবৃতি I: The hospital got new equipment. বিবৃতি II: More patients were treated successfully. | I. চিকিৎসালয়ত আগতে নথকা এটা স্কেনাৰ স্থাপন কৰা হ’ল। II. তাৰ প্ৰত্যক্ষ ফলত চিকিৎসালয়তে সেই স্কেন কৰাৰ সেৱা আ… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 134 | I. A hospital installs a scanner that it previously… | Better equipment improves treatment, so II is the effect. The explanation above settles the po… | Installing the scanner supplies the missing equipment needed for the new service. The first event therefore enables the second. R… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-3/set-5.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
