# Batch answer-evidence-39 — `data/content/gk/assamese-literature-buranjis-culture.json`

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
| 17 | `question_en` | Which is the first Assamese novel? | Which of these works is an early Assamese novel by Padmanath Gohain Baruah? |
| 17 | `question_as` | প্ৰথম অসমীয়া উপন্যাস কোনখন? | তলৰ কোনখন গ্ৰন্থ পদ্মনাথ গোহাঞিবৰুৱাই ৰচনা কৰা অসমীয়া উপন্যাসৰ প্ৰাৰম্ভিক নিদৰ্শন? |
| 17 | `answer_en` | 'Mirijiyori' by Rajanikanta Bordoloi is considered the first Assamese novel (1894). | Bhanumati by Padmanath Gohain Baruah |
| 17 | `answer_as` | ৰজনীকান্ত বৰদলৈৰ 'মিৰিজীয়ৰী' প্ৰথম অসমীয়া উপন্যাস বুলি গণ্য কৰা হয়। | পদ্মনাথ গোহাঞিবৰুৱাৰ ভানুমতী |
| 17 | `options_en` | 'Buranji Vivek Ratna' / 'Miri Jiyori' by Rajanikanta Bordoloi / 'Kirtan Ghosa' / 'Burhi Aair Xadhu' | 'Buranji Vivek Ratna' / Bhanumati by Padmanath Gohain Baruah / 'Kirtan Ghosa' / 'Burhi Aair Xadhu' |
| 17 | `options_as` | 'বুৰঞ্জী বিবেক ৰত্ন' / ৰজনীকান্ত বৰদলৈৰ 'মিৰি জীয়ৰী' / 'কীৰ্তন ঘোষা' / 'বুঢ়ী আইৰ সাধু' | 'বুৰঞ্জী বিবেক ৰত্ন' / পদ্মনাথ গোহাঞিবৰুৱাৰ ভানুমতী / 'কীৰ্তন ঘোষা' / 'বুঢ়ী আইৰ সাধু' |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 17 | Which of these works is an early Assamese novel by … | Mirijiyori, published in 1894, is the first Assamese novel, and Bordoloi set its story among t… | Bhanumati is an early example of the Assamese novel. Its author was Padmanath Gohain Baruah. The other titles represent different… |

## Verification

```
python3 audit/audit_file.py data/content/gk/assamese-literature-buranjis-culture.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
