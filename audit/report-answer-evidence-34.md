# Batch answer-evidence-34 — `data/exams/assam-police/general-knowledge-current-affairs/current-affairs/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **210** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 207 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 66 | `question_en` | Which dance form of Assam was recognised by UNESCO as an Intangible Cultural Heritage? | Which classical dance tradition of Assam developed in the Vaishnavite sattras and is still practised in Majul… |
| 66 | `question_as` | অসমৰ কোনটো নৃত্য শৈলীক ইউনেস্কোৱে অমূৰ্ত সাংস্কৃতিক ঐতিহ্য হিচাপে স্বীকৃতি দিছিল? | অসমৰ বৈষ্ণৱ সত্ৰত বিকশিত হোৱা আৰু মাজুলীত এতিয়াও চৰ্চা কৰা শাস্ত্ৰীয় নৃত্য পৰম্পৰা কোনটো? |
| 86 | `question_en` | Which Indian city is known as the 'City of Lakes'? | Which city in Rajasthan, known as the City of Lakes, lies beside Lake Pichola? |
| 86 | `question_as` | কোনখন ভাৰতীয় চহৰ 'হ্ৰদৰ চহৰ' হিচাপে জনাজাত? | ৰাজস্থানৰ কোনখন চহৰ পিচোলা হ্ৰদৰ পাৰত অৱস্থিত আৰু হ্ৰদৰ চহৰ নামেৰে পৰিচিত? |
| 179 | `question_en` | Which is the first Assamese novel? | Which early Assamese novel was written by Padmanath Gohain Baruah? |
| 179 | `question_as` | প্ৰথম অসমীয়া উপন্যাস কোনখন? | তলৰ কোনখন প্ৰাৰম্ভিক অসমীয়া উপন্যাস পদ্মনাথ গোহাঞিবৰুৱাই ৰচনা কৰিছিল? |
| 179 | `correct` | 1 | 0 |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 66 | Which classical dance tradition of Assam developed … | Asked: Which dance form of Assam was recognised by UNESCO as an Intangible Cultural Heritage? … | Sattriya grew within the Vaishnavite sattra tradition, where movement, music and drama communicate devotional stories. Bihu is li… |
| 86 | Which city in Rajasthan, known as the City of Lakes… | Asked: Which Indian city is known as the 'City of Lakes'? Udaipur is the City of Lakes. Bhopal… | Lake Pichola lies beside Udaipur, where the City Palace overlooks the water. Fateh Sagar and Udai Sagar are other lakes in the ar… |
| 179 | Which early Assamese novel was written by Padmanath… | Asked: Which is the first Assamese novel? Padumkunwari, 1890, is the first Assamese novel. Bha… | Padmanath Gohain Baruah wrote Bhanumati. Literary histories often discuss it alongside Padumkunwari because both belong to the ea… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/general-knowledge-current-affairs/current-affairs/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
