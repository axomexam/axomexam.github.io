# Batch 502 — `data/content/math/average.json`

## Summary

| | |
|---|---|
| Questions audited | **42** |
| Questions corrected | **6** |
| — answer / options / question text fixed | 6 |
| — explanation rewritten | 5 |
| Questions already correct (no change) | 36 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `question_en` | Find the average of 25, 30, 35, 40 and 45. | Find the average of 15, 25, 40, 45 and 50. |
| 1 | `question_as` | 25, 30, 35, 40 আৰু 45 ৰ গড় নিৰ্ণয় কৰা। | 15, 25, 40, 45 আৰু 50 ৰ গড় নিৰ্ণয় কৰা। |
| 2 | `question_en` | What is the average of the first 10 odd numbers? | Find the average of 1, 3, 5, 7, 9, 11, 13, 15, 17 and 19. |
| 2 | `question_as` | প্ৰথম 10 টা অযুগ্ম সংখ্যাৰ গড় কিমান? | 1, 3, 5, 7, 9, 11, 13, 15, 17 আৰু 19 ৰ গড় নিৰ্ণয় কৰা। |
| 10 | `question_en` | The average of 5 numbers is 28. Four of them are 20, 24, 32 and 36. Find the fifth number. | The average of 5 numbers is 30. Four of them are 20, 24, 36 and 42. Find the fifth number. |
| 10 | `question_as` | 5 টা সংখ্যাৰ গড় 28। তাৰে চাৰিটা সংখ্যা 20, 24, 32 আৰু 36। পঞ্চম সংখ্যাটো নিৰ্ণয় কৰা। | 5 টা সংখ্যাৰ গড় 30। তাৰে চাৰিটা সংখ্যা 20, 24, 36 আৰু 42। পঞ্চম সংখ্যাটো নিৰ্ণয় কৰা। |
| 30 | `question_as` | 4 টা সংখ্যাৰ গড় 20। যদি ইয়াৰ লগত 0 ো অন্তৰ্ভুক্ত কৰা হয়, তেন্তে নতুন গড় কিমান? | 4 টা সংখ্যাৰ গড় 20। যদি ইয়াৰ লগত 0 টোও অন্তৰ্ভুক্ত কৰা হয়, তেন্তে নতুন গড় কিমান? |
| 40 | `question_en` | Find the average of 3, 7, 11, 15 and 19. | Find the average of 3, 7, 13, 15 and 17. |
| 40 | `question_as` | 3, 7, 11, 15 আৰু 19 ৰ গড় নিৰ্ণয় কৰা। | 3, 7, 13, 15 আৰু 17 ৰ গড় নিৰ্ণয় কৰা। |
| 41 | `question_en` | In an office, 4 peons have an average salary of Rs 3000, 6 clerks of Rs 5000 and 8 officers of Rs 6000. Find … | In an office, 4 peons have an average salary of Rs 3000, 6 clerks of Rs 4200 and 8 officers of Rs 6600. Find … |
| 41 | `question_as` | এটা কাৰ্যালয়ত 4 জন পিয়নৰ গড় দৰমহা 3000 টকা, 6 জন কেৰাণীৰ 5000 টকা আৰু 8 জন বিষয়াৰ 6000 টকা। সকলোৰে গড় দৰ… | এটা কাৰ্যালয়ত 4 জন পিয়নৰ গড় দৰমহা 3000 টকা, 6 জন কেৰাণীৰ 4200 টকা আৰু 8 জন বিষয়াৰ 6600 টকা। সকলোৰে গড় দৰ… |

## Explanations rewritten

5 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | Find the average of 15, 25, 40, 45 and 50. | Step-by-step: Formula: Average = Sum of numbers / Count. Step 1: Sum = 25 + 30 + 35 + 40 + 45 … | Step-by-step: Formula: Average = Sum of numbers / Count. Step 1: Sum = 15 + 25 + 40 + 45 + 50 = 175 Step 2: Count = 5 Step 3: Ave… |
| 2 | Find the average of 1, 3, 5, 7, 9, 11, 13, 15, 17 a… | Step-by-step: Formula: Average of first n odd numbers = n. Step 1: Here n = 10 Step 2: Average… | Step-by-step: Formula: Average of first n odd numbers = n. Step 1: The list is the first 10 odd numbers, so n = 10 Step 2: Averag… |
| 10 | The average of 5 numbers is 30. Four of them are 20… | Step-by-step: Formula: Missing number = Total sum − Sum of known numbers. Step 1: Total sum = … | Step-by-step: Formula: Missing number = Total sum − Sum of known numbers. Step 1: Total sum = 5 × 30 = 150 Step 2: Sum of four nu… |
| 40 | Find the average of 3, 7, 13, 15 and 17. | Step-by-step: Formula: Average = Sum of numbers / Count. Step 1: Sum = 3 + 7 + 11 + 15 + 19 = … | Step-by-step: Formula: Average = Sum of numbers / Count. Step 1: Sum = 3 + 7 + 13 + 15 + 17 = 55 Step 2: Count = 5 Step 3: Averag… |
| 41 | In an office, 4 peons have an average salary of Rs … | Step-by-step: Formula: Overall average = Total of all groups / Total number. Step 1: Total = 4… | Step-by-step: Formula: Overall average = Total of all groups / Total number. Step 1: Total = 4×3000 + 6×4200 + 8×6600 = 12000 + 2… |

