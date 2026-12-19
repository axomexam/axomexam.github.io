# Batch 506 — `data/content/math/lcm-and-hcf.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **7** |
| — answer / options / question text fixed | 7 |
| — explanation rewritten | 5 |
| Questions already correct (no change) | 43 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 10 | `answer_en` | 180 seconds | 180 |
| 10 | `answer_as` | 180 ছেকেণ্ড | 180 |
| 14 | `options_en` | 42 and 56 / 30 and 40 / 36 and 48 / 24 and 32 | 42 and 56 / 30 and 40 / 21 and 28 / 24 and 32 |
| 14 | `options_as` | 42 আৰু 56 / 30 আৰু 40 / 36 আৰু 48 / 24 আৰু 32 | 42 আৰু 56 / 30 আৰু 40 / 21 আৰু 28 / 24 আৰু 32 |
| 20 | `correct` | a | c |
| 28 | `question_en` | A rectangular room is 4 m 40 cm wide and 5 m 60 cm long. What is the side of the largest square tile that can… | A rectangular room is 4 m 20 cm wide and 5 m 40 cm long. What is the side of the largest square tile that can… |
| 28 | `question_as` | এটা আয়তাকাৰ কোঠাৰ প্ৰস্থ 4 মি 40 ছেমি আৰু দীঘ 5 মি 60 ছেমি। মজিয়াখন অবিকল ঢাকিব পৰা বৃহত্তম বৰ্গ টাইলৰ বাহু… | এটা আয়তাকাৰ কোঠাৰ প্ৰস্থ 4 মি 20 ছেমি আৰু দীঘ 5 মি 40 ছেমি। মজিয়া সম্পূৰ্ণৰূপে ঢাকিব পৰা বৃহত্তম বৰ্গ টাইলৰ… |
| 28 | `correct` | a | c |
| 28 | `answer_en` | 40 cm | 60 cm |
| 28 | `answer_as` | 40 ছেমি | 60 ছেমি. |
| 28 | `options_as` | 40 ছেমি / 20 ছেমি / 60 ছেমি / 35 ছেমি | 40 ছেমি. / 20 ছেমি. / 60 ছেমি. / 35 ছেমি. |
| 37 | `question_en` | The HCF and LCM of two numbers are 6 and 84. If the numbers are in the ratio 2:3, find the numbers. | The HCF and LCM of two numbers are 6 and 36. If the numbers are in the ratio 2:3, find the numbers. |
| 37 | `question_as` | দুটা সংখ্যাৰ গ.সা.গু. 6 আৰু ল.সা.গু. 84। সংখ্যা দুটা 2:3 অনুপাতত থাকিলে নিৰ্ণয় কৰা। | দুটা সংখ্যাৰ গ.সা.গু. আৰু ল.সা.গু. ক্ৰমে 6 আৰু 36। সংখ্যা দুটাৰ অনুপাত 2:3 হ'লে সংখ্যা দুটা নিৰ্ণয় কৰা। |
| 37 | `correct` | b | c |
| 38 | `correct` | c | a |
| 43 | `answer_en` | HCF = 4, LCM = 144 | 4 and 144 |
| 43 | `answer_as` | গ.সা.গু. = 4, ল.সা.গু. = 144 | 4 আৰু 144 |

## Explanations rewritten

