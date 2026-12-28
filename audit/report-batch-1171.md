# Batch 1171 — `data/exam-mock-sets/extra/rrb-ntpc/general-awareness/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **120** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 117 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 24 | `question_en` | Which classical dance form grew in the Sattriya monasteries established by Srimanta Sankardev? | Which classical dance form grew in the Vaishnava monasteries (sattras) established by Srimanta Sankardev? |
| 24 | `question_as` | শ্ৰীমন্ত শংকৰদেৱে প্ৰতিষ্ঠা কৰা সত্ৰসমূহত কোনটো শাস্ত্ৰীয় নৃত্যশৈলী গঢ় লৈ উঠিছিল? | শ্ৰীমন্ত শংকৰদেৱে প্ৰতিষ্ঠা কৰা বৈষ্ণৱ সত্ৰসমূহত কোনটো শাস্ত্ৰীয় নৃত্যশৈলী গঢ় লৈ উঠিছিল? |
| 29 | `question_en` | Which Indian biosphere reserve was the first, set up in 1986, and hosts the lion-tailed macaque and Nilgiri t… | Which Indian biosphere reserve was the first, set up in 1986, spans Tamil Nadu, Karnataka and Kerala, and hos… |
| 29 | `question_as` | ভাৰতৰ প্ৰথম জীৱমণ্ডল সংৰক্ষিত অঞ্চল কোনটো, যি 1986 চনত স্থাপিত আৰু লায়ন-টেইলড মেকাক আৰু নীলগিৰি তাহৰৰ বাসস্থ… | ভাৰতৰ প্ৰথম জীৱমণ্ডল সংৰক্ষিত অঞ্চল কোনটো, যি 1986 চনত স্থাপিত, তামিলনাডু, কৰ্ণাটক আৰু কেৰালাত বিস্তৃত, আৰু ল… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 109 | Where is the headquarters of the Food and Agricultu… | The FAO has been based in Rome since 1951, when it moved there from Washington. It leads the U… | The headquarters of the FAO is in Rome, Italy; the agency moved there from Washington in 1951 and leads the UN work on hunger, nu… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/extra/rrb-ntpc/general-awareness/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
