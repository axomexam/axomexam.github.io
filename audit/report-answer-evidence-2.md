# Batch answer-evidence-2 — `data/content/gk/crops-kharif-rabi-cash-india.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 34 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 9 | `question_en` | Which is the largest producer of rice in the world? | According to APEDA’s 2022–23 annual report, which country ranked ahead of India in rice production? |
| 9 | `question_as` | বিশ্বৰ বৃহত্তম ধান উৎপাদনকাৰী দেশ কোনখন? | এপেডাৰ 2022–23 বৰ্ষৰ বাৰ্ষিক প্ৰতিবেদন অনুসৰি ধান উৎপাদনত কোনখন দেশ ভাৰততকৈ আগত আছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 9 | According to APEDA’s 2022–23 annual report, which c… | China is the largest rice producer in the world, and India is second, though India has the lar… | The report places India second in rice production behind China. That comparison concerns the national harvest during the reportin… |

## Verification

```
python3 audit/audit_file.py data/content/gk/crops-kharif-rabi-cash-india.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
