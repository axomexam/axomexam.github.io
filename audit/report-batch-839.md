# Batch 839 — `data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assam-folk-culture/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **272** |
| Questions corrected | **5** |
| — answer / options / question text fixed | 5 |
| — explanation rewritten | 5 |
| Questions already correct (no change) | 267 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 55 | `question_en` | Which Vaishnavite tradition's name means 'the religion of devotion to one God'? | Which Vaishnavite tradition was founded by Srimanta Sankardeva? |
| 55 | `question_as` | কোন বৈষ্ণৱ পৰম্পৰাৰ নামৰ অৰ্থ 'এক ঈশ্বৰৰ প্ৰতি ভক্তিৰ ধৰ্ম'? | শ্ৰীমন্ত শংকৰদেৱে কোনটো বৈষ্ণৱ ধৰ্ম প্ৰতিষ্ঠা কৰিছিল? |
| 146 | `question_en` | Which Assamese community's traditional women's attire is called Dokhona? | Which community's women wear the Dokhona and the Aronai together? |
| 146 | `question_as` | কোন অসমীয়া জনগোষ্ঠীৰ মহিলাৰ পৰম্পৰাগত পোছাকক দখনা বোলা হয়? | কোন জনগোষ্ঠীৰ তিৰোতাই দখনা আৰু আৰনাই একেলগে পিন্ধে? |
| 210 | `question_en` | Which Assamese folk instrument is a large drum played during Bihu? | Which instrument is beaten with two sticks in the Bihu dance? |
| 210 | `question_as` | কোন অসমীয়া লোক-বাদ্য বিহুত বজোৱা ডাঙৰ ঢোল? | বিহু নৃত্য়ত কোনটো বাদ্য় দুডাল লাঠিৰে বজোৱা হয়? |
| 218 | `question_en` | Which Assamese dish is a sour fish curry traditionally cooked with bamboo shoot? | Which Assamese dish is soured with lemon or tomato and eaten with rice? |
| 218 | `question_as` | কোন অসমীয়া ব্যঞ্জন পৰম্পৰাগতভাৱে বাঁহৰ গাজৰ সৈতে ৰন্ধা টেঙা মাছৰ তৰকাৰী? | কোনটো অসমীয়া ব্যঞ্জন নেমু বা বিলাহীৰে টেঙা কৰি ভাতৰ লগত খোৱা হয়? |
| 246 | `question_en` | Which Assamese community's traditional dance is the Bamboo dance? | Which Assamese community's traditional village dormitory is the Murong ghar? |
| 246 | `question_as` | কোন অসমীয়া জনগোষ্ঠীৰ পৰম্পৰাগত নৃত্য বাঁহৰ নৃত্য? | কোন অসমীয়া জনগোষ্ঠীৰ গাঁৱৰ পাৰম্পৰিক ডেকাঘৰ ম'ৰং ঘৰ? |

## Explanations rewritten

5 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 55 | Which Vaishnavite tradition was founded by Srimanta… | Ekasarana Dharma means the religion of taking refuge in one God alone. The other options — Sak… | Ekasarana Dharma was the name Sankardeva gave his faith, the religion of taking refuge in one God; Sakta, Saiva and Bathou are ol… |
| 146 | Which community's women wear the Dokhona and the Ar… | The Dokhona is the traditional draped dress of Bodo women. The other options — Rabha, Karbi an… | Bodo women wear the Dokhona as the draped dress and the Aronai as the scarf, so the pair belongs to the Bodo; the Rabha, Karbi an… |
| 210 | Which instrument is beaten with two sticks in the B… | The dhol is the two-faced drum that carries the rhythm of the Bihu dance. The other options — … | The dhol is beaten with two sticks and sets the pace of the Bihu dance; the bahi, taal and gogona are blown, struck or plucked in… |
| 218 | Which Assamese dish is soured with lemon or tomato … | Masor tenga is the sour fish curry of Assam, soured with lemon, tomato or bamboo shoot. The ot… | Masor tenga is the sour fish curry of Assam, soured with lemon, tomato, thekera or bamboo shoot; khar, pitika and payas are not s… |
| 246 | Which Assamese community's traditional village dorm… | The Gumrag is the Mishing dance performed at Ali-Ai-Ligang by young men and women. The other o… | The Murong ghar, the open bamboo and thatch dormitory in the middle of the village, is the Mishing institution described on their… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/general-knowledge-assam-gk/assam-history-culture/assam-folk-culture/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
