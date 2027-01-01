# Batch answer-evidence-25 — `data/exam-mock-sets/assam-police-si/set-5.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 99 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 10 | `question_en` | After the British took over Assam, which language was used in higher administration? | Which language was introduced in courts and schools in Assam in 1836 under Company rule? |
| 10 | `question_as` | ব্ৰিটিছে অসম গ্ৰহণ কৰাৰ পিছত উচ্চ প্ৰশাসনত কোন ভাষা ব্যৱহাৰ কৰা হৈছিল? | কোম্পানীৰ শাসনত 1836 চনত অসমৰ আদালত আৰু বিদ্যালয়ত কোনটো ভাষা প্ৰৱৰ্তন কৰা হৈছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 10 | Which language was introduced in courts and schools… | After 1836 the East India Company introduced Bengali in Assam's offices, schools and courts, s… | Bengali was introduced in the courts and schools of Assam in 1836. Assamese was restored later in the nineteenth century. English… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police-si/set-5.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
