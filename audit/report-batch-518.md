# Batch 518 — `data/content/math/simplification.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 50 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/math/simplification.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 518 (question numbers below are 1-based)

Content defects: **0**. This file needed no change.

### Every question solved — twice

All 50 were solved by BODMAS: brackets, powers, square and cube roots,
fractions, decimals, nested brackets, and one identity question
`(a+b)² − (a−b)² = 4ab`. A second, independent pass recomputed every answer and
compared it to the keyed option: **50/50**.

### Checks that would have caught a defect

| Check | Result |
|---|---|
| Every key re-solved from the expression | **50/50** |
| Answer printed in the stem | **0** |
| Duplicate option text | **0** |
| Explanation letter matches the key | **50/50** |
| Explanation mentions its answer | **50/50** |
| EN explanation ≥ 100 chars | **50/50** |
| AS explanation ≥ 100 chars | **50/50** |
| AS option gloss distinct | **50/50** |

The closest calls were Q11 (`1/2 × 3/5 ÷ 3/10 = 1`), Q25
(`5/6 ÷ 1/3 = 5/2`), Q37 (mixed fractions to `6/6 = 1`) and Q44
(`3/4 ÷ 9/16 × 3/4 = 1`); each was recomputed term by term.

### Answer positions

A13 B13 C12 D12, run 1 — PASS. No key changed and no question or option was
removed.

### Source quote

Arithmetic settles every key. The BODMAS convention is quoted from the
Wikipedia article **Order of operations**:

> is a collection of conventions about which arithmetic operations to perform first in order to evaluate a given mathematical expression

`https://en.wikipedia.org/wiki/Order_of_operations` — fetched with
`python3 audit/wp.py "Order of operations" --grep "perform first"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 50/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A13 B13 C12 D12**, run 1 — PASS |
| `no_removal.py` | **50→50, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **50/50 OK** (50 rows, 0 corrected) |
| independent recomputation | **50/50** |
| blind re-audit, seed 518 | **50/50** (option-shuffle uniqueness 50/50) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` reports no parked claim in this file.
- `dup_answers.py` reports no group in this file.
- `superlatives.py` reports no question in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
