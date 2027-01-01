# Batch answer-evidence-37 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/folk-dances/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 148 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 98 | `question_en` | Which dance form of Assam is recognised by UNESCO as an intangible cultural heritage? | Which dance is performed by young men and women during Assam’s Rongali festival to welcome spring? |
| 98 | `question_as` | অসমৰ কোন নৃত্যৰ ৰূপক ইউনেস্ক'ই অস্পৰ্শনীয় সাংস্কৃতিক ঐতিহ্য হিচাপে স্বীকৃতি দিছে? | অসমৰ ৰঙালী উৎসৱত বসন্তক আদৰিবলৈ ডেকা-গাভৰুৱে কোনটো নৃত্য কৰে? |
| 113 | `question_en` | Which dance form of Assam was recognised by UNESCO as an Intangible Cultural Heritage? | Which dance is performed by young men and women during Assam’s Rongali festival to welcome spring? |
| 113 | `question_as` | অসমৰ কোনটো নৃত্য শৈলীক ইউনেস্কোৱে অমূৰ্ত সাংস্কৃতিক ঐতিহ্য হিচাপে স্বীকৃতি দিছিল? | অসমৰ ৰঙালী উৎসৱত বসন্তক আদৰিবলৈ ডেকা-গাভৰুৱে কোনটো নৃত্য কৰে? |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 98 | Which dance is performed by young men and women dur… | The Assamese dance form recognised by UNESCO as an intangible cultural heritage is the Bihu da… | Bihu dance is performed during Rongali Bihu as an expression of joy at the arrival of spring. Drumming and group movements accomp… |
| 113 | Which dance is performed by young men and women dur… | The Assamese dance form recognised by UNESCO as an Intangible Cultural Heritage is Bihu, inscr… | Bihu dance is performed during Rongali Bihu as an expression of joy at the arrival of spring. Drumming and group movements accomp… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/folk-dances/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
