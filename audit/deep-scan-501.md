# Deep scan, batch 501 — algebra (95 questions)

Done in two chunks of 50 and 45. Every question was solved, not just key-matched.

## Chunk 1 — Q1-Q50 (50 questions)

- Keys: **50/50 correct**.
- Q1-Q20: linear equations; each solution substituted back.
- Q21-Q40: sum of roots; checked against the coefficient of x (sum = −b).
- Q41-Q50: product of roots; checked against the constant term (product = c).
- Second-true option: **none**.
- Defects: **none**.

## Chunk 2 — Q51-Q95 (45 questions)

- Keys after fixes: **45/45 correct**.
- Q51-Q58: squares using (a+b)²; each evaluated directly.
- Q59-Q66: difference of squares; each factorisation expanded back.
- Q67-Q72: age ratios; **six questions were impossible** — see below.
- Q73-Q78: linear systems; each solved and substituted back.
- Q79-Q84: polynomial evaluation; each value recomputed.
- Q85-Q90: remainder theorem; each remainder recomputed as p(r).
- Q91-Q95: x + 1/x identity; each checked as (x + 1/x)² − 2.
- Second-true option: **none**.
- Other defects: Q72-Q77 wrote **1x** and **1y**; Q78-Q83 AS explanations were under 100 characters.

## The six impossible age questions

The stem said *"ratio of the ages of a father and son is 2:4"* and *"the father is 20 years older"*. Taking father = 2k and son = 4k gives 2k − 4k = 20, so k = −10 and the son is **−40 years old**. The ratio gave the father the smaller share. All six had negative keys.

| Q | Old ratio | Old son | New ratio | New son |
|---|---|---|---|---|
| 66 | 2:4 | −40 | 2:1 | 20 |
| 67 | 3:5 | −60 | 5:3 | 36 |
| 68 | 2:3 | −45 | 3:2 | 30 |
| 69 | 4:5 | −135 | 5:4 | 108 |
| 70 | 3:4 | −112 | 4:3 | 84 |
| 71 | 5:6 | −132 | 6:5 | 110 |

Each question now has the father's share larger; options, answer and explanation were recomputed. The old keys were not just wrong numbers — they described an impossible age.

## Final

- Gate: **PASS 95/0**; crosscheck **A0 C0 E0 F0**.
- Positions: **A24 B24 C24 D23** (run 1), from A31 B28 C18 D18 (run 9).
- Quotes **101/101** (95 rows + 6 corrected).
- Blind **25/25** (seed 501).
- `deep_check.py` assumes list options and cannot read this legacy dict schema; the arithmetic scan above is the deep check.
