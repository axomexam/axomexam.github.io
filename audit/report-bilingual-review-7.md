# Batch bilingual-review-7 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/climate-soil-vegetation/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **200** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 199 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 150 | `question_en` | Roughly what proportion of Assam’s land area was classified as flood prone by the Rashtriya Barh Ayog? | Which figure does Assam’s Water Resources Department cite for the average area affected by floods each year i… |
| 150 | `question_as` | ৰাষ্ট্ৰীয় বান আয়োগৰ হিচাপ অনুসৰি অসমৰ মুঠ মাটিকালিৰ প্ৰায় কিমান অংশ বানপ্ৰৱণ? | অসমৰ জলসম্পদ বিভাগৰ বান ব্যৱস্থাপনাৰ বিৱৰণত বছৰি গড়ে কিমান মাটিকালি বানত ক্ষতিগ্ৰস্ত হোৱা বুলি উল্লেখ আছে? |
| 150 | `options_en` | About three quarters / Almost none / About two fifths / About one tenth | 31.05 lakh hectares / 78.52 lakh hectares / 9.31 lakh hectares / 0.93 lakh hectares |
| 150 | `options_as` | প্ৰায় তিনি চতুৰ্থাংশ / প্ৰায় নাই / প্ৰায় দুই পঞ্চমাংশ / প্ৰায় এক দশমাংশ | 31.05 লাখ হেক্টৰ / 78.52 লাখ হেক্টৰ / 9.31 লাখ হেক্টৰ / 0.93 লাখ হেক্টৰ |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 150 | Which figure does Assam’s Water Resources Departmen… | The commission estimated about 31.05 lakh hectares of flood-prone land, or 39.58 per cent of A… | The department reports an annual average of 9.31 lakh hectares. The 31.05 lakh figure covers land classified as flood prone acros… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/climate-soil-vegetation/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
