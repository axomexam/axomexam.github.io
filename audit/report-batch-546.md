# Batch 546 — `data/content/reasoning/image-series.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 23 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 8 | Study the sequence of figures and select the figure… | The triangles point alternately up and down, so the next triangle points up. | The triangles point alternately up and down: up, down, up, down. The fifth triangle must therefore point up again, matching the f… |
| 9 | Study the sequence of figures and select the figure… | The triangles point alternately down and up, so the next triangle points down. | The triangles point alternately down and up: down, up, down, up. The fifth triangle must therefore point down again, matching the… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/image-series.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 546 (1-based question numbers)

Each option contains the sequence plus a candidate last figure. The sequence
rule was re-derived and applied to the next term.

| Questions | Rule | Keyed next figure |
|---|---|---|
| Q1-Q8 | alternating triangle/square, etc. | first figure's shape |
| Q9-Q10 | alternating up/down triangle | first direction |
| Q11-Q18 | alternating oval/square/circle/pentagon/hexagon | first figure's shape |
| Q19 | sides 3, 4, 5 | hexagon (6) |
| Q20 | sides 4, 5, 6 | heptagon (7) |
| Q21 | sides 6, 5, 4 | triangle (3) |
| Q22 | dots 1, 2, 3 | 4 dots |
| Q23 | dots 2, 3, 4 | 5 dots |
| Q24 | chevron right, down, left | up |
| Q25 | chevron right, up, left | down |

### Result: 0 wrong keys

Only Q9 and Q10 had short English explanations (77 and 81 characters). Both
were expanded with the four listed terms; no key changed. Spread A7 B6 C6 D6 was
already the target.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **27/27 OK** (25 confirmed + 2 corrected) |
| independent series scan | **25/25**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
