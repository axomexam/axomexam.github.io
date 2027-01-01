# Batch answer-evidence-42 — `data/mock-test/reasoning/verbal-reasoning/set-5.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 24 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 21 | `question_en` | Which of these four figures is the odd one out? | Which of these figures is bounded entirely by four straight line segments? |
| 21 | `question_as` | এই চাৰিটা চিত্ৰৰ কোনটো বেলেগ? | তলৰ কোনটো আকৃতিৰ সম্পূৰ্ণ সীমা চাৰিডাল সৰলৰেখাখণ্ডৰে গঠিত? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 21 | Which of these figures is bounded entirely by four … | Circle, sphere and cylinder all have curved or round boundaries, whereas a square is bounded b… | A square has four equal straight sides that meet at right angles. A circle has a curved boundary. A sphere and a cylinder are sol… |

## Verification

```
python3 audit/audit_file.py data/mock-test/reasoning/verbal-reasoning/set-5.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
