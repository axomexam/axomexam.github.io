# Batch 180 — `data/content/gk/post-gupta-period.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 47 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `question_en` | Who founded the Pushyabhuti (Vardhana) dynasty? | Who was the first powerful ruler of the Pushyabhuti (Vardhana) dynasty? |
| 0 | `question_as` | পুষ্যভূতি (বৰ্ধন) বংশ প্ৰতিষ্ঠা কোনে কৰিছিল? | পুষ্যভূতি (বৰ্ধন) বংশৰ প্ৰথম শক্তিশালী ৰজা কোন আছিল? |
| 39 | `answer_en` | One of the earliest Chalukyan temples, built in the early 5th century AD. | One of the earliest Chalukyan temples, dated to about the 5th century AD |
| 39 | `answer_as` | আটাইতকৈ পুৰণি চালুক্য মন্দিৰসমূহৰ এটা, খ্ৰীষ্টাব্দ পঞ্চম শতিকাৰ আৰম্ভণিতে নিৰ্মিত। | আটাইতকৈ পুৰণি চালুক্য মন্দিৰসমূহৰ এটা, প্ৰায় 5ম শতিকাৰ |
| 39 | `options_en` | A Hoysala temple at Belur / A Rashtrakuta rock-cut temple at Ellora / A Pallava monolithic ratha at Mamallapu… | A Hoysala temple at Belur / A Rashtrakuta rock-cut temple at Ellora / A Pallava monolithic ratha at Mamallapu… |
| 39 | `options_as` | বেলুৰত এটা হোয়সল মন্দিৰ / এলোৰাত এটা ৰাষ্ট্ৰকূট শিলা-খোদিত মন্দিৰ / মামল্লপুৰমত এটা পল্লৱ মনোলিথিক ৰথ / আটাই… | বেলুৰত এটা হোয়সল মন্দিৰ / এলোৰাত এটা ৰাষ্ট্ৰকূট শিলা-খোদিত মন্দিৰ / মামল্লপুৰমত এটা পল্লৱ মনোলিথিক ৰথ / আটাই… |
| 49 | `question_en` | Who composed the famous biography of Harsha titled Harshacharita? | Who wrote the Sanskrit romance Kadambari? |
| 49 | `question_as` | হৰ্ষচৰিত নামৰ হৰ্ষৰ বিখ্যাত জীৱনীখন কোনে ৰচনা কৰিছিল? | সংস্কৃত ৰোমাঞ্চ কাদম্বৰী কাৰে লিখিছিল? |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Who was the first powerful ruler of the Pushyabhuti… | Prabhakarvardhana founded the Pushyabhuti (Vardhana) dynasty with his capital at Thaneswar; hi… | Bana's Harshacharita names Pushyabhuti as the dynasty's legendary founder, but the first ruler the records place is Prabhakarvard… |
| 39 | What is the Lad Khan temple at Aihole? | The Lad Khan temple at Aihole is among the earliest surviving Chalukyan temples, built in the … | The Lad Khan temple at Aihole, now called the Chalukya Shiva temple, is one of the oldest surviving temples in India; it was once… |
| 49 | Who wrote the Sanskrit romance Kadambari? | Banabhatta, the court poet of Harsha, composed the Harshacharita; the same author is also cred… | Banabhatta wrote both the Harshacharita, the biography of his patron Harsha, and the romance Kadambari, which his son Bhushanabha… |

## Verification

```
python3 audit/audit_file.py data/content/gk/post-gupta-period.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
