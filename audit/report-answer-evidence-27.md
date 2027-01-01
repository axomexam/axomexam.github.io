# Batch answer-evidence-27 — `data/exams/assam-police/assam-history-geography-culture/assam-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **253** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 250 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 171 | `question_en` | The Bodoland Territorial Region comprises how many districts? | How many districts are listed for the Bodoland Territorial Region by Assam’s Lok Bhavan when Tamulpur is incl… |
| 171 | `question_as` | বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়ন কিমানখন জিলাৰে গঠিত? | তামুলপুৰসহ অসমৰ লোক ভৱনৰ তালিকাত বড়োলেণ্ড টেৰিটৰিয়েল ৰিজিয়নৰ মুঠ কিমানখন জিলা আছে? |
| 171 | `correct` | 3 | 1 |
| 218 | `question_en` | The Kopili Hydro Electric Project is located in which district? | In which Assam district is NEEPCO’s Kopili Hydro Power Station at Umrangso located? |
| 218 | `question_as` | কপিলী জলবিদ্যুৎ প্ৰকল্প কোন জিলাত অৱস্থিত? | উমৰাংছুত থকা নিপকোৰ কপিলী জলবিদ্যুৎ কেন্দ্ৰ অসমৰ কোনখন জিলাত অৱস্থিত? |
| 218 | `correct` | 0 | 2 |
| 239 | `question_en` | Which is the largest town of the Brahmaputra valley besides Guwahati? | Which Upper Assam town is served by Mohanbari Airport, about 16 km from the town according to the district ad… |
| 239 | `question_as` | গুৱাহাটীৰ বাহিৰে ব্ৰহ্মপুত্ৰ উপত্যকাৰ আটাইতকৈ বৃহৎ নগৰ কোনখন? | জিলা প্ৰশাসনৰ তথ্য অনুসৰি চহৰৰ পৰা প্ৰায় 16 কিলোমিটাৰ আঁতৰত থকা মোহনবাৰী বিমানবন্দৰে উজনি অসমৰ কোনখন চহৰক সে… |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 171 | How many districts are listed for the Bodoland Terr… | The Bodoland Territorial Region covers four districts: Kokrajhar, Chirang, Baksa and Udalguri.… | The five districts are Kokrajhar, Chirang, Baksa, Udalguri and Tamulpur. The older four-district count groups Tamulpur with Baksa… |
| 218 | In which Assam district is NEEPCO’s Kopili Hydro Po… | The Kopili hydro electric project stands in the Karbi Anglong hills. Cachar, Dima Hasao, Nagao… | NEEPCO identifies Umrangso in Dima Hasao as the location of the Kopili station. A river can cross district boundaries, so a river… |
| 239 | Which Upper Assam town is served by Mohanbari Airpo… | Dibrugarh is the largest town of the Brahmaputra valley after Guwahati. Jorhat, Nagaon, Tezpur… | The district profile locates Mohanbari Airport about 16 kilometres from Dibrugarh. An airport can carry the name of its locality … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/assam-history-geography-culture/assam-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
