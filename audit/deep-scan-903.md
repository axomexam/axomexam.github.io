# Deep scan — batch 903 (adre-grade-3 mathematical operations, 56 questions)

Every row is recomputed by evaluating the expression it prints: one sign redefined, two signs redefined, the digits of a number interchanged, a plain BODMAS value, or a missing operator found by testing all four signs. Fractions are used, so a division that does not come out whole is caught rather than rounded into the key.

| # | stem | key | test on this item | rejected options | verdict |
|---|---|---|---|---|---|
| 0 | If '+' means '×', then 5 + 3 = ? | 2 | + is read as ×, so 5 + 3 becomes 5 × 3 = 15, answer says 15 | [0, 1, 3] | confirmed |
| 1 | If '×' means '+', then 4 × 6 = ? | 2 | × is read as +, so 4 × 6 becomes 4 + 6 = 10, answer says 10 | [0, 1, 3] | confirmed |
| 2 | If '−' means '+', then 9 − 4 = ? | 0 | − is read as +, so 9 − 4 becomes 9 + 4 = 13, answer says 13 | [1, 2, 3] | confirmed |
| 3 | If '+' means '−', then 8 + 3 = ? | 0 | + is read as −, so 8 + 3 becomes 8 − 3 = 5, answer says 5 | [1, 2, 3] | confirmed |
| 4 | If '×' means '−', then 7 × 2 = ? | 0 | × is read as −, so 7 × 2 becomes 7 − 2 = 5, answer says 5 | [1, 2, 3] | confirmed |
| 5 | If '÷' means '+', then 12 ÷ 3 = ? | 0 | ÷ is read as +, so 12 ÷ 3 becomes 12 + 3 = 15, answer says 15 | [1, 2, 3] | confirmed |
| 6 | If '+' means '÷', then 8 + 2 = ? | 2 | + is read as ÷, so 8 + 2 becomes 8 ÷ 2 = 4, answer says 4 | [0, 1, 3] | confirmed |
| 7 | If '−' means '×', then 5 − 4 = ? | 1 | − is read as ×, so 5 − 4 becomes 5 × 4 = 20, answer says 20 | [0, 2, 3] | confirmed |
| 8 | If '×' means '÷', then 16 × 4 = ? | 2 | × is read as ÷, so 16 × 4 becomes 16 ÷ 4 = 4, answer says 4 | [0, 1, 3] | confirmed |
| 9 | If '+' means '×', then 6 + 7 = ? | 3 | + is read as ×, so 6 + 7 becomes 6 × 7 = 42, answer says 42 | [0, 1, 2] | confirmed |
| 10 | If '−' means '÷', then 9 − 3 = ? | 2 | − is read as ÷, so 9 − 3 becomes 9 ÷ 3 = 3, answer says 3 | [0, 1, 3] | confirmed |
| 11 | If '÷' means '×', then 20 ÷ 5 = ? | 1 | ÷ is read as ×, so 20 ÷ 5 becomes 20 × 5 = 100, answer says 100 | [0, 2, 3] | confirmed |
| 12 | If '−' means '÷', then 12 − 4 = ? | 1 | − is read as ÷, so 12 − 4 becomes 12 ÷ 4 = 3, answer says 3 | [0, 2, 3] | confirmed |
| 13 | If '÷' means '−', then 15 ÷ 6 = ? | 0 | ÷ is read as −, so 15 ÷ 6 becomes 15 − 6 = 9, answer says 9 | [1, 2, 3] | confirmed |
| 14 | If '×' means '+', then 9 × 8 = ? | 2 | × is read as +, so 9 × 8 becomes 9 + 8 = 17, answer says 17 | [0, 1, 3] | confirmed |
| 15 | If '+' means '−', then 20 + 7 = ? | 0 | + is read as −, so 20 + 7 becomes 20 − 7 = 13, answer says 13 | [1, 2, 3] | confirmed |
| 16 | If '+' means '×' and '−' means '÷', then 6 + 2 − 3 = ? | 3 | + is read as ×, − is read as ÷, so 6 + 2 − 3 becomes 6 × 2 ÷ 3 = 4, answer says 4 | [0, 1, 2] | confirmed |
| 17 | If '−' means '÷' and '+' means '×', then 12 − 4 + 2 = ? | 3 | − is read as ÷, + is read as ×, so 12 − 4 + 2 becomes 12 ÷ 4 × 2 = 6, answer says 6 | [0, 1, 2] | confirmed |
| 18 | If '×' means '−' and '+' means '÷', then 20 × 4 + 2 = ? | 0 | × is read as −, + is read as ÷, so 20 × 4 + 2 becomes 20 − 4 ÷ 2 = 18, answer says 18 | [1, 2, 3] | confirmed |
| 19 | If '÷' means '+' and '−' means '×', then 20 ÷ 5 − 3 = ? | 3 | ÷ is read as +, − is read as ×, so 20 ÷ 5 − 3 becomes 20 + 5 × 3 = 35, answer says 35 | [0, 1, 2] | confirmed |
| 20 | If '+' means '−' and '×' means '÷', then 16 + 8 × 4 = ? | 1 | + is read as −, × is read as ÷, so 16 + 8 × 4 becomes 16 − 8 ÷ 4 = 14, answer says 14 | [0, 2, 3] | confirmed |
| 21 | If '−' means '+' and '×' means '÷', then 20 − 8 × 4 = ? | 3 | − is read as +, × is read as ÷, so 20 − 8 × 4 becomes 20 + 8 ÷ 4 = 22, answer says 22 | [0, 1, 2] | confirmed |
| 22 | If '×' means '+' and '÷' means '−', then 12 × 3 ÷ 7 = ? | 1 | × is read as +, ÷ is read as −, so 12 × 3 ÷ 7 becomes 12 + 3 − 7 = 8, answer says 8 | [0, 2, 3] | confirmed |
| 23 | If '÷' means '×' and '+' means '−', then 16 ÷ 4 + 2 = ? | 0 | ÷ is read as ×, + is read as −, so 16 ÷ 4 + 2 becomes 16 × 4 − 2 = 62, answer says 62 | [1, 2, 3] | confirmed |
| 24 | If '+' means '−' and '÷' means '×', then 9 + 3 ÷ 2 = ? | 3 | + is read as −, ÷ is read as ×, so 9 + 3 ÷ 2 becomes 9 − 3 × 2 = 3, answer says 3 | [0, 1, 2] | confirmed |
| 25 | If '−' means '×' and '÷' means '+', then 18 − 3 ÷ 4 = ? | 0 | − is read as ×, ÷ is read as +, so 18 − 3 ÷ 4 becomes 18 × 3 + 4 = 58, answer says 58 | [1, 2, 3] | confirmed |
| 26 | If '×' means '÷' and '−' means '+', then 12 × 2 − 6 = ? | 3 | × is read as ÷, − is read as +, so 12 × 2 − 6 becomes 12 ÷ 2 + 6 = 12, answer says 12 | [0, 1, 2] | confirmed |
| 27 | If '÷' means '−' and '×' means '+', then 24 ÷ 4 × 3 = ? | 1 | ÷ is read as −, × is read as +, so 24 ÷ 4 × 3 becomes 24 − 4 + 3 = 23, answer says 23 | [0, 2, 3] | confirmed |
| 28 | If the digits 1 and 2 of the number 12 are interchanged, w | 2 | 12 turns into 21, giving 9, answer says 9 | [0, 1, 3] | confirmed |
| 29 | If the digits 3 and 5 of the number 35 are interchanged, w | 3 | 35 turns into 53, giving 18, answer says 18 | [0, 1, 2] | confirmed |
| 30 | If the digits 4 and 7 of the number 47 are interchanged, w | 2 | 47 turns into 74, giving 27, answer says 27 | [0, 1, 3] | confirmed |
| 31 | If the digits 2 and 6 of the number 26 are interchanged, w | 3 | 26 turns into 62, giving 36, answer says 36 | [0, 1, 2] | confirmed |
| 32 | If the digits 1 and 6 of the number 16 are interchanged, w | 0 | 16 turns into 61, giving 45, answer says 45 | [1, 2, 3] | confirmed |
| 33 | If the digits 3 and 9 of the number 39 are interchanged, w | 3 | 39 turns into 93, giving 54, answer says 54 | [0, 1, 2] | confirmed |
| 34 | If the digits 2 and 9 of the number 29 are interchanged, w | 2 | 29 turns into 92, giving 63, answer says 63 | [0, 1, 3] | confirmed |
| 35 | If the digits 1 and 9 of the number 19 are interchanged, w | 0 | 19 turns into 91, giving 72, answer says 72 | [1, 2, 3] | confirmed |
| 36 | If the digits 3 and 7 of the number 37 are interchanged, w | 1 | 37 turns into 73, giving 110, answer says 110 | [0, 2, 3] | confirmed |
| 37 | If the digits 4 and 8 of the number 48 are interchanged, w | 3 | 48 turns into 84, giving 132, answer says 132 | [0, 1, 2] | confirmed |
| 38 | What is the value of 2 + 3 × 4? | 3 | 2 + 3 × 4 = 14 under BODMAS, answer says 14 | [0, 1, 2] | confirmed |
| 39 | What is the value of 8 ÷ 4 + 2? | 2 | 8 ÷ 4 + 2 = 4 under BODMAS, answer says 4 | [0, 1, 3] | confirmed |
| 40 | What is the value of 5 + 5 ÷ 5? | 2 | 5 + 5 ÷ 5 = 6 under BODMAS, answer says 6 | [0, 1, 3] | confirmed |
| 41 | What is the value of 3 × 3 − 3? | 0 | 3 × 3 − 3 = 6 under BODMAS, answer says 6 | [1, 2, 3] | confirmed |
| 42 | What is the value of 10 − 2 × 3? | 1 | 10 − 2 × 3 = 4 under BODMAS, answer says 4 | [0, 2, 3] | confirmed |
| 43 | What is the value of 6 ÷ 2 × 3? | 0 | 6 ÷ 2 × 3 = 9 under BODMAS, answer says 9 | [1, 2, 3] | confirmed |
| 44 | What is the value of 4 + 4 × 4? | 1 | 4 + 4 × 4 = 20 under BODMAS, answer says 20 | [0, 2, 3] | confirmed |
| 45 | What is the value of 9 − 3 + 1? | 3 | 9 − 3 + 1 = 7 under BODMAS, answer says 7 | [0, 1, 2] | confirmed |
| 46 | Which operator replaces '?' in 6 ? 2 = 3 ? | 3 | only ['÷'] makes 6 ? 2 = 3, answer says ÷ | [0, 1, 2] | confirmed |
| 47 | Which operator replaces '?' in 4 ? 3 = 12 ? | 1 | only ['×'] makes 4 ? 3 = 12, answer says × | [0, 2, 3] | confirmed |
| 48 | Which operator replaces '?' in 5 ? 5 = 10 ? | 1 | only ['+'] makes 5 ? 5 = 10, answer says + | [0, 2, 3] | confirmed |
| 49 | Which operator replaces '?' in 9 ? 4 = 5 ? | 1 | only ['−'] makes 9 ? 4 = 5, answer says − | [0, 2, 3] | confirmed |
| 50 | Which operator replaces '?' in 8 ? 4 = 2 ? | 2 | only ['÷'] makes 8 ? 4 = 2, answer says ÷ | [0, 1, 3] | confirmed |
| 51 | Which operator replaces '?' in 7 ? 2 = 14 ? | 2 | only ['×'] makes 7 ? 2 = 14, answer says × | [0, 1, 3] | confirmed |
| 52 | Which operator replaces '?' in 3 ? 6 = 9 ? | 1 | only ['+'] makes 3 ? 6 = 9, answer says + | [0, 2, 3] | confirmed |
| 53 | Which operator replaces '?' in 15 ? 5 = 10 ? | 1 | only ['−'] makes 15 ? 5 = 10, answer says − | [0, 2, 3] | confirmed |
| 54 | Which operator replaces '?' in 12 ? 3 = 4 ? | 2 | only ['÷'] makes 12 ? 3 = 4, answer says ÷ | [0, 1, 3] | confirmed |
| 55 | Which operator replaces '?' in 6 ? 4 = 24 ? | 0 | only ['×'] makes 6 ? 4 = 24, answer says × | [1, 2, 3] | confirmed |
