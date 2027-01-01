# Batch bilingual-review-2 — `data/content/math/trigonometry.json`

## Summary

| | |
|---|---|
| Questions audited | **57** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 56 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 33 | `question_en` | In a right-angled triangle, sin θ = 8/17. Find the value of tan θ. | In a right triangle, the side opposite an acute angle θ is 7 cm and the hypotenuse is 25 cm. What is cot θ? |
| 33 | `question_as` | এটা সমকোণী ত্ৰিভুজত sin θ = 8/17। tan θ ৰ মান নিৰ্ণয় কৰা। | এটা সমকোণী ত্ৰিভুজত সূক্ষ্মকোণ θৰ বিপৰীত বাহু 7 ছেমি আৰু অতিভুজ 25 ছেমি। cot θৰ মান কিমান? |
| 33 | `answer_en` | 8/15 | 24/7 |
| 33 | `answer_as` | 8/15 | 24/7 |
| 33 | `options_en` | 17/15 / 8/15 / 15/17 / 8/17 | 7/24 / 24/7 / 24/25 / 25/7 |
| 33 | `options_as` | 17/15 / 8/15 / 15/17 / 8/17 | 7/24 / 24/7 / 24/25 / 25/7 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 33 | In a right triangle, the side opposite an acute ang… | With opposite 8 and hypotenuse 17, the adjacent side is 15, so tan theta is eight fifteenths. … | By Pythagoras, the adjacent leg has length √(625 − 49) = 24 cm. Cotangent divides the adjacent leg by the opposite leg, giving 24… |

## Verification

```
python3 audit/audit_file.py data/content/math/trigonometry.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
