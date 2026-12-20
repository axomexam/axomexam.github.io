# Batch 615 — `data/current-affairs/national-affairs/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **3** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 2 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | What is the financial outlay of the Capex Support S… | The scheme gives a 30 per cent capital subsidy for four plants, two lithium (minimum 30 kt eac… | The scheme gives a 30 per cent capital subsidy for four plants, two lithium (minimum 30 kt each) and two nickel (minimum 50 kt ea… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/national-affairs/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — three keys correct, one explanation fix

**Q0 Estates Management Scheme.** PIB, 25 November 2026: “Cabinet approves continuation
of Estates Management Scheme for Department of Posts with an outlay of Rs. 1,491 crore”.
The scheme is part of a combined Rs 2,632 crore package with the Postal Operations Scheme.

**Q1 Capex Support Scheme.** PIB, 4 November 2026: the Cabinet approved Rs 2,814 crore for
lithium and nickel processing. The explanation now repeats the Rs 2,814 crore total and the
FY 2026-27 to 2030-31 window; the old text tripped the year gate because the regex read
`814` inside `2,814` but the explanation only had `500` and `900`.

**Q2 Bhupen Hazarika centenary.** PIB and News On AIR, 29 November 2026: the closing
ceremony was held in New Delhi; the PM attended and delivered the 140th Mann Ki Baat.

No key changed.

## Verification

- Deep check: **0 OK, 0 ANSWER, 3 NOENTRY** (PIB/news sources, not Wikipedia).
- Gate: **PASS 3/0**; crosscheck **A0 C0 E0 F0**; removal **3 -> 3**.
