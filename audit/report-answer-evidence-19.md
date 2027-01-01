# Batch answer-evidence-19 — `data/exam-mock-sets/adre-grade-4/set-8.json`

## Summary

| | |
|---|---|
| Questions audited | **135** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 134 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 50 | `question_en` | Which committee recommended reservation for women in Panchayats? | Which committee recommended two levels of Panchayati Raj with a Zila Parishad and a Mandal Panchayat? |
| 50 | `question_as` | কোন সমিতিয়ে পঞ্চায়তত মহিলাৰ সংৰক্ষণৰ সুপাৰিশ কৰিছিল? | জিলা পৰিষদ আৰু মণ্ডল পঞ্চায়ত থকা দ্বিস্তৰীয় পঞ্চায়তীৰাজ ব্যৱস্থাৰ পৰামৰ্শ কোনখন সমিতিয়ে দিছিল? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 50 | Which committee recommended two levels of Panchayat… | The Ashok Mehta Committee recommended reserving one-third of Panchayat seats for women, so the… | The Ashok Mehta proposal grouped villages into a Mandal Panchayat below a district council. The Balwant Rai Mehta model used thre… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-4/set-8.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
