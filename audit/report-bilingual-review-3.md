# Batch bilingual-review-3 — `data/current-affairs/summits-conferences/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **200** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 4 |
| Questions already correct (no change) | 196 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 80 | `question_en` | Where was the Commonwealth Legal Conference 2024 held? | Where was the 2024 Commonwealth Attorneys and Solicitors General Conference organised with the Commonwealth L… |
| 80 | `question_as` | কমনৱেলথ আইন সন্মিলন 2024 (Commonwealth Legal Conference) ক’ত অনুষ্ঠিত হয়? | কমনৱেলথ লিগেল এডুকেশ্বন এছ’চিয়েচনৰ সহযোগত অনুষ্ঠিত 2024 চনৰ কমনৱেলথ এটৰ্নী আৰু ছলিচিটৰ জেনেৰেল সন্মিলন ক’ত উ… |
| 80 | `answer_en` | New Delhi, India | Vigyan Bhawan, New Delhi, India |
| 80 | `answer_as` | নতুন দিল্লী (ভাৰত) | বিজ্ঞান ভৱন, নতুন দিল্লী, ভাৰত |
| 179 | `question_en` | Where was Startup Mahakumbh 2024 held? | On which three dates in March did the first Startup Mahakumbh take place in New Delhi in 2024? |
| 179 | `question_as` | ষ্টাৰ্টআপ মহাকুম্ভ 2024 ক’ত অনুষ্ঠিত হ'ল? | 2024 চনৰ মাৰ্চ মাহৰ কোন তিনিটা দিনত নতুন দিল্লীত প্ৰথম ষ্টাৰ্টআপ মহাকুম্ভ অনুষ্ঠিত হৈছিল? |
| 179 | `answer_en` | Bharat Mandapam, New Delhi | 18–20 March 2024 |
| 179 | `answer_as` | ভাৰত মণ্ডপম, নতুন দিল্লী | 18–20 মাৰ্চ 2024 |
| 191 | `question_en` | Where was the World Police Summit 2024 held? | Which edition of the World Police Summit took place in Dubai in March 2024? |
| 191 | `question_as` | বিশ্ব আৰক্ষী সন্মিলন 2024 ক’ত হ'ল? | 2024 চনৰ মাৰ্চত ডুবাইত বিশ্ব আৰক্ষী সন্মিলনৰ কিমান সংখ্যক অধিৱেশন অনুষ্ঠিত হৈছিল? |
| 191 | `answer_en` | Dubai, UAE | The third edition |
| 191 | `answer_as` | ডুবাই, ইউ এ ই | তৃতীয় অধিৱেশন |
| 196 | `question_en` | Where was the Commonwealth Legal Conference 2024 held? | What theme guided the 2024 Commonwealth Attorneys and Solicitors General Conference organised with the Common… |
| 196 | `question_as` | কমনৱেলথ আইনী সন্মিলন 2024 ক’ত হ'ল? | নতুন দিল্লীত কমনৱেলথ লিগেল এডুকেশ্বন এছ’চিয়েচনৰ সহযোগত অনুষ্ঠিত 2024 চনৰ কমনৱেলথ এটৰ্নী আৰু ছলিচিটৰ জেনেৰেল … |
| 196 | `answer_en` | New Delhi, India | Cross-Border Challenges in Justice Delivery |
| 196 | `answer_as` | নতুন দিল্লী (ভাৰত) | ন্যায় প্ৰদানৰ ক্ষেত্ৰত আন্তঃৰাষ্ট্ৰীয় সীমা সম্পৰ্কীয় প্ৰত্যাহ্বান |

## Explanations rewritten

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 80 | Where was the 2024 Commonwealth Attorneys and Solic… | In the presence of Prime Minister Modi and the Chief Justice of the Supreme Court, cross-borde… | The opening ceremony was held at Vigyan Bhawan in New Delhi. The meeting brought senior government lawyers together to discuss ju… |
| 179 | On which three dates in March did the first Startup… | Theme: 'Bharat Innovates'. This is why Bharat Mandapam, New Delhi is the correct answer; the o… | Startup Mahakumbh ran from 18 to 20 March at Bharat Mandapam and Pragati Maidan. The programme brought founders, investors and su… |
| 191 | Which edition of the World Police Summit took place… | Modern law enforcement technology was displayed. This is why Dubai, UAE is the correct answer;… | Dubai Police announced the March 2024 meeting as the third edition. Police leaders and specialists gathered at the Dubai World Tr… |
| 196 | What theme guided the 2024 Commonwealth Attorneys a… | Discussion on cross-border justice systems. This is why New Delhi, India is the correct answer… | A dispute may involve people, documents and assets in different countries. Courts then need to determine jurisdiction and find wa… |

## Verification

```
python3 audit/audit_file.py data/current-affairs/summits-conferences/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
