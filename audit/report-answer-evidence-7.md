# Batch answer-evidence-7 — `data/exams/adre-grade-3/general-knowledge-assam-gk/india-general-knowledge/indian-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **326** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 324 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 286 | `question_en` | Which is the largest producer of limestone in India? | Which state led India’s limestone production in 2022–23 according to the Indian Bureau of Mines? |
| 286 | `question_as` | ভাৰতত চূণশিলৰ আটাইতকৈ ডাঙৰ উৎপাদক কোন? | ভাৰতীয় খনি ব্যুৰোৰ তথ্য অনুসৰি 2022–23 বৰ্ষত চূণশিল উৎপাদনত ভাৰতৰ কোনখন ৰাজ্য আগবাঢ়ি আছিল? |
| 305 | `question_en` | Which is the largest island of India in the Arabian Sea? | Which individual island has the largest land area in the Lakshadweep archipelago? |
| 305 | `question_as` | আৰৱ সাগৰত ভাৰতৰ আটাইতকৈ ডাঙৰ দ্বীপ কোন? | লাক্ষাদ্বীপ দ্বীপপুঞ্জৰ একক দ্বীপসমূহৰ ভিতৰত কোনটোৰ মাটিকালি সৰ্বাধিক? |
| 305 | `options_en` | Kavaratti / Lakshadweep / Minicoy / Bangaram | Kavaratti / Andrott / Minicoy / Bangaram |
| 305 | `options_as` | কাভাৰত্তী / লাক্ষাদ্বীপ / মিনিকয় / বাংগাৰম | কাভাৰত্তী / আন্দ্ৰোত্ত / মিনিকয় / বাংগাৰম |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 286 | Which state led India’s limestone production in 202… | Rajasthan is one of the largest producers of limestone in India. The other three options — And… | Rajasthan accounted for about 23 per cent of national limestone production. Andhra Pradesh contributed about 13 per cent, Madhya … |
| 305 | Which individual island has the largest land area i… | Lakshadweep is the largest island group of India in the Arabian Sea. The other three options —… | The Lakshadweep administration lists Andrott at 4.90 square kilometres, the largest land area among its islands. Kavaratti is the… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/general-knowledge-assam-gk/india-general-knowledge/indian-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
