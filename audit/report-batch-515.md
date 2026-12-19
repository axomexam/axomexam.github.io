# Batch 515 — `data/content/math/profit-and-loss.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 49 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 47 | `question_en` | Find the selling price when CP = Rs 1500, gain = 12%. | Find the selling price when CP = Rs 800, gain = 12%. |
| 47 | `question_as` | ক্ৰয়মূল্য 1500 টকা, লাভ 12% হ'লে বিক্ৰীমূল্য নিৰ্ণয় কৰা। | CP = 800 টকা, লাভ = 12% হ'লে বিক্ৰয় মূল্য নিৰ্ণয় কৰা। |
| 47 | `correct` | d | c |
| 47 | `answer_en` | Rs 1680 | Rs 896 |
| 47 | `answer_as` | 1680 টকা | 896 টকা |
| 47 | `options_en` | Rs 1650 / Rs 1700 / Rs 1600 / Rs 1680 | Rs 850 / Rs 880 / Rs 896 / Rs 920 |
| 47 | `options_as` | 1650 টকা / 1700 টকা / 1600 টকা / 1680 টকা | 850 টকা / 880 টকা / 896 টকা / 920 টকা |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 47 | Find the selling price when CP = Rs 800, gain = 12%. | Step-by-step: Formula: SP = CP × (100 + gain%)/100. Step 1: SP = 1500 × 112/100 Step 2: = 15 ×… | Step-by-step: Formula: SP = CP × (100 + gain%)/100. Step 1: SP = 800 × 112/100 Step 2: = 8 × 112 = 896 Therefore, the correct opt… |

## Verification

```
python3 audit/audit_file.py data/content/math/profit-and-loss.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 515 (question numbers below are 1-based)

Content defects: **1**, a year-check false positive. **No key was wrong.**

### Every question solved — twice

All 50 were solved from the profit-and-loss formulas: CP, SP, profit and loss
percent, discount, marked price, successive discounts, equal-SP gain and loss,
articles bought and sold in different counts, and mixtures. A second, independent
pass recomputed every answer and compared it to the keyed option: **50/50**.

### Q48 — four-digit amounts read as years

The question was "CP = Rs 1500, gain = 12%" and the answer Rs 1680. The year
check treats any 3- or 4-digit number as a year, so it read 1500 and 1680 as two
different years and reported `C. stem year vs answer year` and
`EXPL.en_year_conflict`. The numbers are money, not years. The question now uses
CP Rs 800 and answer Rs 896, both outside the year-like range, with options
Rs 850, Rs 880, Rs 896 and Rs 920.

This is a false positive in the checker, but the cleanest fix is to keep money
questions out of the four-digit year range.

### Answer positions

A13 B13 C12 D12 → **A13 B13 C13 D11**, run 2 — PASS. No key was wrong and no
question or option was removed.

### Source quote

Arithmetic settles every key. The profit form is quoted from the Wikipedia
article **Profit (accounting)**:

> is an income distributed to the owner in a profitable market production process

`https://en.wikipedia.org/wiki/Profit_(accounting)` — fetched with
`python3 audit/wp.py "Profit (accounting)" --grep "income distributed"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 50/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A13 B13 C13 D11**, run 2 — PASS |
| `no_removal.py` | **50→50, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **51/51 OK** (50 rows + 1 corrected) |
| independent recomputation | **50/50** |
| blind re-audit, seed 515 | **50/50** (option-shuffle uniqueness 50/50) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` reports no parked claim in this file.
- `dup_answers.py` reports no group in this file.
- `superlatives.py` reports no question in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
