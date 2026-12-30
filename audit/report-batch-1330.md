This is a new file. Four questions were added. No existing answer keys changed and no questions were removed.

# Batch 1330 — `data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-series/question-002.json`

## Summary

| | |
|---|---|
| Questions audited | **4** |
| Questions added | **4** |
| — question, answer and options supplied | 4 |
| — new bilingual explanations | 4 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Added questions and options

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `question_en` |  | One bar is exchanged for one dot at each step. Which panel completes the strip? |
| 0 | `question_as` |  | প্ৰতি ধাপত এডাল দণ্ডৰ ঠাইত এটা বিন্দু বহে। কোনখন চিত্ৰই শৃংখলাটো সম্পূৰ্ণ কৰিব? |
| 0 | `correct` |  | 2 |
| 0 | `options_en` |  | 5 dots and 3 bars / 4 dots and 2 bars / 5 dots and 2 bars / 6 dots and 1 bars |
| 0 | `options_as` |  | 5টা বিন্দু আৰু 3ডাল দণ্ড / 4টা বিন্দু আৰু 2ডাল দণ্ড / 5টা বিন্দু আৰু 2ডাল দণ্ড / 6টা বিন্দু আৰু 1ডাল দণ্ড |
| 1 | `question_en` |  | Compare the polygon with the row of dots below it. Which pair belongs in the last box? |
| 1 | `question_as` |  | বহুভুজটোৰ বাহুৰ সংখ্যাৰ সৈতে তলৰ বিন্দুবোৰৰ সংখ্যা তুলনা কৰা। শেষৰ ঘৰটোত কোনটো যোৰ বহিব? |
| 1 | `correct` |  | 0 |
| 1 | `options_en` |  | 4 sides and 5 dots / 5 sides and 5 dots / 4 sides and 4 dots / 3 sides and 6 dots |
| 1 | `options_as` |  | 4টা বাহু আৰু 5টা বিন্দু / 5টা বাহু আৰু 5টা বিন্দু / 4টা বাহু আৰু 4টা বিন্দু / 3টা বাহু আৰু 6টা বিন্দু |
| 2 | `question_en` |  | The line turns by the same angle each time. Which option continues both the turn and the change in the dots? |
| 2 | `question_as` |  | প্ৰতিবাৰেই ৰেখাডাল একে কোণত ঘূৰে। ৰেখাৰ ঘূৰ্ণন আৰু বিন্দুৰ সংখ্যাৰ পৰিৱৰ্তন দুয়োটা কোনটো বিকল্পত মিলিছে? |
| 2 | `correct` |  | 3 |
| 2 | `options_en` |  | Vertical line and 2 dots / Horizontal line and 3 dots / Line sloping down to the right and 2 dots / Horizonta… |
| 2 | `options_as` |  | উলম্ব ৰেখা আৰু 2টা বিন্দু / অনুভূমিক ৰেখা আৰু 3টা বিন্দু / সোঁফালে তললৈ হেলনীয়া ৰেখা আৰু 2টা বিন্দু / অনুভূম… |
| 3 | `question_en` |  | Count the sides of the shape and the short bars beneath it. What comes immediately after the hexagon? |
| 3 | `question_as` |  | চিত্ৰখনৰ বাহু আৰু তাৰ তলৰ চুটি দণ্ডবোৰ গণনা কৰা। ষড়ভুজটোৰ ঠিক পিছত কোনখন চিত্ৰ আহিব? |
| 3 | `correct` |  | 1 |
| 3 | `options_en` |  | 7 sides and 5 bars / 7 sides and 6 bars / 6 sides and 6 bars / 8 sides and 7 bars |
| 3 | `options_as` |  | 7টা বাহু আৰু 5ডাল দণ্ড / 7টা বাহু আৰু 6ডাল দণ্ড / 6টা বাহু আৰু 6ডাল দণ্ড / 8টা বাহু আৰু 7ডাল দণ্ড |

## Explanations added

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | One bar is exchanged for one dot at each step. Whic… |  | Five dots and two bars complete the pattern. The dot counts rise from 1 to 4 while the bar counts fall from 6 to 3. A keeps the t… |
| 1 | Compare the polygon with the row of dots below it. … |  | A four-sided shape with five dots comes next. The outline loses one side at each step, from eight to seven to six to five. The do… |
| 2 | The line turns by the same angle each time. Which o… |  | A horizontal line with two dots follows. Each clockwise turn is 45 degrees, so four turns make a half turn. A line without an arr… |
| 3 | Count the sides of the shape and the short bars ben… |  | The next polygon has seven sides and six bars underneath. Starting with the triangle and two bars, every step adds one side and o… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-series/question-002.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
