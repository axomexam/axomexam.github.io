# Deep scan — batch 902 (adre-grade-3 input and output machine, 56 questions)

Each row names its input and its two steps, and the two steps are executed in order: sorting, adding, subtracting, squaring, summing digits, reversing digits and swapping the ends. The question is then read off the list the last step leaves behind.

| # | stem | key | test on this item | rejected options | verdict |
|---|---|---|---|---|---|
| 0 | Input: 48, 67, 78, 19, 94. Step I: the numbers are arr | 2 | sort-add-third: the two steps leave 29, 58, 77, 88, 104, so the answer is 77, row says 77 | [0, 1, 3] | confirmed |
| 1 | Input: 31, 86, 91, 38, 84. Step I: the numbers are arr | 2 | sort-sub-second: the two steps leave 86, 81, 79, 33, 26, so the answer is 81, row says 81 | [0, 1, 3] | confirmed |
| 2 | Input: 32, 83, 53, 58, 95. Step I: the numbers are arr | 0 | swap-first: the two steps leave 95, 53, 58, 83, 32, so the answer is 95, row says 95 | [1, 2, 3] | confirmed |
| 3 | Input: 95, 76, 48, 83, 34. Step I: each number is repl | 0 | square-largest: the two steps leave 1156, 2304, 5776, 6889, 9025, so the answer is 9025, row says 9025 | [1, 2, 3] | confirmed |
| 4 | Input: 34, 96, 53, 72, 48. Step I: each number is repl | 0 | digitsum-first: the two steps leave 15, 12, 9, 8, 7, so the answer is 15, row says 15 | [1, 2, 3] | confirmed |
| 5 | Input: 58, 39, 72, 54, 36. Step I: the digits of each  | 0 | reverse-smallest: the two steps leave 27, 45, 63, 85, 93, so the answer is 27, row says 27 | [1, 2, 3] | confirmed |
| 6 | Input: 16, 18, 75, 81, 33. Step I: the numbers are arr | 2 | sort-add-sum: the two steps leave 26, 28, 43, 85, 91, so the answer is 54, row says 54 | [0, 1, 3] | confirmed |
| 7 | Input: 75, 69, 52, 97, 96. Step I: each number is repl | 1 | digitsum-diff: the two steps leave 7, 12, 15, 15, 16, so the answer is 9, row says 9 | [0, 2, 3] | confirmed |
| 8 | Input: 31, 92, 61, 38, 67. Step I: the numbers are arr | 2 | sort-add-third: the two steps leave 41, 48, 71, 77, 102, so the answer is 71, row says 71 | [0, 1, 3] | confirmed |
| 9 | Input: 66, 47, 16, 19, 88. Step I: the numbers are arr | 3 | sort-sub-second: the two steps leave 83, 61, 42, 14, 11, so the answer is 61, row says 61 | [0, 1, 2] | confirmed |
| 10 | Input: 63, 13, 23, 43, 12. Step I: the numbers are arr | 2 | swap-first: the two steps leave 63, 13, 23, 43, 12, so the answer is 63, row says 63 | [0, 1, 3] | confirmed |
| 11 | Input: 76, 65, 37, 62, 84. Step I: each number is repl | 1 | square-largest: the two steps leave 1369, 3844, 4225, 5776, 7056, so the answer is 7056, row says 7056 | [0, 2, 3] | confirmed |
| 12 | Input: 98, 77, 43, 85, 49. Step I: each number is repl | 1 | digitsum-first: the two steps leave 17, 14, 13, 13, 7, so the answer is 17, row says 17 | [0, 2, 3] | confirmed |
| 13 | Input: 23, 48, 18, 47, 15. Step I: the digits of each  | 0 | reverse-smallest: the two steps leave 32, 51, 74, 81, 84, so the answer is 32, row says 32 | [1, 2, 3] | confirmed |
| 14 | Input: 15, 47, 94, 53, 19. Step I: the numbers are arr | 2 | sort-add-sum: the two steps leave 25, 29, 57, 63, 104, so the answer is 54, row says 54 | [0, 1, 3] | confirmed |
| 15 | Input: 47, 39, 24, 61, 29. Step I: each number is repl | 0 | digitsum-diff: the two steps leave 6, 7, 11, 11, 12, so the answer is 6, row says 6 | [1, 2, 3] | confirmed |
| 16 | Input: 66, 89, 69, 28, 19. Step I: the numbers are arr | 3 | sort-add-third: the two steps leave 29, 38, 76, 79, 99, so the answer is 76, row says 76 | [0, 1, 2] | confirmed |
| 17 | Input: 21, 44, 96, 29, 89. Step I: the numbers are arr | 3 | sort-sub-second: the two steps leave 91, 84, 39, 24, 16, so the answer is 84, row says 84 | [0, 1, 2] | confirmed |
| 18 | Input: 65, 14, 28, 99, 44. Step I: the numbers are arr | 0 | swap-first: the two steps leave 99, 28, 44, 65, 14, so the answer is 99, row says 99 | [1, 2, 3] | confirmed |
| 19 | Input: 56, 42, 62, 41, 11. Step I: each number is repl | 3 | square-largest: the two steps leave 121, 1681, 1764, 3136, 3844, so the answer is 3844, row says 3844 | [0, 1, 2] | confirmed |
| 20 | Input: 29, 68, 76, 73, 82. Step I: each number is repl | 1 | digitsum-first: the two steps leave 14, 13, 11, 10, 10, so the answer is 14, row says 14 | [0, 2, 3] | confirmed |
| 21 | Input: 13, 37, 15, 79, 21. Step I: the digits of each  | 3 | reverse-smallest: the two steps leave 12, 31, 51, 73, 97, so the answer is 12, row says 12 | [0, 1, 2] | confirmed |
| 22 | Input: 27, 61, 12, 21, 53. Step I: the numbers are arr | 1 | sort-add-sum: the two steps leave 22, 31, 37, 63, 71, so the answer is 53, row says 53 | [0, 2, 3] | confirmed |
| 23 | Input: 43, 11, 74, 85, 19. Step I: each number is repl | 0 | digitsum-diff: the two steps leave 2, 7, 10, 11, 13, so the answer is 11, row says 11 | [1, 2, 3] | confirmed |
| 24 | Input: 74, 12, 41, 13, 95. Step I: the numbers are arr | 3 | sort-add-third: the two steps leave 22, 23, 51, 84, 105, so the answer is 51, row says 51 | [0, 1, 2] | confirmed |
| 25 | Input: 79, 65, 35, 43, 41. Step I: the numbers are arr | 0 | sort-sub-second: the two steps leave 74, 60, 38, 36, 30, so the answer is 60, row says 60 | [1, 2, 3] | confirmed |
| 26 | Input: 25, 17, 52, 87, 64. Step I: the numbers are arr | 3 | swap-first: the two steps leave 87, 25, 52, 64, 17, so the answer is 87, row says 87 | [0, 1, 2] | confirmed |
| 27 | Input: 83, 59, 93, 18, 49. Step I: each number is repl | 1 | square-largest: the two steps leave 324, 2401, 3481, 6889, 8649, so the answer is 8649, row says 8649 | [0, 2, 3] | confirmed |
| 28 | Input: 99, 71, 74, 61, 82. Step I: each number is repl | 2 | digitsum-first: the two steps leave 18, 11, 10, 8, 7, so the answer is 18, row says 18 | [0, 1, 3] | confirmed |
| 29 | Input: 34, 29, 15, 73, 42. Step I: the digits of each  | 3 | reverse-smallest: the two steps leave 24, 37, 43, 51, 92, so the answer is 24, row says 24 | [0, 1, 2] | confirmed |
| 30 | Input: 92, 87, 24, 45, 44. Step I: the numbers are arr | 2 | sort-add-sum: the two steps leave 34, 54, 55, 97, 102, so the answer is 88, row says 88 | [0, 1, 3] | confirmed |
| 31 | Input: 84, 62, 66, 68, 63. Step I: each number is repl | 3 | digitsum-diff: the two steps leave 8, 9, 12, 12, 14, so the answer is 6, row says 6 | [0, 1, 2] | confirmed |
| 32 | Input: 53, 71, 47, 15, 22. Step I: the numbers are arr | 0 | sort-add-third: the two steps leave 25, 32, 57, 63, 81, so the answer is 57, row says 57 | [1, 2, 3] | confirmed |
| 33 | Input: 28, 18, 65, 31, 64. Step I: the numbers are arr | 3 | sort-sub-second: the two steps leave 60, 59, 26, 23, 13, so the answer is 59, row says 59 | [0, 1, 2] | confirmed |
| 34 | Input: 58, 31, 92, 15, 99. Step I: the numbers are arr | 2 | swap-first: the two steps leave 99, 31, 58, 92, 15, so the answer is 99, row says 99 | [0, 1, 3] | confirmed |
| 35 | Input: 52, 86, 22, 34, 51. Step I: each number is repl | 0 | square-largest: the two steps leave 484, 1156, 2601, 2704, 7396, so the answer is 7396, row says 7396 | [1, 2, 3] | confirmed |
| 36 | Input: 34, 13, 35, 93, 84. Step I: each number is repl | 1 | digitsum-first: the two steps leave 12, 12, 8, 7, 4, so the answer is 12, row says 12 | [0, 2, 3] | confirmed |
| 37 | Input: 54, 61, 59, 95, 45. Step I: the digits of each  | 3 | reverse-smallest: the two steps leave 16, 45, 54, 59, 95, so the answer is 16, row says 16 | [0, 1, 2] | confirmed |
| 38 | Input: 22, 11, 77, 16, 73. Step I: the numbers are arr | 3 | sort-add-sum: the two steps leave 21, 26, 32, 83, 87, so the answer is 47, row says 47 | [0, 1, 2] | confirmed |
| 39 | Input: 28, 79, 18, 34, 56. Step I: each number is repl | 2 | digitsum-diff: the two steps leave 7, 9, 10, 11, 16, so the answer is 9, row says 9 | [0, 1, 3] | confirmed |
| 40 | Input: 69, 45, 32, 28, 59. Step I: the numbers are arr | 2 | sort-add-third: the two steps leave 38, 42, 55, 69, 79, so the answer is 55, row says 55 | [0, 1, 3] | confirmed |
| 41 | Input: 59, 72, 39, 24, 56. Step I: the numbers are arr | 0 | sort-sub-second: the two steps leave 67, 54, 51, 34, 19, so the answer is 54, row says 54 | [1, 2, 3] | confirmed |
| 42 | Input: 32, 72, 63, 82, 41. Step I: the numbers are arr | 1 | swap-first: the two steps leave 82, 41, 63, 72, 32, so the answer is 82, row says 82 | [0, 2, 3] | confirmed |
| 43 | Input: 15, 28, 23, 65, 64. Step I: each number is repl | 0 | square-largest: the two steps leave 225, 529, 784, 4096, 4225, so the answer is 4225, row says 4225 | [1, 2, 3] | confirmed |
| 44 | Input: 61, 85, 36, 67, 65. Step I: each number is repl | 1 | digitsum-first: the two steps leave 13, 13, 11, 9, 7, so the answer is 13, row says 13 | [0, 2, 3] | confirmed |
| 45 | Input: 42, 16, 49, 39, 66. Step I: the digits of each  | 3 | reverse-smallest: the two steps leave 24, 61, 66, 93, 94, so the answer is 24, row says 24 | [0, 1, 2] | confirmed |
| 46 | Input: 92, 99, 51, 71, 44. Step I: the numbers are arr | 3 | sort-add-sum: the two steps leave 54, 61, 81, 102, 109, so the answer is 115, row says 115 | [0, 1, 2] | confirmed |
| 47 | Input: 41, 58, 94, 47, 11. Step I: each number is repl | 1 | digitsum-diff: the two steps leave 2, 5, 11, 13, 13, so the answer is 11, row says 11 | [0, 2, 3] | confirmed |
| 48 | Input: 35, 53, 83, 97, 31. Step I: the numbers are arr | 1 | sort-add-third: the two steps leave 41, 45, 63, 93, 107, so the answer is 63, row says 63 | [0, 2, 3] | confirmed |
| 49 | Input: 99, 87, 44, 23, 59. Step I: the numbers are arr | 1 | sort-sub-second: the two steps leave 94, 82, 54, 39, 18, so the answer is 82, row says 82 | [0, 2, 3] | confirmed |
| 50 | Input: 38, 89, 34, 46, 91. Step I: the numbers are arr | 2 | swap-first: the two steps leave 91, 38, 46, 89, 34, so the answer is 91, row says 91 | [0, 1, 3] | confirmed |
| 51 | Input: 34, 16, 85, 81, 65. Step I: each number is repl | 2 | square-largest: the two steps leave 256, 1156, 4225, 6561, 7225, so the answer is 7225, row says 7225 | [0, 1, 3] | confirmed |
| 52 | Input: 86, 26, 59, 62, 57. Step I: each number is repl | 1 | digitsum-first: the two steps leave 14, 14, 12, 8, 8, so the answer is 14, row says 14 | [0, 2, 3] | confirmed |
| 53 | Input: 28, 76, 49, 18, 64. Step I: the digits of each  | 1 | reverse-smallest: the two steps leave 46, 67, 81, 82, 94, so the answer is 46, row says 46 | [0, 2, 3] | confirmed |
| 54 | Input: 55, 32, 58, 25, 28. Step I: the numbers are arr | 2 | sort-add-sum: the two steps leave 35, 38, 42, 65, 68, so the answer is 73, row says 73 | [0, 1, 3] | confirmed |
| 55 | Input: 96, 46, 84, 79, 33. Step I: each number is repl | 0 | digitsum-diff: the two steps leave 6, 10, 12, 15, 16, so the answer is 10, row says 10 | [1, 2, 3] | confirmed |
