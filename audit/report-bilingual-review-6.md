# Batch bilingual-review-6 — `data/exams/adre-grade-4/general-knowledge-assam-gk/current-affairs/assam-india-current-affairs/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **271** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 268 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 24 | `question_en` | Who is the Union Home Minister of India? | Who received the Union Home Affairs portfolio on 10 June 2024? |
| 24 | `question_as` | ভাৰতৰ কেন্দ্ৰীয় গৃহমন্ত্ৰী কোন? | 2024 চনৰ 10 জুনত কেন্দ্ৰীয় গৃহ পৰিক্ৰমা মন্ত্ৰালয়ৰ দায়িত্ব কোনে পাইছিল? |
| 253 | `question_en` | Which country won the ICC Men's T20 World Cup 2024? | By how many runs did India beat South Africa in the 2024 ICC Men’s T20 World Cup final? |
| 253 | `question_as` | 2024 চনৰ আইচিচি পুৰুষ টি-20 বিশ্বকাপ কোনে জিকিছিল? | 2024 চনৰ আইচিচি পুৰুষৰ টি-20 বিশ্বকাপৰ ফাইনেলত ভাৰতে দক্ষিণ আফ্ৰিকাক কিমান ৰানত পৰাস্ত কৰিছিল? |
| 253 | `options_en` | India / Australia / England / South Africa | 7 runs / 6 runs / 8 runs / 10 runs |
| 253 | `options_as` | ভাৰত / অষ্ট্ৰেলিয়া / ইংলেণ্ড / দক্ষিণ আফ্ৰিকা | 7 ৰান / 6 ৰান / 8 ৰান / 10 ৰান |
| 270 | `question_en` | Who is the Union Home Minister of India? | In the Union portfolio allocation of 10 June 2024, which ministry did Amit Shah hold alongside Home Affairs? |
| 270 | `question_as` | ভাৰতৰ কেন্দ্ৰীয় গৃহমন্ত্ৰী কোন? | 2024 চনৰ 10 জুনৰ কেন্দ্ৰীয় দপ্তৰ বিতৰণত অমিত শ্বাহে গৃহ পৰিক্ৰমাৰ লগতে কোনটো মন্ত্ৰালয়ৰ দায়িত্ব পাইছিল? |
| 270 | `options_en` | Amit Shah / Rajnath Singh / Nirmala Sitharaman / Nitin Gadkari | Cooperation / Defence / Finance / Road Transport and Highways |
| 270 | `options_as` | অমিত শ্বাহ / ৰাজনাথ সিং / নিৰ্মলা সীতাৰমন / নিতিন গাডকাৰী | সমবায় / প্ৰতিৰক্ষা / বিত্ত / পথ পৰিবহণ আৰু ঘাইপথ |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 253 | By how many runs did India beat South Africa in the… | India won the ICC Men's T20 World Cup 2024, the second T20 world title after 2007. The other t… | India scored 176 and South Africa finished on 169. Subtracting the two scores gives a margin of 7 runs. A margin of 6 would requi… |
| 270 | In the Union portfolio allocation of 10 June 2024, … | Amit Shah is the Union Home Minister of India, holding the portfolio since 2019. The other thr… | The June allocation assigned both Home Affairs and Cooperation to Amit Shah. The cooperation portfolio concerns cooperative insti… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-4/general-knowledge-assam-gk/current-affairs/assam-india-current-affairs/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
