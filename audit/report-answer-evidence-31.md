# Batch answer-evidence-31 — `data/exams/assam-police-si/assam-history-geography-culture/assam-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **199** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 198 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 186 | `question_en` | Which is the largest town of the Brahmaputra valley besides Guwahati? | Which Upper Assam town is served by Mohanbari Airport, about 16 km from the town according to the district ad… |
| 186 | `question_as` | গুৱাহাটীৰ বাহিৰে ব্ৰহ্মপুত্ৰ উপত্যকাৰ আটাইতকৈ বৃহৎ নগৰ কোনখন? | জিলা প্ৰশাসনৰ তথ্য অনুসৰি চহৰৰ পৰা প্ৰায় 16 কিলোমিটাৰ আঁতৰত থকা মোহনবাৰী বিমানবন্দৰে উজনি অসমৰ কোনখন চহৰক সে… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 186 | Which Upper Assam town is served by Mohanbari Airpo… | Dibrugarh is the largest town of the Brahmaputra valley besides Guwahati. Jorhat, Nagaon and T… | The district profile locates Mohanbari Airport about 16 kilometres from Dibrugarh. An airport can carry the name of its locality … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-si/assam-history-geography-culture/assam-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
