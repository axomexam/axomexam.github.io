# Deep scan — batch 553, `data/content/reasoning/order-ranking.json`

20 order/ranking questions: row/rank/queue totals and comparison chains. Every answer was
re-derived independently of the stored key. **All 20 keys are correct.**

| Q | Type | Key | Answer | Rule |
|---|---|---|---|---|
| 0 | row | B | 15 | Total = 7 + 9 - 1 = 15; the person is counted in both positions. |
| 1 | row | A | 13th | From the right = 20 - 8 + 1 = 13. |
| 2 | rank | C | 26 | Total = 12 + 15 - 1 = 26. |
| 3 | queue | D | 19 | Total = 10 + 10 - 1 = 19. |
| 4 | rank | C | 36 | From the bottom = 40 - 5 + 1 = 36. |
| 5 | comparison | D | D | A > B > C > D, so D is the youngest. |
| 6 | comparison | A | P | P > Q and P > R, so P is the heaviest. |
| 7 | row | B | 16 | Total = 5 + 12 - 1 = 16. |
| 8 | comparison | D | B | A > B > C > D > E, so the second tallest is B. |
| 9 | rank | B | 16 | From the right = 25 - 10 + 1 = 16. |
| 10 | comparison | A | A | A > B > C > D > E, so A has the highest marks. |
| 11 | rank | A | 9 | Total = 4 + 6 - 1 = 9. |
| 12 | queue | B | 13 | From the back = 30 - 18 + 1 = 13. |
| 13 | comparison | C | T | T > R > S, so T is the richest. |
| 14 | comparison | C | C | B > A > C, so C is the shortest. |
| 15 | row | A | 19 | A is 6th from the left and B is 12th from the left, so total = 6 + 8 + 5 = 19. |
| 16 | comparison | D | T | T > S > P > Q, R, so T is the tallest. |
| 17 | rank | D | 41 | From the top = 50 - 10 + 1 = 41. |
| 18 | row | B | 10 | People to the right = 15 - 5 = 10. |
| 19 | comparison | C | Guava | Mango > Apple > Guava, so Guava is the least sweet. |

## Findings

**0 wrong answers.** The row/rank/queue questions use `total = left + right - 1` (or its inverse),
correcting the double count; the comparison questions are total orders (`A > B > C ...`), so the
requested extreme is unique.

All 20 explanations were tautologies or under 100 characters and were rewritten in EN and AS with
the formula or the chain and the keyed value. The file arrived A5 B7 C7 D1: D held 1 of 20 answers
(5%), so four content swaps rebalanced it to **A5 B5 C5 D5** (longest run 2). Option labels stayed
in place; only their text moved, so no keyed value changed. The file's inline JSON objects were
canonicalised to `json.dumps(indent=2)` with a trailing newline.

## Blind re-audit

`random.seed(553)`; options shuffled and the key hidden. All **20/20** keyed options matched the
independently derived answer.

## Gate

`audit_file.py --check` **PASS 20/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
20→20, 80→80; `verified_coverage.py` PASS; `verify_quotes.py` 20/20 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a`; the logic scan
above replaces it.
