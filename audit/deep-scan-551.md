# Deep scan — batch 551, `data/content/reasoning/mirror-images.json`

25 mirror-image questions. For each, the original `fig` was reflected across the vertical axis
(`x -> 100-x`, circles `cx -> 100-cx`) and every option was compared element by element
(polygon/polyline points in order, circle centre and radius). **The keyed option is the unique
horizontal mirror in all 25 questions.**

| Q | Key | Mirror match | Original | Water image | 180° rotation | Verdict |
|---|---|---|---|---|---|---|
| 0 | D | D | B | A | C | OK |
| 1 | B | B | C | A | D | OK |
| 2 | D | D | A | B | C | OK |
| 3 | C | C | D | B | A | OK |
| 4 | A | A | D | C | B | OK |
| 5 | D | D | B | C | A | OK |
| 6 | A | A | C | D | B | OK |
| 7 | C | C | B | D | A | OK |
| 8 | C | C | B | A | D | OK |
| 9 | D | D | B | C | A | OK |
| 10 | D | D | B | A | C | OK |
| 11 | D | D | B | A | C | OK |
| 12 | A | A | B | C | D | OK |
| 13 | D | D | A | C | B | OK |
| 14 | C | C | D | B | A | OK |
| 15 | A | A | C | B | D | OK |
| 16 | C | C | D | B | A | OK |
| 17 | D | D | A | C | B | OK |
| 18 | A | A | B | D | C | OK |
| 19 | B | B | D | C | A | OK |
| 20 | A | A | C | B | D | OK |
| 21 | C | C | A | D | B | OK |
| 22 | A | A | B | C | D | OK |
| 23 | C | C | B | A | D | OK |
| 24 | B | B | D | C | A | OK |

## Findings

**0 wrong answers.** In every question exactly one option equals the horizontal reflection and it
is the key. The other three options are always the original figure, the vertical (water) image and
the 180° rotation, so the distractors are well formed and all four figures are distinct. The
explanations name those roles correctly in all 25 cases.

Answer positions are A7 B3 C7 D8: B is 12% and D is 32%, the longest run is 3, so the file already
passes R16 and no rebalance was needed.

## Blind re-audit

`random.seed(551)`; the options were shuffled and the key hidden. The mirror was recomputed from
the original figure alone and picked the keyed option **25/25**.

## Gate

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
25→25, 100→100; `verified_coverage.py` PASS; `verify_quotes.py` 25/25 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a` and options are
figures; the geometry scan above is its replacement.
