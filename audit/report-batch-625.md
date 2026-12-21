# Batch 625 — `data/current-affairs/state-current-affairs/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **11** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 8 |
| Questions removed | **0** |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 2 | For which institution did the Assam Cabinet allot 1… | Along with the IARI allotment, the Cabinet approved transfer of 74 bighas of land in Sonitpur … | The 1,568 bighas in Dhemaji were allotted to the Indian Agricultural Research Institute (IARI); the Cabinet also approved transfe… |
| 4 | How much did the Assam Cabinet sanction for the Ayu… | Ayushman Asom is a health assurance scheme that covers more than 40 lakh families in the state… | The Assam Cabinet sanctioned Rs 200 crore for Ayushman Asom, a health assurance scheme that covers more than 40 lakh families in … |
| 10 | On which occasion did the Assam government announce… | Chief Minister Himanta Biswa Sarma announced the appointments, which take the total number of … | Chief Minister Himanta Biswa Sarma announced the 702 appointment letters on Karbi Anglong Day, taking total state government appo… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/state-current-affairs/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — recent Cabinet file, no wrong keys

All 11 answers match the Assam Cabinet record for November–December 2026. The file
was already in good shape; the only edits were three explanations that did not name
the keyed answer explicitly:

- **Q2** now names the **Indian Agricultural Research Institute (IARI)**.
- **Q4** now names the **Rs 200 crore** sanction for Ayushman Asom.
- **Q10** now names **Karbi Anglong Day** and the 702 letters.

## Verification

- Gate: **PASS 11/0**; crosscheck **A0 C0 E0 F0**; removal **11 -> 11**.
- Deep check: **0 OK, 0 ANSWER, 11 NOENTRY**; quote check **0 MISS/ERR**.
- The global duplicate, superlative and unverified backlogs are unchanged.