## Verification

```
python3 audit/audit_file.py data/content/math/average.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 502 (question numbers below are 1-based)

The tool table numbers rows from 0, so its `1, 2, 10, 30, 40, 41` are **Q2, Q3,
Q11, Q31, Q41, Q42** here.

### Every question solved

All 42 were solved from the stem, then recomputed a second time from independent
formulas. **Wrong keys: 0.** No option set holds a second true value.

- plain mean: Q1 14, Q2 35, Q3 10, Q4 210 kg, Q41 11, Q25 50.5;
- misread-value correction: Q5 54, Q10 36, Q26 41;
- member joins/leaves/is replaced: Q6 35, Q7 28, Q18 28, Q28 22, Q34 26, Q40 46;
- weighted groups: Q8 38, Q14 54, Q20 61, Q35 50, Q42 Rs 5000;
- speeds: Q9 harmonic mean 2×60×40/100 = 48; Q23 time-weighted (100+210)/5 = 62;
- score/run targets: Q12 22, Q19 105, Q21 90, Q30 8;
- consecutive-term symmetry: Q13 9, Q16 49, Q24 22, Q33 32.5, Q36 5.6;
- totals from a mean: Q15 Rs 5000, Q22 6, Q29 Rs 1750, Q31 16, Q37 21, Q38 158, Q39 35;
- Q11 28, Q17 17, Q27 54.

### The deep re-scan: four answers printed in their stems

`crosscheck.py` implements rule A with `len(answer) > 3`, so a numeric answer of
three characters or fewer is skipped. That filter hid four real leaks. A second
pass searched every stem for its own answer as a standalone token:

| Q | Answer | Stem before | Why it leaked |
|---|---|---|---|
| Q2 | 35 | average of 25, 30, 35, 40, 45 | 35 was the middle listed term |
| Q3 | 10 | average of the first 10 odd numbers | 10 was the count printed in the stem |
| Q11 | 28 | average of 5 numbers is 28 … | the answer equalled the stated average |
| Q41 | 11 | average of 3, 7, 11, 15, 19 | 11 was the middle listed term |

Each stem was rebuilt so the answer is no longer printed, without changing the
key, the options or the position:

- **Q2** 15, 25, 40, 45, 50 → 175/5 = 35 (35 not in the list).
- **Q3** the ten odd numbers 1 to 19 are listed → 100/10 = 10 (10 not in the list).
- **Q11** average 30, four numbers 20, 24, 36, 42 → 150 − 122 = 28 (28 not in the stem).
- **Q41** 3, 7, 13, 15, 17 → 55/5 = 11 (11 not in the list).

After the rewrite a standalone-token search over all 42 stems returns **no leak**.

### Q31 — stray Assamese vowel sign

The Assamese stem read `0 ো` (a matra standing alone after a space). It now reads
`0 টোও`. The English stem was already correct, so only the `as` side changed.
Gate code: `LANG.as_stray_matra_question`.

### Q42 — the answer was printed in the stem

The stem listed the clerks' salary as Rs 5000 and the computed average was also
Rs 5000, so crosscheck rule A fired. The clerks' salary is now Rs 4200 and the
officers' Rs 6600:

    4×3000 + 6×4200 + 8×6600 = 12000 + 25200 + 52800 = 90000
    90000 / 18 = 5000

The answer is still Rs 5000 and the key stays on option (b). No option text changed.

### Source quote

Arithmetic settles every key. The definition form is quoted from the Wikipedia
article **Arithmetic mean**:

> The arithmetic mean of a set of observed data is equal to the sum of the
> numerical values of each observation, divided by the total number of observations.

`https://en.wikipedia.org/wiki/Arithmetic_mean` — fetched with
`python3 audit/wp.py "Arithmetic mean" --grep "sum of"` → FOUND.
The quote carries no `=` sign, so `verify_quotes.py` does not strip it.

### Format

The inherited file was compact (`"title": {"en": ...}` on one line), so
`FORMAT.serialization_differs` failed before any content edit. It was rewritten
with `json.dumps(indent=2)`, the same repair as batch 484. A semantic diff against
`52131d8850` confirms only Q2, Q3, Q11, Q31, Q41 and Q42 changed.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 42/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A11 B11 C10 D10**, run 1 — PASS |
| `no_removal.py` | **42→42, 84→84** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **48/48 OK** (42 rows + 6 corrected) |
| blind re-audit, seed 502 | **42/42** (25-question sample 25/25) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` still fails on the bank-wide parked claims
  (`verified-yandabo-ahom-fall.json` and others). `average.json` has no parked claim.
- `dup_answers.py` reports 50 bank-wide groups; none is in `average.json`.
- `coverage.py --check` reports a duplicate ledger for
  `economics/set-10.json`; both files are present at `HEAD`, so this predates the batch.
