# Batch answer-evidence-33 — `data/exams/assam-police-si/general-knowledge-science-current-affairs/current-affairs/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **136** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 134 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 37 | `question_en` | Which dance form of Assam was recognised by UNESCO as an Intangible Cultural Heritage? | Which classical dance tradition of Assam developed in the Vaishnavite sattras and is still practised in Majul… |
| 37 | `question_as` | অসমৰ কোনটো নৃত্য শৈলীক ইউনেস্কোৱে অমূৰ্ত সাংস্কৃতিক ঐতিহ্য হিচাপে স্বীকৃতি দিছিল? | অসমৰ বৈষ্ণৱ সত্ৰত বিকশিত হোৱা আৰু মাজুলীত এতিয়াও চৰ্চা কৰা শাস্ত্ৰীয় নৃত্য পৰম্পৰা কোনটো? |
| 110 | `question_en` | Which is the first Assamese novel? | Which early Assamese novel was written by Padmanath Gohain Baruah? |
| 110 | `question_as` | প্ৰথম অসমীয়া উপন্যাস কোনখন? | তলৰ কোনখন প্ৰাৰম্ভিক অসমীয়া উপন্যাস পদ্মনাথ গোহাঞিবৰুৱাই ৰচনা কৰিছিল? |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 37 | Which classical dance tradition of Assam developed … | Sattriya was recognised by UNESCO as an intangible cultural heritage in 2008. Bihu is a folk d… | Sattriya grew within the Vaishnavite sattra tradition, where movement, music and drama communicate devotional stories. Bihu is li… |
| 110 | Which early Assamese novel was written by Padmanath… | Bhanumati, by Padmanath Gohain Baruah in 1890, is regarded as the first Assamese novel. Padumk… | Padmanath Gohain Baruah wrote Bhanumati. Literary histories often discuss it alongside Padumkunwari because both belong to the ea… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-si/general-knowledge-science-current-affairs/current-affairs/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
