# Batch 1182 — `data/exam-mock-sets/extra/rrb-ntpc/reasoning/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **90** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 88 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 37 | Pointing to a photograph a man said, 'I have no bro… | With no brother, my father's son is the speaker himself. So the man in the photograph is his s… | Since the speaker has no brother, the son spoken of can only be the speaker himself, so the picture shows his son. Reading the qu… |
| 39 | Statements: Some laptops are tablets. All tablets a… | Every tablet is a smartphone and no smartphone is a radio, so no tablet is a radio. The laptop… | Every tablet sits inside the smartphone set, and the smartphone set shares nothing with radios, so the tablet set cannot contain … |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/extra/rrb-ntpc/reasoning/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
