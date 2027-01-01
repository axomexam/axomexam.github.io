# Batch answer-evidence-8 — `data/content/gk/minerals-iron-coal-petroleum-bauxite-india.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 34 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 29 | `question_en` | Which is the largest producer of limestone in India? | Which state led India’s limestone production in 2022–23 according to the Indian Bureau of Mines? |
| 29 | `question_as` | ভাৰতৰ বৃহত্তম চূণপাথৰ উৎপাদনকাৰী ৰাজ্য কোনখন? | ভাৰতীয় খনি ব্যুৰোৰ তথ্য অনুসৰি 2022–23 বৰ্ষত চূণশিল উৎপাদনত ভাৰতৰ কোনখন ৰাজ্য আগবাঢ়ি আছিল? |
| 29 | `correct` | 1 | 0 |
| 29 | `answer_en` | Madhya Pradesh. | Rajasthan |
| 29 | `answer_as` | মধ্য প্ৰদেশ। | ৰাজস্থান |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 29 | Which state led India’s limestone production in 202… | Madhya Pradesh mines the most limestone in India, and the cement plants of the state and of Ra… | Rajasthan accounted for about 23 per cent of national limestone production. Andhra Pradesh contributed about 13 per cent, Madhya … |

## Verification

```
python3 audit/audit_file.py data/content/gk/minerals-iron-coal-petroleum-bauxite-india.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
