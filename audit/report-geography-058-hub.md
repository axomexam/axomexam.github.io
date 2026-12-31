# Batch 1289 — `data/exams/dhs-dme-technical/general-knowledge/geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **80** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 79 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 57 | `question_en` | How many national parks are there in Assam at present? | How many national parks did Assam have after Sikhna Jwhwlao was declared a national park in March 2025? |
| 57 | `question_as` | বৰ্তমান অসমত কিমানখন ৰাষ্ট্ৰীয় উদ্যান আছে? | 2025 চনৰ মাৰ্চ মাহত শিখনা জহৌলাওক ৰাষ্ট্ৰীয় উদ্যান ঘোষণা কৰাৰ পাছত অসমত মুঠ কিমানখন ৰাষ্ট্ৰীয় উদ্যান হৈছিল? |
| 57 | `correct` | 0 | 1 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 57 | How many national parks did Assam have after Sikhna… | Assam holds seven national parks, from Kaziranga and Manas to the newest, Raimona, notified in… | Assam had seven national parks before the March 2025 declaration. The addition of Sikhna Jwhwlao in Kokrajhar and Chirang brought… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/general-knowledge/geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
