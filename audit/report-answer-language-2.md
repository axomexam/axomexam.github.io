# Batch answer-language-2 — `data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/analogy/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **84** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 83 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 36 | `options_as` | ভৰি / জোতা / ভৰি / কাঁই | ভৰিৰ পতা / জোতা / ভৰি / নখ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 36 | Finger : Hand :: Toe : ? | In the pair 'Finger : Hand' the first word names a part and the second the whole that part bel… | A finger is one of the digits of a hand. The matching relationship puts a toe with the foot, the part of the body to which the to… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/analogy/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
