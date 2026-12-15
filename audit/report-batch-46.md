# Batch 46 — `data/content/gk/bihu-festival.json`

## Summary

| | |
|---|---|
| Questions audited | **4** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 1 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `answer_en` | Bohag Bihu (Rongali Bihu) | Bohag Bihu (Rongali) |
| 1 | `answer_as` | বহাগ বিহু (ৰঙালী বিহু) | বহাগ বিহু (ৰঙালী) |
| 2 | `answer_en` | Magh Bihu (Bhogali Bihu) | Magh Bihu (Bhogali) |
| 2 | `answer_as` | মাঘ বিহু (ভোগালী বিহু) | মাঘ বিহু (ভোগালী) |
| 3 | `question_en` | Which Bihu is called 'Kongali' and is observed at the time of transplantation of paddy? | Which Bihu is called 'Kongali' and is observed when the paddy is in the growing stage and the granaries are a… |
| 3 | `question_as` | কোনটো বিহুক 'কঙালী' বোলা হয় আৰু ধান ৰোৱা সময়ত পালন কৰা হয়? | কোনটো বিহুক 'কঙালী' বোলা হয় আৰু যি সময়ত ধান বাঢ়ি থকা অৱস্থাত থাকে আৰু ভঁৰাল প্ৰায় খালী থাকে? |
| 3 | `answer_en` | Kati Bihu (Kongali Bihu) | Kati Bihu (Kongali) |
| 3 | `answer_as` | কাতি বিহু (কঙালী বিহু) | কাতি বিহু (কঙালী) |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 3 | Which Bihu is called 'Kongali' and is observed when… | Kati Bihu, called Kongali (meaning poor) Bihu, falls in mid-October when paddy is transplanted… | Kati Bihu, called Kongali (meaning poor) Bihu, falls in mid-October when the paddy is still growing and the granaries are almost … |

## Verification

```
python3 audit/audit_file.py data/content/gk/bihu-festival.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
