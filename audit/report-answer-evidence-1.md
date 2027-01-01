# Batch answer-evidence-1 — `data/content/gk/grasslands-agricultural-belts-world.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 29 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 12 | `question_en` | Which is the largest producer of rice in the world? | Which country did the Press Information Bureau report had overtaken China in world rice production in its rev… |
| 12 | `question_as` | বিশ্বৰ বৃহত্তম ধান উৎপাদনকাৰী দেশ কোনখন? | 2027 চনৰ পৰিকল্পনাৰ প্ৰসংগত প্ৰেছ ইনফৰ্মেচন ব্যুৰোৱে প্ৰকাশ কৰা পৰ্যালোচনা অনুসৰি কোনখন দেশে চীনক অতিক্ৰম কৰি… |
| 12 | `answer_en` | India. | India |
| 12 | `answer_as` | ভাৰত। | ভাৰত |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 12 | Which country did the Press Information Bureau repo… | The 2022 FAOSTAT table puts India first in paddy rice at 265 million tonnes and China second a… | The ministry reported that India had overtaken China in total rice production. Earlier statistical reports placed China first. In… |

## Verification

```
python3 audit/audit_file.py data/content/gk/grasslands-agricultural-belts-world.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
