# Batch 511 — `data/content/math/partnership.json`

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
| 5 | `question_en` | A, B and C invest Rs 12000, Rs 18000 and Rs 30000 respectively. The total profit is Rs 15000. Find A's share. | A, B and C invest Rs 12000, Rs 18000 and Rs 36000 respectively. The total profit is Rs 16500. Find A's share. |
| 5 | `question_as` | A, B আৰু C-য়ে ক্ৰমে 12000 টকা, 18000 টকা আৰু 30000 টকা বিনিয়োগ কৰে। মুঠ লাভ 15000 টকা। A-ৰ অংশ নিৰ্ণয় কৰা। | A, B আৰু C এ ক্ৰমে 12000 টকা, 18000 টকা আৰু 36000 টকা বিনিয়োগ কৰে। মুঠ লাভ 16500 টকা। A ৰ লাভৰ অংশ নিৰ্ণয় ক… |
| 11 | `question_en` | A starts a business with Rs 12000. B joins after 6 months. Their profit ratio is 2 : 1. Find B's capital. | A starts a business with Rs 12000. B joins after 6 months. Their profit ratio is 3 : 1. Find B's capital. |
| 11 | `question_as` | A-য়ে 12000 টকাৰে এটা ব্যৱসায় আৰম্ভ কৰে। 6 মাহৰ পিছত B-য়ে যোগ দিয়ে। তেওঁলোকৰ লাভৰ অনুপাত 2 : 1। B-ৰ মূলধন … | A এ 12000 টকাৰে ব্যৱসায় আৰম্ভ কৰে। 6 মাহৰ পিছত B যোগ দিয়ে। তেওঁলোকৰ লাভৰ অনুপাত 3 : 1। B ৰ মূলধন নিৰ্ণয় কৰ… |
| 11 | `correct` | d | b |
| 11 | `answer_en` | Rs 12000 | Rs 8000 |
| 11 | `answer_as` | 12000 টকা | 8000 টকা |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 5 | A, B and C invest Rs 12000, Rs 18000 and Rs 36000 r… | Step-by-step: Formula: Profit shared in ratio of (capital × time). Step 1: Capital ratio = 120… | Step-by-step: Capital ratio = 12000 : 18000 : 36000 = 2 : 3 : 6. Total parts = 2 + 3 + 6 = 11. A's share = (2/11) × 16500 = 3000.… |
| 11 | A starts a business with Rs 12000. B joins after 6 … | Step-by-step: Formula: Profit shared in ratio of (capital × time). Step 1: A's capital × time … | Step-by-step: A's capital × time = 12000 × 12 = 144000. Let B's capital be x. B invests for 12 − 6 = 6 months, so B's total = 6x.… |

## Verification

```
python3 audit/audit_file.py data/content/math/partnership.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 511 (question numbers below are 1-based)

Content defects: **2**, both rule-A leaks. **No key was wrong.**

### Every question solved — twice

All 42 were solved from capital × time ratios: simple shares, three partners,
joining and leaving, working and sleeping partners, loss sharing, missing capital
and missing period. A second, independent pass recomputed each answer and
compared it to the keyed option: **42/42**.

### Q6 and Q12 — the answer in the stem

| Q | Before | After |
|---|---|---|
| Q6 | C invests Rs 30000; answer Rs 3000 is a prefix of that number | C invests Rs 36000, profit Rs 16500; A gets (2/11) × 16500 = Rs 3000 |
| Q12 | profit ratio 2 : 1; answer Rs 12000 is the given A capital | ratio 3 : 1; B invests 6 months, B capital = 48000/6 = Rs 8000 |

For Q12 the old ratio forced B's capital to equal A's capital, so the answer was
always printed. Changing the ratio to 3 : 1 breaks that coincidence.

### Answer positions

A11 B11 C10 D10 → **A11 B12 C10 D9**, run 1 — PASS. No rebalance was needed and
no question or option was removed.

### Source quote

Arithmetic settles every key. The partnership form is quoted from the Wikipedia
article **Partnership**:

> A partnership is an agreement where parties agree to cooperate to advance their
> mutual interests.

`https://en.wikipedia.org/wiki/Partnership` — fetched with
`python3 audit/wp.py "Partnership" --grep "cooperate to advance"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 42/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A11 B12 C10 D9**, run 1 — PASS |
| `no_removal.py` | **42→42, 84→84** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **44/44 OK** (42 rows + 2 corrected) |
| independent recomputation | **42/42** |
| blind re-audit, seed 511 | **42/42** (option-shuffle uniqueness 42/42) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` still fails on the bank-wide parked claims; this file has
  no parked claim.
- `dup_answers.py` reports no group in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
