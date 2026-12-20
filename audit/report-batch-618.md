# Batch 618 — `data/current-affairs/obituaries/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **1** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `answer_en` | 80 | 83 |
| 0 | `answer_as` | 80 বছৰ | 83 বছৰ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Veteran Telugu actor and producer Giribabu, who die… | He died in Hyderabad on 14 November 2026 after a prolonged illness. Over five decades he acted… | Giri Babu was born on 8 June 1943 and died in Hyderabad on 14 November 2026, which made him 83. Over five decades he acted in mor… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/obituaries/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — the age was wrong

Giri Babu was born on **8 June 1943** and died in Hyderabad on **14 November 2026**, so he
was **83**, not 80. Some reports said 80; the Wikipedia biography and the birth/death dates
settle the age at 83. The answer and explanation now say 83.

## Verification

- Deep check: **1 OK, 0 ANSWER, 0 NOENTRY** (Wikipedia page).
- Gate: **PASS 1/0**; crosscheck **A0 C0 E0 F0**; removal **1 -> 1**.
