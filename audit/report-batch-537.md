# Batch 537 — `data/content/reasoning/cube-and-dice.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 25 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/cube-and-dice.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 537 (1-based question numbers)

This file has **25 correct answer keys**. Every one was re-derived, not just
compared with the key.

### Dice views, Q1-Q17

Each view is a cube corner with three visible numbers (top, front, right).
The parser extracted all views, built an adjacency graph, and found the one
number not adjacent to the target. A second, stronger test assigned numbers to
the six cube axes in all 720 ways and checked that every view is a valid
oriented corner (right = top × front). Every question passed.

### Cube nets, Q18-Q25

Each figure is a cross net: a vertical strip of three squares and a horizontal
strip of four. The opposite pairs are top-bottom, left-right1 and centre-right2.
Every keyed opposite number matches.

### Options and positions

All 25 questions have four distinct numerals; the keyed numeral is preserved.
The file arrived **A9 B5 C4 D7** and was rebalanced to **A7 B6 C6 D6**.
No explanation needed changing because cube explanations name numbers, not
option letters.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; manual spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **25/25 OK** |
| independent dice/net scan | **25/25**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file. There were no duplicate figures.
