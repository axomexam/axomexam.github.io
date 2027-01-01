# Batch bilingual-review-5 — `data/exams/adre-grade-3/history/indian-history/indian-history-modern/question-001.json`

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
| 323 | `question_en` | Who renounced his knighthood to protest the Jallianwala Bagh massacre? | At which session of the Indian National Congress was Jana Gana Mana first sung in December 1911? |
| 323 | `question_as` | জালিয়ানৱালা বাগ হত্যাকাণ্ডৰ প্ৰতিবাদত কোনে তেওঁৰ নাইট উপাধি ত্যাগ কৰিছিল? | 1911 চনৰ ডিচেম্বৰত ভাৰতীয় জাতীয় কংগ্ৰেছৰ কোনখন অধিৱেশনত প্ৰথমবাৰৰ বাবে জন গণ মন গোৱা হৈছিল? |
| 323 | `options_en` | Mahatma Gandhi / Jawaharlal Nehru / Sardar Patel / Rabindranath Tagore | Surat / Lahore / Karachi / Calcutta |
| 323 | `options_as` | মহাত্মা গান্ধী / জৱাহৰলাল নেহৰু / ছৰ্দাৰ পেটেল / ৰবীন্দ্ৰনাথ ঠাকুৰ | ছুৰাট / লাহোৰ / কৰাচী / কলিকতা |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 323 | At which session of the Indian National Congress wa… | Rabindranath Tagore renounced his knighthood to protest the Jallianwala Bagh massacre. The oth… | The first performance took place at the Calcutta session on 27 December 1911. The Constituent Assembly adopted the anthem much la… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/history/indian-history/indian-history-modern/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
