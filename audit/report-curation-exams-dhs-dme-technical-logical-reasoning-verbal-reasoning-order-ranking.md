# Batch curation-order-ranking — `data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/order-ranking/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **91** |
| Questions corrected | **12** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 12 |
| Questions already correct (no change) | 79 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 52 | `question_en` | In a row of 50 people, A is 22th from the left. What is his position from the right? | In a row of 50 people, A is 22nd from the left. What is his position from the right? |
| 55 | `question_en` | In a row of 60 people, A is 41th from the left. What is his position from the right? | In a row of 60 people, A is 41st from the left. What is his position from the right? |

## Explanations rewritten

12 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 51 | In a row of 40 people, A is 15th from the left. Wha… | The row has 40 people and he is 15th from the left, so 40 - 15 = 25 stand to his right and his… | Counting from the left places 14 people before the person in question. Of the 40 people in all, remove those 14 to count everyone… |
| 52 | In a row of 50 people, A is 22nd from the left. Wha… | The row has 50 people and he is 22nd from the left, so 50 - 22 = 28 stand to his right and his… | Counting from the left places 21 people before the person in question. Of the 50 people in all, remove those 21 to count everyone… |
| 53 | In a row of 36 people, A is 9th from the left. What… | The row has 36 people and he is 9th from the left, so 36 - 9 = 27 stand to his right and his p… | Counting from the left places 8 people before the person in question. Of the 36 people in all, remove those 8 to count everyone f… |
| 54 | In a row of 45 people, A is 30th from the left. Wha… | The row has 45 people and he is 30th from the left, so 45 - 30 = 15 stand to his right and his… | The first 30 positions measured from the left include the person being located. This leaves 45 − 30 = 15 people nearer the right.… |
| 55 | In a row of 60 people, A is 41st from the left. Wha… | The row has 60 people and he is 41st from the left, so 60 - 41 = 19 stand to his right and his… | The first 41 positions measured from the left include the person being located. This leaves 60 − 41 = 19 people nearer the right.… |
| 56 | In a row of 55 people, A is 17th from the left. Wha… | The row has 55 people and he is 17th from the left, so 55 - 17 = 38 stand to his right and his… | Counting from the left places 16 people before the person in question. Of the 55 people in all, remove those 16 to count everyone… |
| 57 | In a row of 48 people, A is 24th from the left. Wha… | The row has 48 people and he is 24th from the left, so 48 - 24 = 24 stand to his right and his… | Counting from the left places 23 people before the person in question. Of the 48 people in all, remove those 23 to count everyone… |
| 58 | In a row of 70 people, A is 35th from the left. Wha… | The row has 70 people and he is 35th from the left, so 70 - 35 = 35 stand to his right and his… | Counting from the left places 34 people before the person in question. Of the 70 people in all, remove those 34 to count everyone… |
| 59 | In a row of 32 people, A is 8th from the left. What… | The row has 32 people and he is 8th from the left, so 32 - 8 = 24 stand to his right and his p… | Counting from the left places 7 people before the person in question. Of the 32 people in all, remove those 7 to count everyone f… |
| 60 | In a row of 64 people, A is 50th from the left. Wha… | The row has 64 people and he is 50th from the left, so 64 - 50 = 14 stand to his right and his… | The first 50 positions measured from the left include the person being located. This leaves 64 − 50 = 14 people nearer the right.… |
| 61 | In a row of 28 people, A is 13th from the left. Wha… | The row has 28 people and he is 13th from the left, so 28 - 13 = 15 stand to his right and his… | Counting from the left places 12 people before the person in question. Of the 28 people in all, remove those 12 to count everyone… |
| 62 | In a row of 80 people, A is 27th from the left. Wha… | The row has 80 people and he is 27th from the left, so 80 - 27 = 53 stand to his right and his… | Counting from the left places 26 people before the person in question. Of the 80 people in all, remove those 26 to count everyone… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/order-ranking/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
