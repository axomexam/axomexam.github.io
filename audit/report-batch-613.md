# Batch 613 — `data/current-affairs/international-affairs/question-003.json`

## Summary

| | |
|---|---|
| Questions audited | **2** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 2 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/current-affairs/international-affairs/question-003.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — both keys correct

**Q0 India-Canada CEPA.** The Prime Minister of Canada's 12 December 2026 release is
headlined “Prime Minister Carney deepens partnership with India across trade, security,
energy, and culture”. The Hindu and ANI report the CEPA announcement and 21 outcomes. The
keyed expansion is correct.

**Q1 Ganga Water Sharing Treaty.** BBC, 11 December 2026: “India-Bangladesh water treaty
set to expire with no deal in sight.” The 1996 treaty was signed on 12 December 1996 for 30
years, and it lapsed on 12 December 2026 with Farakka lean-season allocation unresolved.

No stem, key or explanation changed.

## Verification

- Deep check: **0 OK, 0 ANSWER, 2 NOENTRY** (both sources are news searches).
- Gate: **PASS 2/0**; crosscheck **A0 C0 E0 F0**; removal **2 -> 2**.
