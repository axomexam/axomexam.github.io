# Batch 616 — `data/current-affairs/national-affairs/question-003.json`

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
python3 audit/audit_file.py data/current-affairs/national-affairs/question-003.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — both keys correct

**Q0 Constitution (132nd Amendment) Bill, 2026.** The Lok Sabha passed the women's
reservation and delimitation bills on 2 December 2026; the Rajya Sabha cleared them on
3 December 2026 with 177 votes in favour. Parliament thus passed the Constitution (132nd
Amendment) Bill, 2026.

**Q1 Special NIA court.** ANI, 8 December 2026: “NIA court declares Hafiz Saeed,
Zaki-ur-Rehman Lakhvi, six others proclaimed offenders in 26/11 Mumbai attacks conspiracy
case.” The order permits attachment of their properties in India.

No stem, key or explanation changed.

## Verification

- Deep check: **0 OK, 0 ANSWER, 2 NOENTRY** (news sources, not Wikipedia).
- Gate: **PASS 2/0**; crosscheck **A0 C0 E0 F0**; removal **2 -> 2**.
