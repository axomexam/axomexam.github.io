# Batch 1062 — `data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/statement-conclusion/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **120** |
| Questions corrected | **7** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 7 |
| Questions already correct (no change) | 113 |
| Questions removed | **0** |

## Explanations rewritten

7 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 8 | Read the statements carefully. Statements: All mang… | All mangoes are foods; the claim that no foods are mangoes is unsupported. Hence: Only conclus… | Two "all" links chain together: mangoes lie inside fruits and fruits lie inside foods, so every mango is a food and conclusion II… |
| 19 | Read the statements carefully. Statements: All bird… | No birds can be living beings; the claim that some birds are living beings is false. Hence: On… | Birds lie inside animals and no animal is a living being, so nothing inside animals can be a living being: no bird is a living be… |
| 30 | Read the statements carefully. Statements: No rice … | No crops can be cereals; the claim that some crops are cereals is false. Hence: Only conclusio… | No rice plant is a cereal, and every crop is a rice plant, so a crop can never reach the cereal group: no crop is a cereal, which… |
| 32 | Read the statements carefully. Statements: No cloud… | No formations can be vapours; the claim that some formations are vapours is false. Hence: Only… | Clouds and vapours are declared disjoint, and every formation is a cloud, so a formation can never be a vapour: conclusion II hol… |
| 35 | Read the statements carefully. Statements: No roses… | No plants can be flowers; the claim that some plants are flowers is false. Hence: Only conclus… | Roses and flowers are declared disjoint and every plant is a rose, so no plant can be a flower: conclusion II holds. Conclusion I… |
| 46 | Read the statements carefully. Statements: Some man… | All mangoes are not guaranteed to be foods; only the mangoes that are fruits are foods. Hence:… | Only some mangoes are fruits, and every fruit is a food, so the mangoes that are fruits are foods: some mangoes are foods, which … |
| 49 | Read the statements carefully. Statements: All mang… | The foods that are mangoes are also fruits; only some foods are guaranteed to be fruits. Hence… | Every mango is a fruit, and some foods are mangoes, so those foods are fruits: some foods are fruits, which is conclusion I. Conc… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/statement-conclusion/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