5 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 14 | Two numbers are in the ratio 3:4 and their LCM is 8… | Step-by-step: Let the numbers be 3x and 4x. Step 1: LCM of 3x and 4x = 12x Step 2: 12x = 84 → … | Step-by-step: Let the numbers be 3x and 4x. Their LCM is 12x. Step 1: 12x = 84 → x = 7. Step 2: Numbers = 3×7 = 21 and 4×7 = 28. … |
| 20 | Find the greatest number that divides 76, 116 and 1… | Step-by-step: Method: Subtract the remainder from each number. Step 1: 76−1 = 75; 116−1 = 115;… | Step-by-step: Method: Subtract the remainder from each number. Step 1: 76−1 = 75; 116−1 = 115; 196−1 = 195 Step 2: 75 = 3 × 5²; 1… |
| 28 | A rectangular room is 4 m 20 cm wide and 5 m 40 cm … | Step-by-step: Concept: The largest tile side = HCF of length and breadth (in cm). Step 1: Leng… | Step-by-step: The largest tile side is the HCF of the length and breadth in cm. Length = 5 m 40 cm = 540 cm; breadth = 4 m 20 cm … |
| 37 | The HCF and LCM of two numbers are 6 and 36. If the… | Step-by-step: Let numbers be 2x and 3x; HCF = x = 6. Step 1: Numbers = 2×6 = 12 and 3×6 = 18 S… | Step-by-step: Let the numbers be 2x and 3x, so their HCF is x = 6. Step 1: Numbers = 2×6 = 12 and 3×6 = 18. Step 2: Check: LCM of… |
| 38 | Find the greatest number that divides 58, 78 and 10… | Step-by-step: Method: Subtract remainder 3 from each. Step 1: 58−3 = 55; 78−3 = 75; 108−3 = 10… | Step-by-step: Method: Subtract remainder 3 from each. Step 1: 58−3 = 55; 78−3 = 75; 108−3 = 105 Step 2: 55 = 5×11; 75 = 3×5²; 105… |

## Verification

```
python3 audit/audit_file.py data/content/math/lcm-and-hcf.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 506 (question numbers below are 1-based)

The tool table numbers rows from 0. Content defects: **7**, of which **4 are
wrong keys**.

### Every question solved

All 50 were solved from prime factorisation, the division method, the
product = HCF × LCM relation, remainder patterns and the ratio method. The four
wrong keys were:

| Q | Stem | Correct | Keyed |
|---|---|---|---|
| Q15 | ratio 3:4, LCM 84 | 21 and 28 (12x = 84, x = 7) | 36 and 48 — the correct pair was not even an option |
| Q21 | HCF of 75, 115, 195 (after subtracting 1) | 5 | 15 |
| Q38 | HCF 6, ratio 2:3, LCM stated as 84 | 12 and 18; their LCM is 36, so the stated LCM was wrong | 24 and 36 |
| Q39 | HCF of 55, 75, 105 (after subtracting 3) | 5 | 15 |

Fixes: Q15 option (c) became 21 and 28; Q21 key moved to (c) 5; Q38's LCM
became 36 and the key moved to (c) 12 and 18 (6 × 36 = 216 = 12 × 18); Q39 key
moved to (a) 5.

### Q29 — rule A inside a mixed unit

The room was 4 m 40 cm by 5 m 60 cm, so the answer "40 cm" was printed inside
"4 m 40 cm". The room is now 4 m 20 cm by 5 m 40 cm:

    540 = 2² × 3³ × 5, 420 = 2² × 3 × 5 × 7, HCF = 2² × 3 × 5 = 60 cm

### Answer fields

Q11 read "180 seconds" against the option "180"; Q44 read "HCF = 4, LCM = 144"
against "4 and 144". Both now equal the keyed option text (R47).

### Answer positions

The file was balanced at A13 B13 C12 D12; the four key fixes moved two answers
to C and one to A, giving **A12 B12 C14 D12**, run 1 — PASS. No rebalance was
needed and no question or option was removed.

### Source quote

Arithmetic settles every key. The definition is quoted from the Wikipedia
article **Least common multiple**:

> is the smallest positive integer that is divisible by both a and b

`https://en.wikipedia.org/wiki/Least_common_multiple` — fetched with
`python3 audit/wp.py "Least common multiple" --grep "smallest positive"` → FOUND.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 50/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A12 B12 C14 D12**, run 1 — PASS |
| `no_removal.py` | **50→50, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **57/57 OK** (50 rows + 7 corrected) |
| blind re-audit, seed 506 | **50/50** (25-question sample 25/25) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` still fails on the bank-wide parked claims; this file has
  no parked claim.
- `dup_answers.py` reports no group in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
