# Batch 575 — `data/content/science/industrial-chemistry.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 246 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 29 | `question_en` | What is the chemical formula of bleaching powder? | Which compound is the main active ingredient of bleaching powder? |
| 29 | `question_as` | ব্লিচিং পাউদাৰৰ ৰাসায়নিক সংকেত কি? | ব্লিচিং পাউডাৰৰ মূল সক্ৰিয় উপাদান কোনটো যৌগ? |
| 29 | `answer_en` | Ca(OCl)2 | Calcium hypochlorite |
| 29 | `answer_as` | Ca(OCl)2 | কেলচিয়াম হাইপ’ক্ল’ৰাইট |
| 29 | `options_en` | CaCO3 / CaO / Ca(OH)2 / Ca(OCl)2 | CaCO3 / CaO / Ca(OH)2 / Calcium hypochlorite |
| 29 | `options_as` | CaCO3 / কেলচিয়াম অক্সাইড (CaO) / Ca(OH)2 / Ca(OCl)2 | CaCO3 / কেলচিয়াম অক্সাইড (CaO) / Ca(OH)2 / কেলচিয়াম হাইপ’ক্ল’ৰাইট |
| 69 | `question_en` | What is the name of the process in which heavy oils are heated under pressure to yield lighter fractions? | Which cracking process uses a catalyst to convert heavy oils into lighter fractions? |
| 69 | `question_as` | ভাৰী তেলবোৰক চাপত গৰম কৰি হালকা ভগ্নাংশ উৎপন্ন কৰা পদ্ধতিটোৰ নাম কি? | কোনটো ক্ৰেকিং প্ৰক্ৰিয়াই গধুৰ তেলক পাতল ভগ্নাংশলৈ ৰূপান্তৰ কৰিবলৈ অনুঘটক ব্যৱহাৰ কৰে? |
| 205 | `question_en` | What is the chemical formula of bauxite? | What is the formula of gibbsite, the main aluminium mineral in bauxite? |
| 205 | `question_as` | বক্সাইটৰ ৰাসায়নিক সংকেত কি? | বক্সাইটৰ মূল এলুমিনিয়াম খনিজ গিবছাইটৰ সূত্ৰ কি? |
| 232 | `answer_en` | About 550 times | About 500 times |
| 232 | `answer_as` | প্ৰায় 550 গুণ | প্ৰায় 500 গুণ |
| 232 | `options_en` | About 550 times / About 5000 times / About 50 times / About 5 times | About 500 times / About 5000 times / About 50 times / About 5 times |
| 232 | `options_as` | প্ৰায় 550 গুণ / প্ৰায় 5000 গুণ / প্ৰায় 50 গুণ / প্ৰায় 5 গুণ | প্ৰায় 500 গুণ / প্ৰায় 5000 গুণ / প্ৰায় 50 গুণ / প্ৰায় 5 গুণ |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 69 | Which cracking process uses a catalyst to convert h… | Heavy oils are heated under pressure to yield lighter fractions in catalytic cracking. Catalyt… | Catalytic cracking uses heat and a catalyst to break heavy oil molecules into lighter, more valuable fractions. |
| 232 | How many times sweeter is saccharin than sugar? | Saccharin is about 550 times sweeter than sucrose (sugar). About 550 times is the correct choi… | Saccharin is about 500 times sweeter than sucrose, but it has a bitter or metallic aftertaste at high concentrations. |

## Verification

```
python3 audit/audit_file.py data/content/science/industrial-chemistry.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
