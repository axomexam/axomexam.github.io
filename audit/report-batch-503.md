# Batch 503 — `data/content/math/boats-and-streams.json`

## Summary

| | |
|---|---|
| Questions audited | **42** |
| Questions corrected | **10** |
| — answer / options / question text fixed | 10 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 32 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 6 | `question_en` | A boat goes 12 km/h downstream and 8 km/h upstream. Find the speed of the stream. | A boat goes 14 km/h downstream and 10 km/h upstream. Find the speed of the stream. |
| 6 | `question_as` | এখন নাৱে সোঁতৰ দিশত 12 কি.মি./ঘণ্টা আৰু সোঁতৰ বিপৰীত দিশত 8 কি.মি./ঘণ্টা গতিত যায়। সোঁতৰ গতি নিৰ্ণয় কৰা। | এখন নাৱে সোঁতৰ দিশত 14 কি.মি./ঘণ্টা আৰু সোঁতৰ বিপৰীত দিশত 10 কি.মি./ঘণ্টা গতিত যায়। সোঁতৰ গতি নিৰ্ণয় কৰা। |
| 7 | `answer_as` | 3 : 2 | 3:2 |
| 9 | `answer_as` | 5 : 1 | 5:1 |
| 13 | `answer_as` | 4 : 1 | 4:1 |
| 19 | `answer_as` | 5 : 3 | 5:3 |
| 21 | `answer_as` | 3 : 1 | 3:1 |
| 25 | `answer_as` | 3 : 1 | 3:1 |
| 31 | `answer_as` | 2 : 1 | 2:1 |
| 33 | `answer_as` | 1 : 7 | 1:7 |
| 37 | `answer_as` | 2 : 1 | 2:1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 6 | A boat goes 14 km/h downstream and 10 km/h upstream… | Step-by-step: Formula: Stream speed = (D − U) ÷ 2. Step 1: Stream speed = (12 − 8) ÷ 2 Step 2:… | Step-by-step: Formula: Stream speed = (D − U) ÷ 2. Step 1: Stream speed = (14 − 10) ÷ 2 Step 2: = 4 ÷ 2 Step 3: = 2 km/h Therefor… |

## Verification

```
python3 audit/audit_file.py data/content/math/boats-and-streams.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 503 (question numbers below are 1-based)

The tool table numbers rows from 0, so its `6, 7, 9, 13, 19, 21, 25, 31, 33, 37`
are **Q7, Q8, Q10, Q14, Q20, Q22, Q26, Q32, Q34, Q38** here.

### Every question solved

All 42 were solved from the stem with `D = b + s`, `U = b − s`, `b = (D + U)/2`,
`s = (D − U)/2`, `time = distance / speed`, and for same-distance trips
`time_up / time_down = D / U`. **Wrong keys: 0**; no option set has a second true
value.

- downstream/upstream from b and s: Q1 12, Q2 8, Q5 40 km, Q16 12, Q28 4, Q40 12;
- b or s from D and U: Q6 10, Q7 2, Q14 4:1, Q15 8, Q19 15, Q26 3:1, Q27 14,
  Q31 3, Q38 2:1, Q39 20;
- time from speed and distance: Q3 3 h, Q4 5 h, Q17 2.5 h, Q29 4 h, Q41 5 h;
- distance from speed and time: Q18 30 km, Q30 20 km, Q42 42 km;
- same-distance time ratios: Q8 3:2, Q20 5:3, Q32 2:1;
- same-distance time equations: Q9 3, Q10 5:1, Q11 9, Q12 6, Q21 2, Q22 3:1,
  Q24 2, Q33 3, Q34 1:7, Q36 4;
- time-difference distances: Q13 16 km, Q25 24 km, Q37 48 km;
- 48 km in 3 h downstream and 6 h upstream: Q23 b = 12; 60 km: Q35 b = 15.

### Q7 — the answer sat inside a larger number

The stem read "12 km/h downstream and 8 km/h upstream", and the answer
"2 km/h" is a substring of "12 km/h", so `crosscheck.py` rule A fired. The data
was changed to 14 and 10 km/h:

    (14 − 10) / 2 = 2 km/h

The answer is still 2 km/h and the key stays on option (c).

### Nine ratio answers did not equal their options

`answer_as` carried `"3 : 2"` while the option read `"3:2"` in Q8, Q10, Q14, Q20,
Q22, Q26, Q32, Q34 and Q38. R47 requires the answer field to equal the option
text exactly, so each `answer_as` was set to the keyed option text. No option,
key or explanation changed.

### Source quote

Arithmetic settles every key. The relative-velocity form is quoted from the
Wikipedia article **Relative velocity**:

> the prescription for calculating relative velocity in this fashion is to add
> the two velocities.

`https://en.wikipedia.org/wiki/Relative_velocity` — fetched with
`python3 audit/wp.py "Relative velocity" --grep "relative velocity"` → FOUND.
The quote carries no `=` sign.

### Format

The inherited file was compact, so `FORMAT.serialization_differs` failed before
any content edit. It was rewritten with `json.dumps(indent=2)`, the batch-484
repair. A semantic diff against `HEAD` confirms only the ten questions above
changed.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 42/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | **A11 B11 C10 D10**, run 1 — PASS |
| `no_removal.py` | **42→42, 84→84** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **52/52 OK** (42 rows + 10 corrected) |
| blind re-audit, seed 503 | **42/42** (25-question sample 25/25) |
| `deep_check.py` | not applicable: dict options raise `KeyError: 'a'`; arithmetic scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` still fails on the bank-wide parked claims; this file has
  no parked claim.
- `dup_answers.py` reports no group in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.

## Double-check — verification rule (R15/R53)

The batch was re-checked after the fixes, not just re-gated.

- **Quote verbatim.** The raw `Relative velocity` page was fetched and the quote
  was found character-for-character:
  `... the prescription for calculating relative velocity in this fashion is to add the two velocities.`
  (`quote in body: True`). `verify_quotes.py` also passes 52/52.
- **Verified file integrity.** 42 confirmed rows, `q` 0-41 all unique; 10 corrected
  rows (`q` 6, 7, 9, 13, 19, 21, 25, 31, 33, 37); no `q: "all"`; every corrected
  row carries `source`, `quote` and `why`.
- **Independent second arithmetic pass.** All 42 answers were recomputed from the
  stems with a second method: `D = b+s`, `U = b−s`, `b = (D+U)/2`,
  `s = (D−U)/2`, same-distance `time_up/time_down = D/U`, and time-difference
  distances. **42/42**, no mismatch.
- **Answer/option exactness.** All 42 `a.en` and `a.as` fields equal the keyed
  option text exactly; no spaced ratio colon remains.
- **Explanation parity.** All 42 AS explanations mention the answer and stay at
  least 0.5× the English length. The D/U/b/s variables match the algebra
  precedent (87 of 95 AS explanations there also keep Latin variables).
- **Gates re-run after the check.** PASS 42/0, crosscheck A0 C0 E0 F0, positions
  A11 B11 C10 D10, no removal 42→42, coverage PASS, quotes 52/52.
- **New defects found by the double-check: 0.**
