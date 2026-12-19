# Batch 509 — `data/content/math/mixture-and-alligation.json`

## Summary

| | |
|---|---|
| Questions audited | **42** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 40 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 14 | `question_en` | A container has 24 litres of milk and water in the ratio 5 : 1. How much water must be added so that the rati… | A container has 30 litres of milk and water in the ratio 5 : 1. How much water must be added so that the rati… |
| 14 | `question_as` | এটা পাত্ৰত 24 লিটাৰ গাখীৰ আৰু পানী 5 : 1 অনুপাতত আছে। অনুপাত 5 : 2 হ'বলৈ কিমান পানী যোগ কৰিব লাগিব? | এটা পাত্ৰত 30 লিটাৰ গাখীৰ আৰু পানী 5 : 1 অনুপাতত আছে। অনুপাত 5 : 2 কৰিবলৈ কিমান পানী যোগ কৰিব লাগিব? |
| 14 | `correct` | a | d |
| 14 | `answer_en` | 4 litres | 5 litres |
| 14 | `answer_as` | 4 লিটাৰ | 5 লিটাৰ |
| 40 | `question_en` | A container has 45 litres of milk and water in the ratio 5 : 4. How many litres of milk must be added so that… | A container has 54 litres of milk and water in the ratio 5 : 4. How many litres of milk must be added so that… |
| 40 | `question_as` | এটা পাত্ৰত 45 লিটাৰ গাখীৰ আৰু পানী 5 : 4 অনুপাতত আছে। অনুপাত 3 : 2 হ'বলৈ কিমান লিটাৰ গাখীৰ যোগ কৰিব লাগিব? | এটা পাত্ৰত 54 লিটাৰ গাখীৰ আৰু পানী 5 : 4 অনুপাতত আছে। অনুপাত 3 : 2 কৰিবলৈ কিমান লিটাৰ গাখীৰ যোগ কৰিব লাগিব? |
| 40 | `correct` | b | c |
| 40 | `answer_en` | 5 litres | 6 litres |
| 40 | `answer_as` | 5 লিটাৰ | 6 লিটাৰ |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 14 | A container has 30 litres of milk and water in the … | Step-by-step: Step 1: Milk = 5/6 × 24 = 20 litres; water = 1/6 × 24 = 4 litres. Step 2: For ra… | Step-by-step: Milk = 5/6 × 30 = 25 litres; water = 1/6 × 30 = 5 litres. For ratio 5 : 2, required water = 2/5 × 25 = 10 litres. W… |
| 40 | A container has 54 litres of milk and water in the … | Step-by-step: Step 1: Milk = 5/9 × 45 = 25 litres; water = 4/9 × 45 = 20 litres. Step 2: For r… | Step-by-step: Milk = 5/9 × 54 = 30 litres; water = 4/9 × 54 = 24 litres. For ratio 3 : 2, milk = 3/2 × 24 = 36 litres. Milk to ad… |

## Verification

```
python3 audit/audit_file.py data/content/math/mixture-and-alligation.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 509 (question numbers below are 1-based)

Content defects: **2**, both rule-A leaks. **No key was wrong.**

### Every question solved — twice

All 42 were solved from the alligation rule, weighted means, replacement,
percentage dilution and ratio arithmetic. A second, independent pass recomputed
each answer with Python `Fraction` values from the stem's numbers and compared it
to the keyed option: **42/42**.

### Q15 and Q41 — the answer inside the total

| Q | Before | After |
|---|---|---|
| Q15 | 24 litres, 5 : 1 → 5 : 2; answer 4 litres (inside "24 litres") | 30 litres, 5 : 1 → 5 : 2; milk 25, water 5, add 5 litres |
| Q41 | 45 litres, 5 : 4 → 3 : 2; answer 5 litres (inside "45 litres") | 54 litres, 5 : 4 → 3 : 2; milk 30, water 24, add 6 litres |

Crosscheck caught both because the answer text was a substring of the given
total. No other short answer was a substring of a number with the same unit.

### Answer positions

The file was balanced at A11 B11 C10 D10; the two key changes give
**A10 B10 C11 D11**, run 2 — PASS. No rebalance was needed and no question or
option was removed.

### Source quote

Arithmetic settles every key. The method is quoted from the Wikipedia article
**Alligation**:

> Alligation is an old-fashioned and practical method of solving arithmetic
> problems related to mixtures of ingredients or materials.

`https://en.wikipedia.org/wiki/Alligation` — fetched with
`python3 audit/wp.py "Alligation" --grep "mixtures of ingredients"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 42/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A10 B10 C11 D11**, run 2 — PASS |
| `no_removal.py` | **42→42, 84→84** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **44/44 OK** (42 rows + 2 corrected) |
| independent recomputation | **42/42** |
| blind re-audit, seed 509 | **42/42** (option-shuffle uniqueness 42/42) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` still fails on the bank-wide parked claims; this file has
  no parked claim.
- `dup_answers.py` reports no group in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
