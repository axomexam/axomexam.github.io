# Batch 623 — `data/current-affairs/sports/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **4** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 3 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `answer_en` | Gunjan (girls' 48 kg) and Lairenlakpam Ambekar Meetei (boys' 50 kg) | Gunjan (girls' 48 kg) and Ambekar Meetei (boys' 50 kg) |
| 1 | `answer_as` | গুঞ্জন (ছোৱালী 48 কেজি) আৰু লাইৰেনলাকপাম অম্বেকাৰ মিতেই (ল'ৰা 50 কেজি) | গুঞ্জন (ছোৱালী 48 কেজি) আৰু অম্বেকাৰ মিতেই (ল’ৰা 50 কেজি) |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | Who won India's first-ever boxing gold medals at th… | Both golds came at the Dakar 2026 Games and were India's first boxing gold medals at the Youth… | Gunjan and Lairenlakpam Ambekar Meetei won the two boxing golds at Dakar 2026, India’s first boxing gold medals at the Youth Olym… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/sports/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — four correct keys, one source-form trim

This small file was clean on facts. All four keys match the Dakar 2026 record.

- **Q0** — 10 medals (2 gold, 3 silver, 5 bronze), second-best after 2018's 13.
- **Q1** — Gunjan and Ambekar Meetei won India's first Youth Olympic boxing golds.
- **Q2** — Dhinidhi Desinghu took bronze in the 100 m and 200 m freestyle.
- **Q3** — Tanvi Patri won badminton silver, the first Youth Olympics medal by an Indian woman.

The only edit was Q1: the key now uses **Ambekar Meetei**, the form used by the cited
source, while the explanation keeps the full name **Lairenlakpam Ambekar Meetei**.

## Verification

- Gate: **PASS 4/0**; crosscheck **A0 C0 E0 F0**; removal **4 -> 4**.
- Deep check: **4 OK, 0 ANSWER, 0 NOENTRY**; quote check **4 OK, 0 MISS/ERR**.
