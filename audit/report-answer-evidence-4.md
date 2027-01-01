# Batch answer-evidence-4 — `data/exams/rrb-ntpc/general-awareness/geography/world-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **320** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 319 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 181 | `question_en` | The largest producer of rice in the world is: | According to APEDA’s 2022–23 annual report, which country ranked ahead of India in rice production? |
| 181 | `question_as` | বিশ্বৰ ধানৰ আটাইতকৈ ডাঙৰ উৎপাদক হ'ল: | এপেডাৰ 2022–23 বৰ্ষৰ বাৰ্ষিক প্ৰতিবেদন অনুসৰি ধান উৎপাদনত কোনখন দেশ ভাৰততকৈ আগত আছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 181 | According to APEDA’s 2022–23 annual report, which c… | The largest producer of rice in the world is China, which grows about 210 million tonnes a yea… | The report places India second in rice production behind China. That comparison concerns the national harvest during the reportin… |

## Verification

```
python3 audit/audit_file.py data/exams/rrb-ntpc/general-awareness/geography/world-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
