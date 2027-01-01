# Batch answer-evidence-30 — `data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **304** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 303 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 301 | `question_en` | The Bodoland Territorial Region comprises districts including | Which option lists every district in the Bodoland Territorial Region in Assam’s Lok Bhavan directory? |
| 301 | `question_as` | বড়োলেণ্ড প্ৰাদেশিক অঞ্চলত জিলাসমূহৰ অন্তৰ্ভুক্ত | অসমৰ লোক ভৱনৰ বিৱৰণ অনুসৰি কোনটো বিকল্পত বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়নৰ সকলো জিলাৰ নাম আছে? |
| 301 | `options_en` | Kokrajhar, Chirang, Baksa and Udalguri / Nagaon, Morigaon and Sonitpur / Cachar, Karimganj and Hailakandi / D… | Kokrajhar, Chirang, Baksa, Udalguri and Tamulpur / Nagaon, Morigaon and Sonitpur / Cachar, Karimganj and Hail… |
| 301 | `options_as` | কোকৰাঝাৰ, চিৰাং, বাক্সা আৰু ওদালগুৰি / নগাঁও, মৰিগাঁও আৰু শোণিতপুৰ / কাছাৰ, কৰিমগঞ্জ আৰু হাইলাকান্দি / ডিব্ৰু… | কোকৰাঝাৰ, চিৰাং, বাক্সা, ওদালগুৰি আৰু তামুলপুৰ / নগাঁও, মৰিগাঁও আৰু শোণিতপুৰ / কাছাৰ, কৰিমগঞ্জ আৰু হাইলাকান্দ… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 301 | Which option lists every district in the Bodoland T… | The Bodoland Territorial Region holds Kokrajhar, Chirang, Baksa and Udalguri districts. The ot… | Kokrajhar, Chirang, Baksa, Udalguri and Tamulpur form the complete list. A list beginning with Nagaon instead includes central As… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
