# Batch 665 — `data/exam-mock-sets/assam-police/set-8.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **6** |
| — answer / options / question text fixed | 6 |
| — explanation rewritten | 4 |
| Questions already correct (no change) | 94 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 2 | `correct` | 2 | 0 |
| 2 | `options_en` | 3 / 4 / 2 / 1 | 2 / 4 / 3 / 1 |
| 2 | `options_as` | 3 / 4 / 2 / 1 | 2 / 4 / 3 / 1 |
| 4 | `correct` | 2 | 3 |
| 4 | `options_en` | Harsh / Cold / Friendly / Rude | Harsh / Cold / Rude / Friendly |
| 4 | `options_as` | কঠোৰ / শীতল / বন্ধুত্বপূৰ্ণ / অভদ্ৰ | কঠোৰ / শীতল / অভদ্ৰ / বন্ধুত্বপূৰ্ণ |
| 50 | `question_en` | Which is the traditional Assamese rice beer of the Bodo community? | Which is the traditional Assamese rice beer of the Mishing community? |
| 50 | `question_as` | বড়ো জনগোষ্ঠীৰ পৰম্পৰাগত অসমীয়া চাউলৰ মদ কোনটো? | মিচিং সম্প্ৰদায়ৰ পৰম্পৰাগত অসমীয়া চাউলৰ মদ কোনটো? |
| 50 | `correct` | 0 | 2 |
| 83 | `question_en` | Which Kachari king adopted Vaishnavism and developed the Khaspur capital? | Under which Kachari king did the formal conversion to Hinduism take place in 1790? |
| 83 | `question_as` | কোন কছাৰী ৰজাই বৈষ্ণৱ ধৰ্ম গ্ৰহণ কৰি খাচপুৰ ৰাজধানী বিকশিত কৰিছিল? | কোনজন কছাৰী ৰজাৰ দিনত 1790 চনত হিন্দু ধৰ্মত আনুষ্ঠানিকভাৱে দীক্ষা লোৱা হৈছিল? |
| 83 | `correct` | 1 | 2 |
| 83 | `options_en` | Bhaskar Varman / Tamradhwaj / Birpal / Naranarayan | Bhaskar Varman / Tamradhwaj / Krishnachandra Narayan / Naranarayan |
| 83 | `options_as` | ভাস্কৰ বৰ্মন / তাম্ৰধ্বজ / বীৰপাল / নাৰায়ণ | ভাস্কৰ বৰ্মন / তাম্ৰধ্বজ / কৃষ্ণচন্দ্ৰ নাৰায়ণ / নাৰায়ণ |
| 84 | `question_en` | Which is the largest island of the Barak river? | Which is the largest river island in Assam? |
| 84 | `question_as` | বৰাক নদীৰ আটাইতকৈ ডাঙৰ দ্বীপ কোনটো? | অসমৰ আটাইতকৈ ডাঙৰ নদীদ্বীপ কোনটো? |
| 84 | `correct` | 3 | 1 |
| 88 | `question_en` | Which hill station of Assam is famous for its orange orchards? | Which hill station of Assam is known for a scenic lake and the Jatinga bird phenomenon? |
| 88 | `question_as` | কমলা বাগিচাৰ বাবে অসমৰ কোন পাহাৰীয়া ঠাই বিখ্যাত? | অসমৰ কোনটো পাহাৰীয়া ঠাই পৰ্যটকৰ বাবে সুন্দৰ হ্ৰদ আৰু জাতিঙ্গাৰ চৰাইৰ ঘটনাৰ বাবে জনা যায়? |

## Explanations rewritten

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 50 | Which is the traditional Assamese rice beer of the … | Zu is a traditional rice beer of the Bodo community. The standard Assam record supports this s… | Apong is the traditional rice beer of the Mishing community, so the keyed option is correct. This reasoning fixes the keyed choic… |
| 83 | Under which Kachari king did the formal conversion … | Tamradhwaj, a Kachari king, adopted Vaishnavism and developed Khaspur. The standard Assam reco… | The 1790 conversion took place during Krishnachandra Narayan's reign, so the keyed option is correct. |
| 84 | Which is the largest river island in Assam? | Bhupen Dwip is a notable island in the Barak river. This fact is recorded in the standard refe… | Majuli is the largest river island in Assam, so the keyed option is correct. The Brahmaputra surrounds it. |
| 88 | Which hill station of Assam is known for a scenic l… | Haflong in Dima Hasao is a well-known hill station of Assam. The standard Assam record support… | Haflong is known for Haflong Lake and the nearby Jatinga bird phenomenon, so the keyed option is correct. |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police/set-8.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — rescan found three wrong keys

The first pass caught only Q20. The rescan checked every factual claim against a source and found two more. **Q50** keyed "Zu" as the Bodo rice beer, but Wikipedia's Rice wine table places Zu in Mizoram and calls **Apong** the drink of the Mishing tribe, so the stem moved to the Mishing community and keyed Apong. **Q83** credited Tamradhwaj with adopting Vaishnavism and developing Khaspur, but the Dimasa Kingdom article puts the formal conversion in 1790, during Krishnachandra Narayan's reign; Tamradhwaj ruled 1706-08 from Maibong. Two further claims had no source at all: **Q84** called Bhupen Dwip the largest island of the Barak, and **Q88** called Haflong famous for orange orchards. Both were rebuilt around documented facts (Majuli as Assam's largest river island; Haflong Lake and Jatinga). **Q20** had already been corrected to Rudra Singha. Q64, Q73 and Q81 were structural rebuilds for printed or misleading text. Distribution ended at 25 each after eleven swaps.

## Verification

- Gate **PASS 100/0**; crosscheck **A0 C0 E0 F0**; removal **100 -> 100**.
- Coverage **PASS, missing=[] extra=[]**; deep check **5 OK, 0 ANSWER, 95 NOENTRY**; quote check **5 OK, 0 MISS/ERR**.
- Positions **A25 B25 C25 D25**, PASS; blind **21/21**.
