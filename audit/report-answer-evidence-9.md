# Batch answer-evidence-9 — `data/exam-mock-sets/adre-grade-3/set-6.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 149 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 46 | `question_en` | Which is the largest island of India in the Arabian Sea? | Which island of Lakshadweep covers about 4.90 square kilometres, making it the largest in the group by land a… |
| 46 | `question_as` | আৰব সাগৰত ভাৰতৰ আটাইতকৈ ডাঙৰ দ্বীপ কোনটো? | প্ৰায় 4.90 বৰ্গ কিলোমিটাৰ মাটিকালিৰে লাক্ষাদ্বীপৰ কোনটো দ্বীপ মাটিকালিৰ ফালৰ পৰা দ্বীপপুঞ্জটোৰ ভিতৰত সৰ্ববৃহ… |
| 46 | `options_en` | Kavaratti / Lakshadweep / Minicoy / Bangaram | Kavaratti / Lakshadweep / Andrott / Bangaram |
| 46 | `options_as` | কাভাৰত্তী / লাক্ষাদ্বীপ / মিনিকয় / বাংগাৰম | কাভাৰত্তী / লাক্ষাদ্বীপ / আন্দ্ৰোত্ত / বাংগাৰম |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 46 | Which island of Lakshadweep covers about 4.90 squar… | Minicoy is the largest single island of Lakshadweep in the Arabian Sea, so the keyed option Mi… | Andrott has the largest land area in this island group. Lakshadweep names the entire archipelago, while Kavaratti is its capital.… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-3/set-6.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
