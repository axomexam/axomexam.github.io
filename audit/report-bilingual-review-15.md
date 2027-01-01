# Batch bilingual-review-15 — `data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/problems-on-ages/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **102** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 101 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 101 | `question_en` | A father is 6 times as old as his son. After 6 years, he will be 3 times as old as his son. Find the son's pr… | A father is 4 times as old as his son. After 7 years, he will be 3 times as old as his son. What is the son’s… |
| 101 | `question_as` | এজন পিতাৰ বয়স পুত্ৰৰ 6 গুণ। 6 বছৰৰ পিছত তেওঁ পুত্ৰৰ 3 গুণ হ'ব। পুত্ৰৰ বৰ্তমান বয়স নিৰ্ণয় কৰা। | এজন পিতৃৰ বয়স পুত্ৰৰ বয়সৰ চাৰিগুণ। 7 বছৰৰ পিছত পিতৃৰ বয়স পুত্ৰৰ বয়সৰ তিনিগুণ হ’ব। পুত্ৰৰ বৰ্তমান বয়স কিম… |
| 101 | `options_en` | 6 / 12 / 4 / 24 | 12 years / 16 years / 14 years / 21 years |
| 101 | `options_as` | 6 / 12 / 4 / 24 | 12 বছৰ / 16 বছৰ / 14 বছৰ / 21 বছৰ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 101 | A father is 4 times as old as his son. After 7 year… | Let the son be s and the father 6s. After 6 years 6s + 6 equals 3 times s + 6, which leaves s … | If the son is x years old, both ages increase by seven, so 4x + 7 = 3(x + 7). Subtraction gives x = 14. For 12, 16 or 21 the two … |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/problems-on-ages/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
