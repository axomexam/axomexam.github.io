# Batch answer-evidence-22 — `data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **280** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 279 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 124 | `question_en` | Which Assamese poet is known for the collection 'Sagar Dekhisa'? | Who wrote the Assamese poetry collection Sagar Dekhisa? |
| 124 | `question_as` | কোন অসমীয়া কবি সংকলন 'সাগৰ দেখিছা'ৰ বাবে জনাজাত? | সাগৰ দেখিছা নামৰ অসমীয়া কাব্যসংকলনখনৰ ৰচক কোন? |
| 124 | `options_en` | Nilmani Phookan / Raghunath Choudhury / Nalini Bala Devi / Nabakanta Barua | Nilmani Phookan / Raghunath Choudhury / Nalini Bala Devi / Devakanta Barua |
| 124 | `options_as` | নীলমণি ফুকন / ৰঘুনাথ চৌধুৰী / নলিনী বালা দেৱী / নৱকান্ত বৰুৱা | নীলমণি ফুকন / ৰঘুনাথ চৌধুৰী / নলিনী বালা দেৱী / দেৱকান্ত বৰুৱা |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 124 | Who wrote the Assamese poetry collection Sagar Dekh… | Nabakanta Barua's article names Sagor Dekhisa as the collection of Assamese poems for which he… | The Nagaon district biography identifies Sagar Dekhisa as a collection by Devakanta Barua, whose name is also written Debakanta B… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
