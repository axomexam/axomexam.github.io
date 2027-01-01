# Batch answer-evidence-10 — `data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/cause-effect/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **54** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 53 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 21 | `question_en` | Statement I: The hospital got new equipment. Statement II: More patients were treated successfully. | A hospital grant separately pays for two improvements. I. The hospital buys a scanner. II. It hires extra nur… |
| 21 | `question_as` | বিবৃতি I: চিকিৎসালয়ত নতুন সঁজুলি আহিল। বিবৃতি II: বেছি ৰোগীক সফলতাৰে চিকিৎসা কৰা হ'ল। | চিকিৎসালয়ৰ এটা অনুদানে দুটা পৃথক কামৰ খৰচ বহন কৰে। I. চিকিৎসালয়ে এটা স্কেনাৰ কিনে। II. ই অতিৰিক্ত নাৰ্ছ নিয… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 21 | A hospital grant separately pays for two improvemen… | Both the better results and the fall in referrals follow from the same new equipment, so neith… | The grant finances both purchases and staffing. Draw one arrow from the grant to the scanner and another to recruitment. Buying t… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/cause-effect/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
