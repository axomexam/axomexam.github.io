# Batch 609 — `data/current-affairs/important-days-themes/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **3** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 1 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Constitution Day (Samvidhan Divas) is celebrated in… |  |  |
| 2 | Navy Day is celebrated in India on which date? | It marks the Indian Navy's missile boat attack on Karachi harbour during the 1971 war, an oper… | It marks the Indian Navy's missile boat attack on Karachi harbour during the 1971 war, an operation code-named Trident. Navy Day … |

## Verification

```
python3 audit/audit_file.py data/current-affairs/important-days-themes/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — three keys correct, two explanations silent

**Q0 Constitution Day** is **26 November**: Wikipedia's *Constitution Day (India)* page says
it is celebrated on that date to commemorate the adoption of the Constitution on
26 November 1949. **Q1 National Milk Day** marks **Dr Verghese Kurien's** birth anniversary;
the *Verghese Kurien* page gives his birth as 26 November 1921, and PIB/DD News mark the day
on 26 November 2026. **Q2 Navy Day** is **4 December**; the *Navy Day (India)* page ties it
to Operation Trident and the 1971 attack on Karachi harbour.

No key changed. The Assamese explanation of Q0 was a 95-character tautology and now closes
with the date; the English explanation of Q2 did not name 4 December and now does. Q1 was
already complete.

## Verification

- Deep check: **3 OK, 0 ANSWER, 0 NOENTRY**.
- Quote check: **3 OK, 0 MISS**.
- Gate: **PASS 3/0**; crosscheck **A0 C0 E0 F0**.
