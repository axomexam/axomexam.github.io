# Batch answer-evidence-20 — `data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assam-folk-culture/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **272** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 271 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 176 | `question_en` | Which Assamese community's traditional festival is the Kherai dance festival? | Kherai, a ritual festival associated with the worship of Bathou, belongs to which community of Assam? |
| 176 | `question_as` | কোন অসমীয়া জনগোষ্ঠীৰ পৰম্পৰাগত উৎসৱ খেৰাই নৃত্য উৎসৱ? | বাথৌ উপাসনাৰ লগত জড়িত খেৰাই নামৰ আনুষ্ঠানিক উৎসৱ অসমৰ কোনটো জনগোষ্ঠীৰ? |
| 176 | `correct` | 0 | 3 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 176 | Kherai, a ritual festival associated with the worsh… | Kherai is the Karbi festival of worship, danced by the Karbi priestesses. The other options — … | Kherai brings ritual music and dance together in the Bodo tradition of Bathou worship. The Karbi community celebrates Rongker, th… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assam-folk-culture/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
