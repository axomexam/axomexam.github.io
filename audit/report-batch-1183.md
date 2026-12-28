# Batch 1183 — `data/exam-mock-sets/rrb-ntpc/set-16.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 98 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 74 | `question_en` | Which classical dance form grew in the Sattriya monasteries established by Srimanta Sankardev? | Which classical dance form grew in the monasteries established by Srimanta Sankardev in Assam? |
| 74 | `question_as` | শ্ৰীমন্ত শংকৰদেৱে প্ৰতিষ্ঠা কৰা সত্ৰসমূহত কোনটো শাস্ত্ৰীয় নৃত্যশৈলী গঢ় লৈ উঠিছিল? | শ্ৰীমন্ত শংকৰদেৱে অসমত প্ৰতিষ্ঠা কৰা সত্ৰবোৰত কোনটো শাস্ত্ৰীয় নৃত্যৰ ৰূপ গঢ় লৈ উঠিছিল? |
| 89 | `question_en` | Which Indian biosphere reserve was the first, set up in 1986, and hosts the lion-tailed macaque and Nilgiri t… | Which Indian biosphere reserve was the first, set up in 1986, and protects the lion-tailed macaque with the t… |
| 89 | `question_as` | ভাৰতৰ প্ৰথম জীৱমণ্ডল সংৰক্ষিত অঞ্চল কোনটো, যি 1986 চনত স্থাপিত আৰু লায়ন-টেইলড মেকাক আৰু নীলগিৰি তাহৰৰ বাসস্থ… | 1986 চনত স্থাপিত ভাৰতৰ প্ৰথম জীৱমণ্ডল সংৰক্ষিত অঞ্চল কোনটো, য'ত চিংড়ানো-নেজীয়া মেকুৰী আৰু তাহৰ সুৰক্ষিত? |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/rrb-ntpc/set-16.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
