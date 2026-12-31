# Batch curation-ranking-order — `data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/ranking-order/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **56** |
| Questions corrected | **12** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 11 |
| Questions already correct (no change) | 44 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 46 | `question_en` | In a row of five friends, A is taller than B but shorter than C. D is taller than C. Who is the tallest? | Among four friends, A is taller than B but shorter than C. D is taller than C. Who is tallest? |
| 46 | `question_as` | পাঁচজন বন্ধুৰ শাৰীত A, B তকৈ ওখ কিন্তু C তকৈ চুটি। D, C তকৈ ওখ। আটাইতকৈ ওখ কোন? | চাৰিজন বন্ধুৰ মাজত A, B তকৈ ওখ কিন্তু C তকৈ চুটি। D, C তকৈ ওখ। আটাইতকৈ ওখ কোন? |
| 53 | `question_en` | If 1st is Anil, 2nd is Bina, 3rd is Chand and 4th is Deep in a race, who finished last? | If 1st is Anil, 2nd is Bina, 3rd is Chand and 4th is Deep in a race with four finishers, who finished last? |
| 53 | `question_as` | দৌৰত প্ৰথম অনিল, দ্বিতীয় বিনা, তৃতীয় চন্দ আৰু চতুৰ্থ দীপ হ'লে শেষত কোনে দৌৰ শেষ কৰিলে? | চাৰিজনে সম্পূৰ্ণ কৰা দৌৰত প্ৰথম অনিল, দ্বিতীয় বিনা, তৃতীয় চন্দ আৰু চতুৰ্থ দীপ হ'লে শেষত কোনে দৌৰ শেষ কৰিলে? |

## Explanations rewritten

11 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 10 | In a row of 20 persons, a person is 7th from the le… | The row holds 20 persons and the person stands at place 7 from the left, so there are 20 − 7 =… | Counting from the left places 6 people before the person in question. Of the 20 people in all, remove those 6 to count everyone f… |
| 11 | In a row of 25 persons, a person is 10th from the l… | The row holds 25 persons and the person stands at place 10 from the left, so there are 25 − 10… | Counting from the left places 9 people before the person in question. Of the 25 people in all, remove those 9 to count everyone f… |
| 12 | In a row of 30 persons, a person is 12th from the l… | The row holds 30 persons and the person stands at place 12 from the left, so there are 30 − 12… | Counting from the left places 11 people before the person in question. Of the 30 people in all, remove those 11 to count everyone… |
| 13 | In a row of 15 persons, a person is 6th from the le… | The row holds 15 persons and the person stands at place 6 from the left, so there are 15 − 6 =… | Counting from the left places 5 people before the person in question. Of the 15 people in all, remove those 5 to count everyone f… |
| 14 | In a row of 18 persons, a person is 11th from the l… | The row holds 18 persons and the person stands at place 11 from the left, so there are 18 − 11… | The first 11 positions measured from the left include the person being located. This leaves 18 − 11 = 7 people nearer the right. … |
| 15 | In a row of 22 persons, a person is 14th from the l… | The row holds 22 persons and the person stands at place 14 from the left, so there are 22 − 14… | The first 14 positions measured from the left include the person being located. This leaves 22 − 14 = 8 people nearer the right. … |
| 16 | In a row of 45 persons, a person is 19th from the l… | The row holds 45 persons and the person stands at place 19 from the left, so there are 45 − 19… | Counting from the left places 18 people before the person in question. Of the 45 people in all, remove those 18 to count everyone… |
| 17 | In a row of 50 persons, a person is 33rd from the l… | The row holds 50 persons and the person stands at place 33 from the left, so there are 50 − 33… | The first 33 positions measured from the left include the person being located. This leaves 50 − 33 = 17 people nearer the right.… |
| 18 | In a row of 12 persons, a person is 2nd from the le… | The row holds 12 persons and the person stands at place 2 from the left, so there are 12 − 2 =… | Counting from the left places 1 people before the person in question. Of the 12 people in all, remove those 1 to count everyone f… |
| 19 | In a row of 28 persons, a person is 17th from the l… | The row holds 28 persons and the person stands at place 17 from the left, so there are 28 − 17… | The first 17 positions measured from the left include the person being located. This leaves 28 − 17 = 11 people nearer the right.… |
| 46 | Among four friends, A is taller than B but shorter … | D is taller than C, C is taller than A, and A is taller than B, so the chain reads D > C > A >… | Start with B and A. Since A is taller, B comes before A in increasing order. C is taller than A and D is taller than C. This give… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/ranking-order/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
