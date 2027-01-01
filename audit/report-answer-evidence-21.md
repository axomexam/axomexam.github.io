# Batch answer-evidence-21 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/literature-awardees/question-001.json`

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
| 19 | `question_en` | Which Assamese poet won the Jnanpith Award for the collection 'Sagar Dekhisa'? | Which of these Assamese poets received the Jnanpith Award, presented to him at a ceremony in Guwahati in Apri… |
| 19 | `question_as` | কোন অসমীয়া কবিয়ে 'সাগৰ দেখিছা' সংকলনৰ বাবে জ্ঞানপীঠ বঁটা লাভ কৰিছিল? | 2022 চনৰ এপ্ৰিলত গুৱাহাটীত অনুষ্ঠিত এক অনুষ্ঠানত তলৰ কোনজন অসমীয়া কবিক জ্ঞানপীঠ বঁটা প্ৰদান কৰা হৈছিল? |
| 79 | `question_en` | Which Assamese poet is known for the collection 'Sagar Dekhisa'? | Who wrote the Assamese poetry collection Sagar Dekhisa? |
| 79 | `question_as` | কোন অসমীয়া কবি সংকলন 'সাগৰ দেখিছা'ৰ বাবে জনাজাত? | সাগৰ দেখিছা নামৰ অসমীয়া কাব্যসংকলনখনৰ ৰচক কোন? |
| 79 | `options_en` | Nalini Bala Devi / Raghunath Choudhury / Nilmani Phookan / Nabakanta Barua | Nalini Bala Devi / Raghunath Choudhury / Devakanta Barua / Nabakanta Barua |
| 79 | `options_as` | নলিনী বালা দেৱী / ৰঘুনাথ চৌধুৰী / নীলমণি ফুকন / নৱকান্ত বৰুৱা | নলিনী বালা দেৱী / ৰঘুনাথ চৌধুৰী / দেৱকান্ত বৰুৱা / নৱকান্ত বৰুৱা |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 19 | Which of these Assamese poets received the Jnanpith… | The Assamese poet who won the Jnanpith Award for the collection of poems is Nilmani Phookan, h… | The Assam government recorded the presentation of the Jnanpith Award to Nilmani Phookan in Guwahati. The ceremony honoured his co… |
| 79 | Who wrote the Assamese poetry collection Sagar Dekh… | The Assamese poet known for the collection named in this row is Nilmani Phookan, whose later p… | The Nagaon district biography identifies Sagar Dekhisa as a collection by Devakanta Barua, whose name is also written Debakanta B… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/literature-awardees/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
