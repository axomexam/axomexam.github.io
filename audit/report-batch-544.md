# Batch 544 — `data/content/reasoning/image-analogy.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **9** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 9 |
| Questions already correct (no change) | 16 |
| Questions removed | **0** |

## Explanations rewritten

9 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | In the first two figures, the second figure is obta… | A small a square grows into a large a square (the size increases). So a medium a square will a… | A small square grows into a large square (the size increases). So a medium square will also grow into a large square. |
| 1 | In the first two figures, the second figure is obta… | A small an upward-pointing triangle grows into a large an upward-pointing triangle (the size i… | A small upward-pointing triangle grows into a large upward-pointing triangle (the size increases). So a medium upward-pointing tr… |
| 2 | In the first two figures, the second figure is obta… | A small a circle grows into a large a circle (the size increases). So a medium a circle will a… | A small circle grows into a large circle (the size increases). So a medium circle will also grow into a large circle. |
| 3 | In the first two figures, the second figure is obta… | A small a diamond grows into a large a diamond (the size increases). So a medium a diamond wil… | A small diamond grows into a large diamond (the size increases). So a medium diamond will also grow into a large diamond. |
| 4 | In the first two figures, the second figure is obta… | A small a pentagon grows into a large a pentagon (the size increases). So a medium a pentagon … | A small pentagon grows into a large pentagon (the size increases). So a medium pentagon will also grow into a large pentagon. |
| 5 | In the first two figures, the second figure is obta… | A small a hexagon grows into a large a hexagon (the size increases). So a medium a hexagon wil… | A small hexagon grows into a large hexagon (the size increases). So a medium hexagon will also grow into a large hexagon. |
| 6 | In the first two figures, the second figure is obta… | A large a square shrinks into a small a square (the size decreases). So a medium a square will… | A large square shrinks into a small square (the size decreases). So a medium square will also shrink to a small square. |
| 7 | In the first two figures, the second figure is obta… | A large a circle shrinks into a small a circle (the size decreases). So a medium a circle will… | A large circle shrinks into a small circle (the size decreases). So a medium circle will also shrink to a small circle. |
| 8 | In the first two figures, the second figure is obta… | A large a hexagon shrinks into a small a hexagon (the size decreases). So a medium a hexagon w… | A large hexagon shrinks into a small hexagon (the size decreases). So a medium hexagon will also shrink to a small hexagon. |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/image-analogy.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 544 (1-based question numbers)

Each option shows the first three analogy figures plus a candidate fourth. The
first three are identical across options, so only the candidate differs.

### Rule-by-rule result: 0 wrong keys

| Questions | Rule | Candidate check |
|---|---|---|
| Q1-Q9 | size grows or shrinks | candidate size equals the second figure's size |
| Q10-Q13 | dot count changes by a fixed step | candidate count = third count + step |
| Q14-Q15 | triangle rotated 180° | candidate direction is opposite the third |
| Q16-Q19 | line rotated 90° | candidate is the 90° partner |
| Q20-Q23 | side count changes by a fixed step | candidate has the predicted side count |
| Q24-Q25 | chevron rotated 90° clockwise | candidate direction is the predicted one |

Every keyed candidate matched the derived rule. The four candidate values are
distinct in every question, and the first three figures are the same in all
options.

### Explanation grammar fix

Q1-Q9 said "A small a square" and "A small an upward-pointing triangle". The
double article was removed in EN and AS, for example "A small square grows into
a large square" and "এটা সৰু বৰ্গ ডাঙৰ বৰ্গত পৰিণত হয়". No key changed.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **34/34 OK** (25 confirmed + 9 corrected) |
| independent rule scan | **25/25**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
