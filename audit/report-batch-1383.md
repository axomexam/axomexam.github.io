# Batch 1383 — `data/exams/dhs-dme-technical/numerical-aptitude/data-combinatorics/permutation-combination/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **95** |
| Questions corrected | **95** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 95 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 63 | `question_en` | Find the number of distinct arrangements of the letters of the word APPLE. | Find the number of distinct arrangements of the letters of the word HAPPY. |
| 63 | `question_as` | APPLE শব্দৰ আখৰবোৰৰ পৰা পোৱা বিভিন্ন বিন্যাসৰ সংখ্যা নিৰ্ণয় কৰা। | HAPPY শব্দটোৰ আখৰবোৰেৰে গঠন কৰিব পৰা ভিন্ন বিন্যাসৰ সংখ্যা নিৰ্ণয় কৰা। |

## Explanations rewritten

95 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | The number of ways of selecting 3 persons out of 8 … | Selection ignores order, so use 8C3 = (8 × 7 × 6)/(3 × 2 × 1) = 56. The value 336 would be 8P3… | Choosing a group without caring about the order is a combination, so the count is 8C3 = (8 x 7 x 6)/(3 x 2 x 1) = 56. 336 is 8P3,… |
| 1 | The number of distinct arrangements of the letters … | There are five letters with P repeated twice, so the count is 5!/2! = 120/2 = 60. | The word APPLE has five letters with P repeated twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! without dividing by … |
| 2 | Find the value of 7P3. | 7P3 counts arrangements where order matters: 7!/(7−3)! = 7 × 6 × 5 = 210. | A permutation counts ordered selections, so 7P3 = 7 x 6 x 5 = 210. 35 is 7C3, the unordered count, 105 is half of the permutation… |
| 3 | Find the value of 8P2. | 8P2 counts arrangements where order matters: 8!/(8−2)! = 8 × 7 = 56. | 8P2 = 8 x 7 = 56. 28 is 8C2, which forgets that the two chosen items can swap places, 112 is twice the answer, and 40320 is 8!, t… |
| 4 | Find the value of 9P4. | 9P4 counts arrangements where order matters: 9!/(9−4)! = 9 × 8 × 7 × 6 = 3,024. | 9P4 = 9 x 8 x 7 x 6 = 3024. 126 is 9C4, 6048 is twice the permutation, and 1512 is half of it. Check: 9P4, four items taken in or… |
| 5 | Find the value of 6P3. | 6P3 counts arrangements where order matters: 6!/(6−3)! = 6 × 5 × 4 = 120. | 6P3 = 6 x 5 x 4 = 120. 20 is 6C3, 60 is half the permutation, and 240 is twice it. Check: 6P3, the ordered selections of three fr… |
| 6 | Find the value of 10P2. | 10P2 counts arrangements where order matters: 10!/(10−2)! = 10 × 9 = 90. | 10P2 = 10 x 9 = 90. 45 is 10C2, 180 is twice the answer, and 3628800 is 10!, the arrangement of all ten. Check: 10P2 equals 90 or… |
| 7 | Find the value of 10C3. | 10C3 counts selections where order does not matter: 10!/(3!×7!) = 120. | 10C3 = (10 x 9 x 8)/(3 x 2 x 1) = 720/6 = 120. 720 is the numerator 10P3 before dividing by 3!, 240 is twice the combination, and… |
| 8 | Find the value of 12C4. | 12C4 counts selections where order does not matter: 12!/(4!×8!) = 495. | 12C4 = (12 x 11 x 10 x 9)/(4 x 3 x 2 x 1) = 11880/24 = 495. 11880 is 12P4 before dividing by 4!, 990 is twice the combination, an… |
| 9 | Find the value of 9C2. | 9C2 counts selections where order does not matter: 9!/(2!×7!) = 36. | 9C2 = (9 x 8)/(2 x 1) = 72/2 = 36. 72 is 9P2, which counts each pair twice, 18 is half the combination, and 9 is the number itsel… |
| 10 | Find the value of 15C3. | 15C3 counts selections where order does not matter: 15!/(3!×12!) = 455. | 15C3 = (15 x 14 x 13)/(3 x 2 x 1) = 2730/6 = 455. 2730 is 15P3 before dividing by 3!, 910 is twice the combination, and 227 is a … |
| 11 | Find the value of 8C5. | 8C5 counts selections where order does not matter: 8!/(5!×3!) = 56. | 8C5 is the same as 8C3, because choosing five to take is choosing three to leave: (8 x 7 x 6)/6 = 56. 6720 is 8P5, 112 is twice t… |
| 12 | Find the number of distinct arrangements of the let… | The word has 5 letters with repetitions {'L': 2, 'E': 2, 'V': 1}. Arrangements = 5!/(product o… | LEVEL has five letters with L twice and E twice, so the arrangements are 5!/(2! x 2!) = 120/4 = 30. 120 is 5! without any divisio… |
| 13 | Find the number of distinct arrangements of the let… | The word has 6 letters with repetitions {'B': 1, 'A': 3, 'N': 2}. Arrangements = 6!/(product o… | BANANA has six letters: B once, A three times and N twice, so the arrangements are 6!/(3! x 2!) = 720/12 = 60. 720 is 6! with no … |
| 14 | Find the number of distinct arrangements of the let… | The word has 5 letters with repetitions {'A': 2, 'S': 2, 'M': 1}. Arrangements = 5!/(product o… | ASSAM has five letters with A twice and S twice, so the arrangements are 5!/(2! x 2!) = 120/4 = 30. 120 is 5! with no division, 6… |
| 15 | Find the number of distinct arrangements of the let… | The word has 5 letters with repetitions {'I': 2, 'N': 1, 'D': 1, 'A': 1}. Arrangements = 5!/(p… | INDIA has five letters with I twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! with no division, 30 divides by 2! twi… |
| 16 | Find the number of distinct arrangements of the let… | The word has 9 letters with repetitions {'C': 1, 'O': 1, 'M': 2, 'I': 1, 'T': 2, 'E': 2}. Arra… | COMMITTEE has nine letters with M, T and E each repeated twice, so the arrangements are 9!/(2! x 2! x 2!) = 362880/8 = 45360. 362… |
| 17 | In how many ways can a committee of 3 members be se… | Selection order does not matter, so use 10C3 = 120. | A committee is a set, so the order of the three members does not matter: 10C3 = (10 x 9 x 8)/6 = 120. 720 is 10P3, which seats th… |
| 18 | In how many ways can a committee of 5 members be se… | Selection order does not matter, so use 12C5 = 792. | The number of committees is 12C5 = 12C7 = (12 x 11 x 10 x 9 x 8)/(5 x 4 x 3 x 2 x 1) = 95040/120 = 792. 95040 is 12P5 before divi… |
| 19 | In how many ways can a committee of 4 members be se… | Selection order does not matter, so use 8C4 = 70. | The count is 8C4 = (8 x 7 x 6 x 5)/(4 x 3 x 2 x 1) = 1680/24 = 70. 1680 is 8P4 before dividing by 4!, 140 is twice the answer, an… |
| 20 | In how many ways can a committee of 2 members be se… | Selection order does not matter, so use 15C2 = 105. | The number of pairs is 15C2 = (15 x 14)/2 = 105. 210 is 15P2, which counts each pair in both orders, 52 is a wrong division, and … |
| 21 | In how many ways can a committee of 3 members be se… | Selection order does not matter, so use 9C3 = 84. | The count is 9C3 = (9 x 8 x 7)/6 = 84. 504 is 9P3, which orders the three members, 168 is twice the answer, and 42 is half of it.… |
| 22 | In how many ways can 5 people be seated around a ci… | Circular arrangements = (n-1)! = 4! = 24. | In a circle only the order round the table matters, so one person is fixed and the rest are arranged: (5 - 1)! = 4! = 24. 120 is … |
| 23 | In how many ways can 6 people be seated around a ci… | Circular arrangements = (n-1)! = 5! = 120. | Fixing one person leaves five to arrange round the table, so the count is (6 - 1)! = 5! = 120. 720 is 6!, the straight-line count… |
| 24 | In how many ways can 7 people be seated around a ci… | Circular arrangements = (n-1)! = 6! = 720. | The circular count is (7 - 1)! = 6! = 720. 5040 is 7!, which treats rotations as different, 1440 is twice the answer, and 360 is … |
| 25 | In how many ways can 8 people be seated around a ci… | Circular arrangements = (n-1)! = 7! = 5040. | The count is (8 - 1)! = 7! = 5040. 40320 is 8!, the row arrangement, 10080 is twice the answer, and 2520 is half of it. Check: ei… |
| 26 | In a meeting of 10 people, each person shakes hands… | Each pair of the 10 people shakes hands once, so count the pairs: 10C2 = 10×9/2 = 45. | Each handshake joins two people, so the count is the number of pairs: 10C2 = (10 x 9)/2 = 45. 90 is 10P2, which counts every hand… |
| 27 | In a meeting of 12 people, each person shakes hands… | Each pair of the 12 people shakes hands once, so count the pairs: 12C2 = 12×11/2 = 66. | The handshakes are the pairs of twelve people: 12C2 = (12 x 11)/2 = 66. 132 is 12P2, which double counts, 144 is the square of 12… |
| 28 | In a meeting of 15 people, each person shakes hands… | Each pair of the 15 people shakes hands once, so count the pairs: 15C2 = 15×14/2 = 105. | The count is 15C2 = (15 x 14)/2 = 105. 210 is 15P2 with the double count, 225 is the square of 15, and 16 is one more than the nu… |
| 29 | In a meeting of 20 people, each person shakes hands… | Each pair of the 20 people shakes hands once, so count the pairs: 20C2 = 20×19/2 = 190. | The count is 20C2 = (20 x 19)/2 = 190. 380 is 20P2, which counts each pair twice, 400 is the square of 20, and 21 is one more tha… |
| 30 | In a meeting of 8 people, each person shakes hands … | Each pair of the 8 people shakes hands once, so count the pairs: 8C2 = 8×7/2 = 28. | The count is 8C2 = (8 x 7)/2 = 28. 56 is 8P2, which counts both orders of each pair, 64 is the square of 8, and 9 is one more tha… |
| 31 | How many 3-digit numbers can be formed using 5 dist… | First place has 5 choices, then 4, and so on: 5P3 = 60. | The hundreds place can take any of 5 digits, then the tens any of the 4 left, then the units any of the 3 left: 5 x 4 x 3 = 60. 1… |
| 32 | How many 3-digit numbers can be formed using 6 dist… | First place has 6 choices, then 5, and so on: 6P3 = 120. | Each of the three places can take any of the six digits, and no digit repeats, so the count is 6 x 5 x 4 = 120. 216 is 6 cubed, w… |
| 33 | How many 2-digit numbers can be formed using 4 dist… | First place has 4 choices, then 3, and so on: 4P2 = 12. | The tens place takes any of 4 digits and the units any of the remaining 3, so the count is 4 x 3 = 12. 16 is 4 squared, which all… |
| 34 | How many 3-digit numbers can be formed using 7 dist… | First place has 7 choices, then 6, and so on: 7P3 = 210. | The places take 7, then 6, then 5 digits: 7 x 6 x 5 = 210. 343 is 7 cubed, which allows repetition, 35 is 7C3 and 420 doubles the… |
| 35 | How many 3-digit numbers can be formed using 4 digi… | Each place has 4 choices, so the count is 4^3 = 64. | When repetition is allowed each of the three places can take any of the four digits, so the count is 4 x 4 x 4 = 64. 24 is 4!, th… |
| 36 | How many 2-digit numbers can be formed using 3 digi… | Each place has 3 choices, so the count is 3^2 = 9. | With repetition allowed both places take any of the three digits, so the count is 3 x 3 = 9. 6 is 3!, the count without repetitio… |
| 37 | How many 2-digit numbers can be formed using 5 digi… | Each place has 5 choices, so the count is 5^2 = 25. | Each place can take any of the five digits, so the count is 5 x 5 = 25. 20 is 5 x 4, the count without repetition, 10 is 5 + 5, a… |
| 38 | A committee of 3 is to be formed from 5 men and 4 w… | Choose 1 man from 5 and 2 women from 4: 5C1 × 4C2 = 30. | The single man is chosen from 5 men and the two women from 4 women: 5C1 x 4C2 = 5 x 6 = 30. 84 is 9C3, the count if the gender co… |
| 39 | A committee of 2 is to be formed from 6 men and 3 w… | Choose 1 man from 6 and 1 women from 3: 6C1 × 3C1 = 18. | One man comes from 6 and one woman from 3: 6C1 x 3C1 = 6 x 3 = 18. 36 is 9C2 with the condition dropped, 28 is 8C2, and 19 is a w… |
| 40 | A committee of 2 is to be formed from 4 men and 4 w… | Choose 1 man from 4 and 1 women from 4: 4C1 × 4C1 = 16. | One man from 4 and one woman from 4 gives 4C1 x 4C1 = 4 x 4 = 16. 28 is 8C2 without the condition, 32 doubles the answer, and 24 … |
| 41 | A committee of 3 is to be formed from 10 people of … | Total committees = 10C3 = 120; all-men committees = 6C3 = 20. At least one woman = 100. | It is quicker to subtract the all-men committees from the total: 10C3 - 6C3 = 120 - 20 = 100. 120 is every committee of three, 20… |
| 42 | A committee of 3 is to be formed from 12 people of … | Total committees = 12C3 = 220; all-men committees = 7C3 = 35. At least one woman = 185. | Total committees minus all-men committees: 12C3 - 7C3 = 220 - 35 = 185. 220 is all committees, 35 is the all-men count, and 255 a… |
| 43 | A committee of 3 is to be formed from 9 people of w… | Total committees = 9C3 = 84; all-men committees = 5C3 = 10. At least one woman = 74. | Subtracting the all-men committees: 9C3 - 5C3 = 84 - 10 = 74. 84 is all committees, 10 is the all-men count, and 94 adds them. Ch… |
| 44 | Find the number of diagonals of a polygon with 6 si… | Diagonals = n(n-3)/2 = 6(6-3)/2 = 9. | A hexagon has six vertices, and the segments joining them number 6C2 = 15; six of those are the sides, so the diagonals are 15 - … |
| 45 | Find the number of diagonals of a polygon with 8 si… | Diagonals = n(n-3)/2 = 8(8-3)/2 = 20. | The vertices give 8C2 = 28 joining segments, and eight of them are sides, so the diagonals are 28 - 8 = 20. 28 is all segments, 4… |
| 46 | Find the number of diagonals of a polygon with 10 s… | Diagonals = n(n-3)/2 = 10(10-3)/2 = 35. | Ten vertices give 10C2 = 45 segments, and ten are sides, so the diagonals are 45 - 10 = 35. 45 is all segments, 70 doubles the an… |
| 47 | Find the number of diagonals of a polygon with 12 s… | Diagonals = n(n-3)/2 = 12(12-3)/2 = 54. | Twelve vertices give 12C2 = 66 segments, and twelve are sides, so the diagonals are 66 - 12 = 54. 66 is all segments, 108 doubles… |
| 48 | Find the number of diagonals of a polygon with 15 s… | Diagonals = n(n-3)/2 = 15(15-3)/2 = 90. | Fifteen vertices give 15C2 = 105 segments, and fifteen are sides, so the diagonals are 105 - 15 = 90. 105 is all segments, 180 do… |
| 49 | In how many ways can 3 distinct balls be distribute… | Each ball has 2 choices, so the count is 2^3 = 8. | Each ball independently goes to one of two boxes, so the count is 2^3 = 8. 16 is 2^4, the count for four balls, 3 is the number o… |
| 50 | In how many ways can 4 distinct balls be distribute… | Each ball has 3 choices, so the count is 3^4 = 81. | Every ball has three choices, so the count is 3^4 = 81. 162 doubles the answer, 4 is the number of balls, and 0 would mean no dis… |
| 51 | In how many ways can 5 distinct balls be distribute… | Each ball has 2 choices, so the count is 2^5 = 32. | Each of the five balls picks one of two boxes, so the count is 2^5 = 32. 64 is 2^6, the count for six balls, 10 is 5 x 2, and 0 w… |
| 52 | Find the value of 6P2. | Arranging 2 out of 6 respects order, so use 6P2 = 6!/(6−2)! = 6 × 5 = 30. | 6P2 = 6 x 5 = 30. 15 is 6C2, which counts each pair once instead of twice, 60 doubles the answer, and 720 is 6!. Check: 6P2 equal… |
| 53 | Find the value of 7P4. | Arranging 4 out of 7 respects order, so use 7P4 = 7!/(7−4)! = 7 × 6 × 5 × 4 = 840. | 7P4 = 7 x 6 x 5 x 4 = 840. 35 is 7C4, 420 is half the permutation, and 1680 doubles it. Check: 7P4, four items in order from seve… |
| 54 | Find the value of 8P3. | Arranging 3 out of 8 respects order, so use 8P3 = 8!/(8−3)! = 8 × 7 × 6 = 336. | 8P3 = 8 x 7 x 6 = 336. 56 is 8C3, 168 is half the permutation, and 672 doubles it. Check: 8P3 equals 336 ordered selections. Thre… |
| 55 | Find the value of 9P3. | Arranging 3 out of 9 respects order, so use 9P3 = 9!/(9−3)! = 9 × 8 × 7 = 504. | 9P3 = 9 x 8 x 7 = 504. 84 is 9C3, 252 is half the permutation, and 1008 doubles it. Check: 9P3 equals 504 ordered selections. Thr… |
| 56 | Find the value of 11C2. | Choosing 2 from 11 ignores order, so use 11C2 = 11!/(2!×9!) = (11 × 10)/(2 × 1) = 55. | 11C2 = (11 x 10)/2 = 55. 110 is 11P2, which counts each pair twice, 27 is a wrong division, and 11 is the number itself. Check: 1… |
| 57 | Find the value of 13C3. | Choosing 3 from 13 ignores order, so use 13C3 = 13!/(3!×10!) = (13 × 12 × 11)/(3 × 2 × 1) = 28… | 13C3 = (13 x 12 x 11)/6 = 1716/6 = 286. 1716 is 13P3 before dividing by 3!, 572 doubles the answer, and 143 halves it. Check: 13C… |
| 58 | Find the value of 7C3. | Choosing 3 from 7 ignores order, so use 7C3 = 7!/(3!×4!) = (7 × 6 × 5)/(3 × 2 × 1) = 35. | 7C3 = (7 x 6 x 5)/6 = 35. 210 is 7P3, which orders the three items, 70 doubles the answer, and 17 is a wrong division. Check: 7C3… |
| 59 | Find the value of 10C4. | Choosing 4 from 10 ignores order, so use 10C4 = 10!/(4!×6!) = (10 × 9 × 8 × 7)/(4 × 3 × 2 × 1)… | 10C4 = (10 x 9 x 8 x 7)/(4 x 3 x 2 x 1) = 5040/24 = 210. 5040 is 10P4 before dividing by 4!, 420 doubles the answer, and 105 halv… |
| 60 | Find the value of 6C2. | Choosing 2 from 6 ignores order, so use 6C2 = 6!/(2!×4!) = (6 × 5)/(2 × 1) = 15. | 6C2 = (6 x 5)/2 = 15. 30 is 6P2, which counts each pair in both orders, 7 is one more than the number itself, and 6 is the number… |
| 61 | Find the number of distinct arrangements of the let… | Arrangements = 11!/(product of repeated factorials) = 34650. | MISSISSIPPI has eleven letters: M once, I four times, S four times and P twice, so the arrangements are 11!/(4! x 4! x 2!) = 3991… |
| 62 | Find the number of distinct arrangements of the let… | Arrangements = 6!/(product of repeated factorials) = 180. | LETTER has six letters with T twice and E twice, so the arrangements are 6!/(2! x 2!) = 720/4 = 180. 720 is 6! with no division, … |
| 63 | Find the number of distinct arrangements of the let… | Arrangements = 5!/(product of repeated factorials) = 60. | HAPPY has five letters with P twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! with no division, 30 divides by 2! twi… |
| 64 | Find the number of distinct arrangements of the let… | Arrangements = 7!/(product of repeated factorials) = 1260. | BALLOON has seven letters with L twice and O twice, so the arrangements are 7!/(2! x 2!) = 5040/4 = 1260. 5040 is 7! with no divi… |
| 65 | In how many ways can a committee of 2 members be se… | Choosing 2 from 14 ignores order, so use 14C2 = 14!/(2!×12!) = (14 × 13)/(2 × 1) = 91. | The number of pairs is 14C2 = (14 x 13)/2 = 91. 182 is 14P2, which counts each pair twice, 45 is 10C2, and 14 is the number of pe… |
| 66 | In how many ways can a committee of 3 members be se… | Choosing 3 from 20 ignores order, so use 20C3 = 20!/(3!×17!) = (20 × 19 × 18)/(3 × 2 × 1) = 1,… | The count is 20C3 = (20 x 19 x 18)/6 = 6840/6 = 1140. 6840 is 20P3 before dividing by 3!, 2280 doubles the answer, and 570 halves… |
| 67 | In how many ways can a committee of 4 members be se… | Choosing 4 from 11 ignores order, so use 11C4 = 11!/(4!×7!) = (11 × 10 × 9 × 8)/(4 × 3 × 2 × 1… | The count is 11C4 = (11 x 10 x 9 x 8)/24 = 7920/24 = 330. 7920 is 11P4 before dividing by 4!, 660 doubles the answer, and 165 hal… |
| 68 | In how many ways can 9 people be seated around a ci… | Circular arrangements = (n-1)! = 40320. | The circular count is (9 - 1)! = 8! = 40320. 362880 is 9!, the row arrangement, 80640 doubles the answer, and 20160 halves it. Ch… |
| 69 | In how many ways can 10 people be seated around a c… | Circular arrangements = (n-1)! = 362880. | The count is (10 - 1)! = 9! = 362880. 3628800 is 10!, which counts the ten rotations as different, 725760 doubles the answer, and… |
| 70 | In how many ways can 12 people be seated around a c… | Circular arrangements = (n-1)! = 39916800. | The count is (12 - 1)! = 11! = 39916800. 479001600 is 12!, the row arrangement, 79833600 doubles the answer, and 19958400 halves … |
| 71 | In a meeting of 6 people, each person shakes hands … | Each pair of the 6 people shakes hands once, so count the pairs: 6C2 = 6×5/2 = 15. | The handshakes are the pairs of six people: 6C2 = (6 x 5)/2 = 15. 30 is 6P2, which counts each handshake twice, 36 is the square … |
| 72 | In a meeting of 9 people, each person shakes hands … | Each pair of the 9 people shakes hands once, so count the pairs: 9C2 = 9×8/2 = 36. | The count is 9C2 = (9 x 8)/2 = 36. 72 is 9P2 with the double count, 81 is the square of 9, and 10 is one more than the number of … |
| 73 | In a meeting of 11 people, each person shakes hands… | Each pair of the 11 people shakes hands once, so count the pairs: 11C2 = 11×10/2 = 55. | The count is 11C2 = (11 x 10)/2 = 55. 110 is 11P2, which counts each pair twice, 121 is the square of 11, and 12 is one more than… |
| 74 | In a meeting of 25 people, each person shakes hands… | Each pair of the 25 people shakes hands once, so count the pairs: 25C2 = 25×24/2 = 300. | The count is 25C2 = (25 x 24)/2 = 300. 600 is 25P2 with the double count, 625 is the square of 25, and 26 is one more than the nu… |
| 75 | How many 2-digit numbers can be formed using 8 dist… | Arranging 2 out of 8 respects order, so use 8P2 = 8!/(8−2)! = 8 × 7 = 56. | The tens place takes any of 8 digits and the units any of the 7 left, so the count is 8 x 7 = 56. 64 is 8 squared, which allows r… |
| 76 | Find the number of diagonals of a polygon with 7 si… | A polygon with 7 sides has n(n−3)/2 diagonals = 7(7−3)/2 = 7×4/2 = 14. | Seven vertices give 7C2 = 21 segments, and seven are sides, so the diagonals are 21 - 7 = 14. 21 is all segments, 28 doubles the … |
| 77 | Find the number of diagonals of a polygon with 9 si… | A polygon with 9 sides has n(n−3)/2 diagonals = 9(9−3)/2 = 9×6/2 = 27. | Nine vertices give 9C2 = 36 segments, and nine are sides, so the diagonals are 36 - 9 = 27. 36 is all segments, 54 doubles the an… |
| 78 | Find the number of diagonals of a polygon with 11 s… | A polygon with 11 sides has n(n−3)/2 diagonals = 11(11−3)/2 = 11×8/2 = 44. | Eleven vertices give 11C2 = 55 segments, and eleven are sides, so the diagonals are 55 - 11 = 44. 55 is all segments, 88 doubles … |
| 79 | In how many ways can 2 distinct balls be distribute… | Each of the 2 distinct balls has 3 boxes to choose from, so the choices multiply: 3^2 = 9. | Each of the two balls picks one of three boxes, so the count is 3^2 = 9. 6 is 3!, the arrangements of three objects, 18 doubles t… |
| 80 | In how many ways can 3 distinct balls be distribute… | Each of the 3 distinct balls has 3 boxes to choose from, so the choices multiply: 3^3 = 27. | Each of the three balls has three choices, so the count is 3^3 = 27. 6 is 3!, 54 doubles the answer, and 1 would mean every ball … |
| 81 | A committee of 3 is to be formed from 4 men and 5 w… | Choose the required number from each group and multiply: 4C1 × 5C2 = 4 × 10 = 40. | One man is chosen from 4 and two women from 5: 4C1 x 5C2 = 4 x 10 = 40. 84 is 9C3 with the condition dropped, 80 doubles the answ… |
| 82 | A committee of 2 is to be formed from 5 men and 5 w… | Choose the required number from each group and multiply: 5C1 × 5C1 = 5 × 5 = 25. | One man from 5 and one woman from 5 gives 5C1 x 5C1 = 5 x 5 = 25. 45 is 10C2 without the condition, 50 doubles the answer, and 35… |
| 83 | Find the value of 10P3. | Arranging 3 out of 10 respects order, so use 10P3 = 10!/(10−3)! = 10 × 9 × 8 = 720. | 10P3 = 10 x 9 x 8 = 720. 120 is 10C3, 360 is half the permutation, and 1440 doubles it. Check: 10P3 equals 720 ordered selections… |
| 84 | Find the value of 9P2. | Arranging 2 out of 9 respects order, so use 9P2 = 9!/(9−2)! = 9 × 8 = 72. | 9P2 = 9 x 8 = 72. 36 is 9C2, which counts each pair once, 144 doubles the answer, and 362880 is 9!. Check: 9P2 equals 72 ordered … |
| 85 | Find the value of 11P3. | Arranging 3 out of 11 respects order, so use 11P3 = 11!/(11−3)! = 11 × 10 × 9 = 990. | 11P3 = 11 x 10 x 9 = 990. 165 is 11C3, 495 is half the permutation, and 1980 doubles it. Check: 11P3 equals 990 ordered selection… |
| 86 | Find the value of 12C2. | Choosing 2 from 12 ignores order, so use 12C2 = 12!/(2!×10!) = (12 × 11)/(2 × 1) = 66. | 12C2 = (12 x 11)/2 = 66. 132 is 12P2, which counts each pair twice, 33 halves the answer, and 12 is the number itself. Check: 12C… |
| 87 | Find the value of 14C3. | Choosing 3 from 14 ignores order, so use 14C3 = 14!/(3!×11!) = (14 × 13 × 12)/(3 × 2 × 1) = 36… | 14C3 = (14 x 13 x 12)/6 = 2184/6 = 364. 2184 is 14P3 before dividing by 3!, 728 doubles the answer, and 182 halves it. Check: 14C… |
| 88 | Find the value of 9C4. | Choosing 4 from 9 ignores order, so use 9C4 = 9!/(4!×5!) = (9 × 8 × 7 × 6)/(4 × 3 × 2 × 1) = 1… | 9C4 = (9 x 8 x 7 x 6)/24 = 3024/24 = 126. 3024 is 9P4 before dividing by 4!, 252 doubles the answer, and 63 halves it. Check: 9C4… |
| 89 | Find the number of distinct arrangements of the let… | The word STATISTICS has 10 letters with repeats S × 3, T × 3, I × 2, so the number of distinct… | STATISTICS has ten letters with S three times, T three times and I twice, so the arrangements are 10!/(3! x 3! x 2!) = 3628800/72… |
| 90 | Find the number of distinct arrangements of the let… | The word SUCCESS has 7 letters with repeats S × 3, C × 2, so the number of distinct arrangemen… | SUCCESS has seven letters with S three times and C twice, so the arrangements are 7!/(3! x 2!) = 5040/12 = 420. 5040 is 7! with n… |
| 91 | In how many ways can a committee of 3 members be se… | Choosing 3 from 16 ignores order, so use 16C3 = 16!/(3!×13!) = (16 × 15 × 14)/(3 × 2 × 1) = 56… | The count is 16C3 = (16 x 15 x 14)/6 = 3360/6 = 560. 3360 is 16P3 before dividing by 3!, 1120 doubles the answer, and 280 halves … |
| 92 | In how many ways can a committee of 4 members be se… | Choosing 4 from 13 ignores order, so use 13C4 = 13!/(4!×9!) = (13 × 12 × 11 × 10)/(4 × 3 × 2 ×… | The count is 13C4 = (13 x 12 x 11 x 10)/24 = 17160/24 = 715. 17160 is 13P4 before dividing by 4!, 1430 doubles the answer, and 35… |
| 93 | In how many ways can 11 people be seated around a c… | Fix one person to break the circle, then arrange the remaining 10: (11−1)! = 3,628,800 ways. | The count is (11 - 1)! = 10! = 3628800. 39916800 is 11!, the row arrangement, 7257600 doubles the answer, and 1814400 halves it. … |
| 94 | Find the number of diagonals of a polygon with 20 s… | A polygon with 20 sides has n(n−3)/2 diagonals = 20(20−3)/2 = 20×17/2 = 170. | Twenty vertices give 20C2 = 190 segments, and twenty are sides, so the diagonals are 190 - 20 = 170. 190 is all segments, 340 dou… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/numerical-aptitude/data-combinatorics/permutation-combination/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
