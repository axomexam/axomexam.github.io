# Batch answer-evidence-35 — `data/exams/rrb-ntpc/general-awareness/economy/assam-economy/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 99 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 85 | `question_en` | Which dance form of Assam is recognised by UNESCO as an intangible cultural heritage? | Which classical dance tradition of Assam developed in the Vaishnavite sattras and is still practised in Majul… |
| 85 | `question_as` | অসমৰ কোন নৃত্যৰ ৰূপক ইউনেস্ক'ই অস্পৰ্শনীয় সাংস্কৃতিক ঐতিহ্য হিচাপে স্বীকৃতি দিছে? | অসমৰ বৈষ্ণৱ সত্ৰত বিকশিত হোৱা আৰু মাজুলীত এতিয়াও চৰ্চা কৰা শাস্ত্ৰীয় নৃত্য পৰম্পৰা কোনটো? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 85 | Which classical dance tradition of Assam developed … | Sattriya dance, the dance of the Sattra monasteries created by Sankardeva, was recognised by U… | Sattriya grew within the Vaishnavite sattra tradition, where movement, music and drama communicate devotional stories. Bihu is li… |

## Verification

```
python3 audit/audit_file.py data/exams/rrb-ntpc/general-awareness/economy/assam-economy/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
