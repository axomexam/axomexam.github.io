# Batch curation-ranking-order — `data/exams/assam-police/logical-reasoning/verbal-reasoning/ranking-order/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **60** |
| Questions corrected | **16** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 16 |
| Questions already correct (no change) | 44 |
| Questions removed | **0** |

## Explanations rewritten

16 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | In a row of 45 students, Ravi is 15th from the left… | The row holds 45 persons, and 15 of them stand up to and including the person, so from the oth… | Counting from the left places 14 people before the person in question. Of the 45 people in all, remove those 14 to count everyone… |
| 2 | In a class of 50 students, Sita is 18th from the to… | The row holds 50 persons, and 18 of them stand up to and including the person, so from the oth… | Rank 18 from the top means that 17 students are higher in the list. Subtract the first 18 names from all 50 names to find the 32 … |
| 8 | In a class of 60 students, Mohan is 25th from the t… | The row holds 60 persons, and 25 of them stand up to and including the person, so from the oth… | Rank 25 from the top means that 24 students are higher in the list. Subtract the first 25 names from all 60 names to find the 35 … |
| 16 | In a class of 45 students, A is 17th from the top. … | The row holds 45 persons, and 17 of them stand up to and including the person, so from the oth… | Rank 17 from the top means that 16 students are higher in the list. Subtract the first 17 names from all 45 names to find the 28 … |
| 18 | In a row of 55 persons, Ravi is 22nd from the left.… | The row holds 55 persons, and 22 of them stand up to and including the person, so from the oth… | Counting from the left places 21 people before the person in question. Of the 55 people in all, remove those 21 to count everyone… |
| 26 | In a row of 36 persons, A is 14th from the left. Wh… | The row holds 36 persons, and 14 of them stand up to and including the person, so from the oth… | Counting from the left places 13 people before the person in question. Of the 36 people in all, remove those 13 to count everyone… |
| 27 | In a queue of 48 persons, A is 27th from the front.… | The row holds 48 persons, and 27 of them stand up to and including the person, so from the oth… | The first 27 positions measured from the front include the person being located. This leaves 48 − 27 = 21 people nearer the back.… |
| 32 | In a row of 33 persons, A is 16th from the left. Wh… | The row holds 33 persons, and 16 of them stand up to and including the person, so from the oth… | Counting from the left places 15 people before the person in question. Of the 33 people in all, remove those 15 to count everyone… |
| 36 | In a row of 25 persons, A is 12th from the left. Wh… | The row holds 25 persons, and 12 of them stand up to and including the person, so from the oth… | Counting from the left places 11 people before the person in question. Of the 25 people in all, remove those 11 to count everyone… |
| 39 | In a class of 52 students, A is 24th from the top. … | The row holds 52 persons, and 24 of them stand up to and including the person, so from the oth… | Rank 24 from the top means that 23 students are higher in the list. Subtract the first 24 names from all 52 names to find the 28 … |
| 42 | In a queue of 30 persons, Ravi is 13th from the fro… | The row holds 30 persons, and 13 of them stand up to and including the person, so from the oth… | Counting from the front places 12 people before the person in question. Of the 30 people in all, remove those 12 to count everyon… |
| 45 | In a row of 27 persons, A is 13th from the right. W… | The row holds 27 persons, and 13 of them stand up to and including the person, so from the oth… | Counting from the right places 12 people before the person in question. Of the 27 people in all, remove those 12 to count everyon… |
| 46 | In a row of 40 persons, A is 18th from the left. Wh… | The row holds 40 persons, and 18 of them stand up to and including the person, so from the oth… | Counting from the left places 17 people before the person in question. Of the 40 people in all, remove those 17 to count everyone… |
| 49 | In a row of 60 persons, A is 27th from the left. Wh… | The row holds 60 persons, and 27 of them stand up to and including the person, so from the oth… | Counting from the left places 26 people before the person in question. Of the 60 people in all, remove those 26 to count everyone… |
| 52 | In a class of 38 students, A is 14th from the top. … | The row holds 38 persons, and 14 of them stand up to and including the person, so from the oth… | Rank 14 from the top means that 13 students are higher in the list. Subtract the first 14 names from all 38 names to find the 24 … |
| 57 | In a row of 49 persons, A is 25th from the left. Wh… | The row holds 49 persons, and 25 of them stand up to and including the person, so from the oth… | There are 49 people, an odd number, so position 25 is the middle. Counting from the left, 24 people come before this person. The … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police/logical-reasoning/verbal-reasoning/ranking-order/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
