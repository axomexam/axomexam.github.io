# Batch answer-evidence-36 — `data/exam-mock-sets/rrb-ntpc/set-6.json`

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
| 75 | `question_en` | Which dance form of Assam was inscribed by UNESCO as intangible cultural heritage in 2008? | Which classical dance tradition of Assam developed in the Vaishnavite sattras and is still practised in Majul… |
| 75 | `question_as` | অসমৰ কোনটো নৃত্য পৰম্পৰাক ইউনেস্কোৱে 2008 চনত অস্পৃশ্য সাংস্কৃতিক ঐতিহ্য হিচাপে তালিকাভুক্ত কৰিছিল? | অসমৰ বৈষ্ণৱ সত্ৰত বিকশিত হোৱা আৰু মাজুলীত এতিয়াও চৰ্চা কৰা শাস্ত্ৰীয় নৃত্য পৰম্পৰা কোনটো? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 75 | Which classical dance tradition of Assam developed … | Sattriya was inscribed by UNESCO in 2008, while the Bihu dance was added later in 2023, so the… | Sattriya grew within the Vaishnavite sattra tradition, where movement, music and drama communicate devotional stories. Bihu is li… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/rrb-ntpc/set-6.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
