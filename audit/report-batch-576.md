# Batch 576 — `data/content/science/inorganic-chemistry.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 247 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 9 | `question_en` | Which period of the periodic table contains 32 elements? | Which period contains 32 naturally occurring elements? |
| 9 | `question_as` | পৰ্যাবৃত্ত তালিকাৰ কোন পৰ্যায়ত 32টা মৌল আছে? | কোনটো পিৰিয়ডত 32 টা প্ৰাকৃতিকভাৱে পোৱা মৌল আছে? |
| 136 | `question_en` | Which transition element is called the metal of the future? | Which transition metal is known for its high strength-to-weight ratio and corrosion resistance? |
| 136 | `question_as` | ভবিষ্যতৰ ধাতু বুলি কোনটো ট্রানজিচন মৌলক কোৱা হয়? | কোনটো পৰিৱৰ্তন ধাতু তাৰ উচ্চ শক্তি-ওজন অনুপাত আৰু ক্ষয় প্ৰতিৰোধৰ বাবে জনাজাত? |
| 213 | `question_en` | What is the chief ore of magnesium? | Which magnesium ore is mainly magnesium carbonate? |
| 213 | `question_as` | মেগনেছিয়ামৰ মুখ্য আয়স কোনটো? | কোনটো মেগনেছিয়াম আয়ৰ মূলতঃ মেগনেছিয়াম কাৰ্বনেট? |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 9 | Which period contains 32 naturally occurring elemen… | The sixth period contains 32 elements, including the lanthanides. The sixth period is the corr… | Period 6 contains 32 naturally occurring elements, from caesium to radon; period 7 also has 32 slots but most of its elements are… |
| 136 | Which transition metal is known for its high streng… | Titanium is called the metal of the future due to its strength, light weight and corrosion res… | Titanium has a high strength-to-weight ratio and resists corrosion, so it is used in aircraft and implants. |
| 213 | Which magnesium ore is mainly magnesium carbonate? | Magnesite (MgCO3) is the chief ore of magnesium. Magnesite is the correct choice here. The met… | Magnesite is magnesium carbonate, MgCO3; dolomite is a calcium-magnesium carbonate and carnallite is a chloride. |

## Verification

```
python3 audit/audit_file.py data/content/science/inorganic-chemistry.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
