# Batch 521 — `data/content/math/time-and-work.json`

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
| 19 | `question_en` | A can do a work in 12 days and B in 18 days. They work together for 4 days, then A leaves. In how many days w… | A can do a work in 12 days and B in 30 days. They work together for 4 days, then A leaves. In how many days w… |
| 19 | `question_as` | A লোকে 12 দিনত আৰু B লোকে 18 দিনত এটা কাম কৰিব পাৰে। তেওঁলোকে 4 দিন একেলগে কাম কৰে, তাৰ পিছত A এৰি যায়। বাকী… | A এটা কাম 12 দিনত আৰু B 30 দিনত কৰিব পাৰে। তেওঁলোকে 4 দিন একেলগে কাম কৰাৰ পিছত A আঁতৰি যায়। B ৱে বাকী কাম কি… |
| 19 | `answer_en` | 8 days | 16 days |
| 19 | `answer_as` | 8 দিন | 16 দিন |
| 19 | `options_en` | 6 days / 10 days / 9 days / 8 days | 6 days / 10 days / 9 days / 16 days |
| 19 | `options_as` | 6 দিন / 10 দিন / 9 দিন / 8 দিন | 6 দিন / 10 দিন / 9 দিন / 16 দিন |
| 25 | `question_en` | 12 men can do a work in 18 days. How many additional men are required to finish it in 9 days? | 12 men can do a work in 18 days. How many additional men are required to finish it in 12 days? |
| 25 | `question_as` | 12 জন মানুহে 18 দিনত এটা কাম কৰিব পাৰে। 9 দিনত শেষ কৰিবলৈ আৰু কিমান মানুহৰ প্ৰয়োজন? | 12 জন মানুহে এটা কাম 18 দিনত কৰিব পাৰে। 12 দিনত শেষ কৰিবলৈ কিমান অতিৰিক্ত মানুহ লাগিব? |
| 25 | `correct` | c | d |
| 25 | `answer_en` | 12 men | 6 men |
| 25 | `answer_as` | 12 জন | 6 জন |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 19 | A can do a work in 12 days and B in 30 days. They w… | Step-by-step: Formula: Total work = LCM(12, 18) = 36 units. Step 1: A = 3, B = 2; together = 5… | Formula: Total work = LCM(12, 30) = 60 units. Step 1: A = 5, B = 2; together = 7 per day Step 2: In 4 days, work done = 28, remai… |
| 25 | 12 men can do a work in 18 days. How many additiona… | Step-by-step: Formula: M1 × D1 = M2 × D2. Step 1: Total work = 12 × 18 = 216 man-days Step 2: … | Formula: M1 × D1 = M2 × D2. Step 1: Total work = 12 × 18 = 216 man-days Step 2: Men needed = 216/12 = 18 Step 3: Additional = 18 … |

## Verification

```
python3 audit/audit_file.py data/content/math/time-and-work.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 521 (question numbers below are 1-based)

Content defects: **2**, both rule-A leaks. The file also failed the format gate
and was rewritten in canonical form. **No key was wrong.**

### Every question solved — twice

All 42 were solved from their work-rate formulas: fractions of work, combined
time, three workers, efficiency ratios, men-days, alternate days, wages and work
left after a worker leaves. A second, independent pass recomputed every answer
from the formulas and compared it to the keyed option: **42/42**.

### Q20 — the answer was a substring of the stem

The answer was 8 days and the stem said B takes 18 days; "8 days" sits inside
"18 days". The question now uses A 12 days and B 30 days, so B alone takes
16 days. Nothing about the method changed.

### Q26 — the answer was the starting workforce

"12 men can do a work in 18 days. How many additional men are needed to finish
in 9 days?" gave 12, which is printed in the stem. The work now has to finish in
12 days, so the answer is 6 additional men.

### Format

The file stored nested objects inline. The format gate expects the canonical
`json.dumps(indent=2)` serialisation, so the file was rewritten. No question,
option or answer changed in that rewrite.

### Answer positions

A12 B11 C10 D9, run 1 — already balanced. Q26 moved from C to D, giving
A12 B11 C9 D10, still balanced. No rebalance was needed.

### Source quote

The work-rate method is quoted from the Wikipedia article **Unitary method**:

> in elementary algebra, the unitary method is a problem-solving technique taught to students as a method for solving word problems involving proportionality and units of measurement

`https://en.wikipedia.org/wiki/Unitary_method` — fetched with
`python3 audit/wp.py "Unitary method" --grep "problem-solving technique"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 42/0** (format fixed) |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A12 B11 C9 D10**, run 1 — PASS |
| `no_removal.py` | **42→42, 84→84** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **44/44 OK** (42 rows + 2 corrected) |
| formula recomputation | **42/42** |
| blind re-audit, seed 521 | **42/42** (option-shuffle uniqueness 42/42) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; formula scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` reports no parked claim in this file.
- `dup_answers.py` reports no group in this file.
- `superlatives.py` reports no question in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
