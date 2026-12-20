# Batch 606 — `data/current-affairs/environment-ecology/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **1** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which Indian company won the Earthshot Prize 2026 i… | Five winners were announced at the Earthshot Prize awards night held in Mumbai on 17 November … | Mahindra Last Mile Mobility won the Earthshot Prize 2026 in the Clean Our Air category for its electric three-wheeler push in Ind… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/environment-ecology/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — answer was right, explanation was silent

The key is correct. The sixth Earthshot Prize was held at the Jio World Convention Centre
in Mumbai on **17 November 2026**, and **Mahindra Last Mile Mobility** won the **Clean Our
Air** category for its electric three-wheeler work in India.

The five winners were:

| Category | Winner |
|---|---|
| Clean Our Air | **Mahindra Last Mile Mobility** |
| Protect and Restore Nature | Bhutan |
| Revive Our Oceans | Niue Ocean Wide Trust |
| Build a Waste-Free World | PFAS-Free France |
| Fix Our Climate | Ørsted |

Each receives **£1 million**. The old explanation named the date, venue, prize value and
the other four winners but never named Mahindra; the gate flagged it `en_off_topic`.
The rewrite now starts with the winner and category, so the explanation actually explains
the key. No answer, option or stem change was needed.

## Verification

- Wikipedia *Earthshot Prize*: “The ceremony was held on 17 November at the Jio World
  Convention Centre and hosted by Karan Johar.”
- Official Earthshot announcement, 17 November 2026: “2026 Earthshot Prize Winners Crowned.”
- BusinessLine, 18 November 2026: “Mahindra Last Mile Mobility wins 2026 Earthshot Prize
  for clean air.”
- Deep check: **1 OK, 0 ANSWER, 0 NOENTRY**.
- Quote check: **1 OK, 0 MISS**.
