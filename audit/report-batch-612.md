# Batch 612 — `data/current-affairs/international-affairs/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **1** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 1 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/current-affairs/international-affairs/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — the one key is correct

**MINURSO** is the UN Mission for the Referendum in Western Sahara. Wikipedia records that
it “ceased operations on 1 November 2026, following the Security Council's failure to agree
a mandate extension.” It was created in 1991 under Resolution 690, so the mission ran for
35 years. UN News marked the end on 1 November 2026. No stem, key or explanation changed.

## Verification

- Deep check: **1 OK, 0 ANSWER, 0 NOENTRY**.
- Quote check: **1 OK, 0 MISS**.
- Gate: **PASS 1/0**; crosscheck **A0 C0 E0 F0**.
