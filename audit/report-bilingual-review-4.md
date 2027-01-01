# Batch bilingual-review-4 — `data/exams/adre-grade-3/history/indian-history/indian-history-ancient/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **350** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 349 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 143 | `question_en` | Which Mahajanapada was located in the region of present-day Bihar? | Which Buddhist site stands on a hill near Vidisha in Madhya Pradesh and is famous for the Great Stupa and its… |
| 143 | `question_as` | কোন মহাজনপদ বৰ্তমান বিহাৰৰ অঞ্চলত অৱস্থিত আছিল? | মধ্যপ্ৰদেশৰ বিদিশাৰ ওচৰৰ পাহাৰত অৱস্থিত কোনখন বৌদ্ধ স্থান বৃহৎ স্তূপ আৰু খোদিত তোৰণৰ বাবে বিখ্যাত? |
| 143 | `options_en` | Gandhara / Kamboja / Magadha / Avanti | Sarnath / Bodh Gaya / Sanchi / Kushinagar |
| 143 | `options_as` | গান্ধাৰ / কম্বোজ / মগধ / অৱন্তী | সাৰনাথ / বোধগয়া / সাঁচী / কুশীনগৰ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 143 | Which Buddhist site stands on a hill near Vidisha i… | Magadha lay in the region of present-day Bihar, with Rajagriha and later Pataliputra as its ca… | Sanchi preserves a complex of stupas, monasteries and pillars near Vidisha. The carved gateways of the Great Stupa illustrate Bud… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/history/indian-history/indian-history-ancient/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
