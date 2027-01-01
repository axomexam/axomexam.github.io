# Batch answer-evidence-18 — `data/exams/adre-grade-4/social-studies/polity-constitution/panchayati-raj/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **172** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 171 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 142 | `question_en` | Which committee recommended reservation for women in Panchayats? | Which committee appointed in 1986 examined the revitalisation of Panchayati Raj institutions and supported co… |
| 142 | `question_as` | কোন সমিতিয়ে পঞ্চায়তত মহিলাৰ সংৰক্ষণৰ সুপাৰিশ কৰিছিল? | পঞ্চায়তীৰাজ প্ৰতিষ্ঠানসমূহ পুনৰুজ্জীৱিত কৰাৰ বিষয়ে অধ্যয়ন কৰি সাংবিধানিক স্বীকৃতিৰ পোষকতা কৰা 1986 চনত নিয… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 142 | Which committee appointed in 1986 examined the revi… | The L.M. Singhvi Committee recommended reservation for women in Panchayats. Balwant Rai Mehta … | The L. M. Singhvi Committee examined how local democratic institutions could be strengthened. Its 1986 appointment distinguishes … |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-4/social-studies/polity-constitution/panchayati-raj/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
