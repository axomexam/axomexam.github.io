# Batch 543 — `data/content/reasoning/figure-matrix.json`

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
python3 audit/audit_file.py data/content/reasoning/figure-matrix.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 543 (1-based question numbers)

Q1-Q12 are dot-count matrices; Q13-Q25 are chevron-rotation matrices. In each
question the eight fixed cells determine the missing cell by the row step and
the column step stated in the explanation.

### Result: 0 wrong keys

- **Dots, Q1-Q12:** both the row increase and the column increase hold, and
  the predicted dot count equals the keyed candidate.
- **Chevrons, Q13-Q25:** both the row rotation and the column rotation hold,
  and the predicted direction equals the keyed candidate.
- **Options:** all four options share the same eight fixed cells, so only the
  candidate differs. The four candidate values are distinct in every question.
- **Positions:** A7 B6 C6 D6, already the target spread.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **25/25 OK** |
| independent matrix scan | **25/25**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
