# Deep scan, batch 502 — average (42 questions)

One file, one chunk of 42. Every question was solved from its stem and then
recomputed from an independent formula; the key was never the starting point.

## Chunk 1 — Q1-Q42

- Keys: **42/42 correct** on both passes.
- Q1-Q4: plain mean (sum / count); Q4 is the inverse (total = mean × count).
- Q5, Q10, Q26: misread-value correction; the difference is divided by the count.
- Q6, Q7, Q18, Q28, Q34, Q40: joining, leaving or replacing a member; totals compared.
- Q8, Q14, Q20, Q35, Q42: weighted mean of groups; each group total recomputed.
- Q9: equal-distance average speed, harmonic mean 2×60×40/100 = 48; Q23 is the
  time-weighted case (100 + 210) / 5 = 62.
- Q12, Q19, Q21, Q30: runs or marks; new total minus old total.
- Q13, Q16, Q24, Q25, Q33, Q36, Q41: symmetry of consecutive terms or a known list.
- Q15, Q22, Q29, Q31, Q37, Q38, Q39: totals from a stated mean; Q31 includes 0.
- Q17: 2/3 of 30 students at 14, remainder at 17.
- Second-true option: **none**.
- Defects: **6 structural, 0 wrong keys**.

## The second pass: answer text inside the stem

`crosscheck.py` applies rule A only when the answer is longer than three
characters, so short numeric answers were never tested. A standalone-token search
found four stems that printed their own answer:

| Q | Answer | Stem before | Leak |
|---|---|---|---|
| Q2 | 35 | average of 25, 30, 35, 40, 45 | middle listed term |
| Q3 | 10 | average of the first 10 odd numbers | the count |
| Q11 | 28 | average of 5 numbers is 28 … | the stated average |
| Q41 | 11 | average of 3, 7, 11, 15, 19 | middle listed term |

All four stems were rebuilt so the answer is not printed, with the key, options
and position unchanged:

- Q2 15, 25, 40, 45, 50 → 175/5 = 35
- Q3 1, 3, 5, 7, 9, 11, 13, 15, 17, 19 → 100/10 = 10
- Q11 average 30, 20, 24, 36, 42 → 150 − 122 = 28
- Q41 3, 7, 13, 15, 17 → 55/5 = 11

A repeat token search over all 42 stems returns **no leak**.

## Q31 and Q42

- **Q31** Assamese stem `0 ো` → `0 টোও` (stray matra; English was already correct).
- **Q42** the average Rs 5000 was also the clerks' salary printed in the stem.
  Clerks became Rs 4200 and officers Rs 6600:
  `4×3000 + 6×4200 + 8×6600 = 90000`, `90000/18 = 5000`. Key and answer unchanged.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Positions: **A11 B11 C10 D10** (run 1), unchanged.
- Quotes **48/48** (42 rows + 6 corrected); coverage missing=[] extra=[].
- Blind **42/42** (seed 502; sample 25/25).
- `deep_check.py` assumes list options and raises `KeyError: 'a'` on this legacy
  dict schema; the arithmetic scan above is the deep check.
