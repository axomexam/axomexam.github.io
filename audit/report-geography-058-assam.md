# Batch 1315 — `data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **304** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 303 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 30 | `question_en` | How many national parks are there in Assam at present? | How many national parks did Assam have after Sikhna Jwhwlao was declared a national park in March 2025? |
| 30 | `question_as` | বৰ্তমান অসমত কিমানখন ৰাষ্ট্ৰীয় উদ্যান আছে? | 2025 চনৰ মাৰ্চ মাহত শিখনা জহৌলাওক ৰাষ্ট্ৰীয় উদ্যান ঘোষণা কৰাৰ পাছত অসমত মুঠ কিমানখন ৰাষ্ট্ৰীয় উদ্যান হৈছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 30 | How many national parks did Assam have after Sikhna… | Assam has eight national parks at present, after Raimona and Dihing Patkai were added in 2021.… | Assam had seven national parks before the March 2025 declaration. The addition of Sikhna Jwhwlao in Kokrajhar and Chirang brought… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
