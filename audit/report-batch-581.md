# Batch 581 — `data/content/science/optics.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 249 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 121 | `question_en` | Which lens has a shorter focal length, a thick lens or a thin lens? | For the same material and curvature, which lens has a shorter focal length, a thick lens or a thin lens? |
| 121 | `question_as` | ডাঠ লেন্স আৰু চেকা লেন্সৰ ভিতৰত কোনটোৰ ফ'কাছ দূৰত্ব কম? | একে পদাৰ্থ আৰু বক্ৰতাৰ বাবে, ডাঠ লেন্স বা পাতল লেন্সৰ কোনটোৰ ফ’কেল দৈৰ্ঘ্য চুটি? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 121 | For the same material and curvature, which lens has… | A thick lens has a shorter focal length than a thin lens. The thick lens is the correct choice… | For the same material and curvature, the thicker lens has more refracting power, so its focal length is shorter. |

## Verification

```
python3 audit/audit_file.py data/content/science/optics.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
