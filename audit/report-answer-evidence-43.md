# Batch answer-evidence-43 — `data/current-affairs/rankings-reports-indices/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **170** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 169 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 40 | `question_en` | What is India's rank in the Climate Change Performance Index (CCPI) published by Germanwatch? | What was India's rank in the Climate Change Performance Index (CCPI) 2024? |
| 40 | `question_as` | জাৰ্মানৱাটছে প্ৰকাশ কৰা জলবায়ু পৰিৱৰ্তন প্ৰদৰ্শন সূচকত (CCPI) ভাৰতৰ স্থান কিমান? | জলবায়ু পৰিৱৰ্তন প্ৰদৰ্শন সূচকাংকৰ 2024 চনৰ সংস্কৰণত ভাৰতৰ স্থান কিমান আছিল? |
| 40 | `answer_en` | Seventh position (among the top 10 countries) | Seventh |
| 40 | `answer_as` | সপ্তম স্থান (শীৰ্ষ 10 খন দেশৰ ভিতৰত) | সপ্তম |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 40 | What was India's rank in the Climate Change Perform… | Since the first three places are not suitable for any country, Denmark is fourth; India perfor… | India ranked seventh in the 2024 edition of the Climate Change Performance Index. The index left the first three positions vacant… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/rankings-reports-indices/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
