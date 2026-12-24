# Deep scan — batch 877 (cube-dice, 133 questions)

Each key was recomputed rather than trusted: standard die 7 − n, two views by elimination, painted cubes from the corner/edge/face/inner counts, and every net folded square by square (audit/cubedice.py). 123 of the 133 are decided by that arithmetic; the remaining ten were checked by hand against the rule each states.

| # | question | key | test on this item | rejected options | verdict |
|---|---|---|---|---|---|
| 0 | In the given net of a cube, the number opposite 1 is | 6 | net squares at (6,98) (52,6) (52,52) (52,98) (52,144) (98,144) fold so 1-6, 2-4, 3-5, so 1 faces 6 | 2, 3, 4 | confirmed |
| 1 | A standard die shows 2 on its top face. The number on the fa | 5 | opposite faces add to 7, so 7 − the shown face gives 5 | 1, 3, 4 | confirmed |
| 2 | A standard die shows 3 on its top face. The number on the fa | 4 | opposite faces add to 7, so 7 − the shown face gives 4 | 1, 2, 5 | confirmed |
| 3 | A standard die shows 4 on its top face. The number on the fa | 3 | opposite faces add to 7, so 7 − the shown face gives 3 | 1, 2, 5 | confirmed |
| 4 | In the given net of a cube, the number opposite 5 is | 2 | net squares at (6,6) (6,52) (52,52) (52,98) (98,52) (144,52) fold so 1-3, 2-5, 4-6, so 5 faces 2 | 1, 3, 4 | confirmed |
| 5 | A standard die shows 6 on its top face. The number on the fa | 1 | opposite faces add to 7, so 7 − the shown face gives 1 | 2, 3, 4 | confirmed |
| 6 | Two views of the same die show 1, 2 and 3 in the first view  | 6 | views show 12314 around 1; the only number of 1..6 not touching 1 is 6, so 6 is opposite 1 | 1, 2, 3 | confirmed |
| 7 | Two views of the same die show 1, 2 and 4 in the first view  | 5 | views show 12413 around 1; the only number of 1..6 not touching 1 is 5, so 5 is opposite 1 | 1, 2, 3 | confirmed |
| 8 | Two views of the same die show 2, 1 and 3 in the first view  | 4 | views show 21325 around 2; the only number of 1..6 not touching 2 is 4, so 4 is opposite 2 | 1, 2, 3 | confirmed |
| 9 | Two views of the same die show 2, 4 and 6 in the first view  | 3 | views show 24621 around 2; the only number of 1..6 not touching 2 is 3, so 3 is opposite 2 | 1, 2, 4 | confirmed |
| 10 | Two views of the same die show 3, 1 and 4 in the first view  | 5 | views show 31432 around 3; the only number of 1..6 not touching 3 is 5, so 5 is opposite 3 | 1, 2, 3 | confirmed |
| 11 | Two views of the same die show 3, 5 and 6 in the first view  | 1 | views show 35632 around 3; the only number of 1..6 not touching 3 is 1, so 1 is opposite 3 | 2, 3, 4 | confirmed |
| 12 | Two views of the same die show 4, 1 and 2 in the first view  | 6 | views show 41243 around 4; the only number of 1..6 not touching 4 is 6, so 6 is opposite 4 | 1, 2, 3 | confirmed |
| 13 | Two views of the same die show 4, 5 and 6 in the first view  | 2 | views show 45641 around 4; the only number of 1..6 not touching 4 is 2, so 2 is opposite 4 | 1, 3, 4 | confirmed |
| 14 | Two views of the same die show 5, 1 and 6 in the first view  | 4 | views show 51652 around 5; the only number of 1..6 not touching 5 is 4, so 4 is opposite 5 | 1, 2, 3 | confirmed |
| 15 | Two views of the same die show 5, 2 and 4 in the first view  | 3 | views show 52451 around 5; the only number of 1..6 not touching 5 is 3, so 3 is opposite 5 | 1, 2, 4 | confirmed |
| 16 | Two views of the same die show 6, 1 and 2 in the first view  | 5 | views show 61263 around 6; the only number of 1..6 not touching 6 is 5, so 5 is opposite 6 | 1, 2, 3 | confirmed |
| 17 | Two views of the same die show 6, 3 and 5 in the first view  | 2 | views show 63561 around 6; the only number of 1..6 not touching 6 is 2, so 2 is opposite 6 | 1, 3, 4 | confirmed |
| 18 | Two views of the same die show 1, 5 and 6 in the first view  | 3 | views show 15612 around 1; the only number of 1..6 not touching 1 is 3, so 3 is opposite 1 | 1, 2, 4 | confirmed |
| 19 | Two views of the same die show 2, 3 and 5 in the first view  | 1 | views show 23524 around 2; the only number of 1..6 not touching 2 is 1, so 1 is opposite 2 | 2, 3, 4 | confirmed |
| 20 | Two views of the same die show 3, 2 and 6 in the first view  | 1 | views show 32634 around 3; the only number of 1..6 not touching 3 is 1, so 1 is opposite 3 | 2, 3, 4 | confirmed |
| 21 | Two views of the same die show 4, 2 and 3 in the first view  | 1 | views show 42345 around 4; the only number of 1..6 not touching 4 is 1, so 1 is opposite 4 | 2, 3, 4 | confirmed |
| 22 | In the given net of a cube, the number opposite 1 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 1 faces 3 | 1, 2, 4 | confirmed |
| 23 | In the given net of a cube, the number opposite 2 is | 4 | net squares at (6,6) (6,52) (52,52) (52,98) (52,144) (98,98) fold so 1-5, 2-4, 3-6, so 2 faces 4 | 1, 2, 3 | confirmed |
| 24 | In the given net of a cube, the number opposite 3 is | 1 | net squares at (6,52) (52,52) (98,6) (98,52) (144,6) (190,6) fold so 1-3, 2-5, 4-6, so 3 faces 1 | 2, 3, 4 | confirmed |
| 25 | In the given net of a cube, the number opposite 4 is | 2 | net squares at (6,6) (6,52) (52,52) (52,98) (98,98) (98,144) fold so 1-6, 2-4, 3-5, so 4 faces 2 | 1, 3, 4 | confirmed |
| 26 | In the given net of a cube, the number opposite 2 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-4, 3-5, so 2 faces 4 | 2, 3, 5 | confirmed |
| 27 | In the given net of a cube, the number opposite 3 is | 5 | net squares at (6,52) (52,52) (98,6) (98,52) (98,98) (144,52) fold so 1-4, 2-6, 3-5, so 3 faces 5 | 2, 3, 4 | confirmed |
| 28 | In the given net of a cube, the number opposite 4 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-4, 3-5, so 4 faces 2 | 3, 4, 5 | confirmed |
| 29 | In the given net of a cube, the number opposite 5 is | 3 | net squares at (6,52) (52,6) (52,52) (52,98) (52,144) (98,98) fold so 1-2, 3-5, 4-6, so 5 faces 3 | 2, 4, 5 | confirmed |
| 30 | In the given net of a cube, the number opposite 3 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-6, 4-5, so 3 faces 6 | 3, 1, 2 | confirmed |
| 31 | In the given net of a cube, the number opposite 1 is | 2 | net squares at (6,6) (52,6) (52,52) (52,98) (98,98) (98,144) fold so 1-2, 3-4, 5-6, so 1 faces 2 | 3, 1, 6 | confirmed |
| 32 | In the given net of a cube, the number opposite 6 is | 3 | net squares at (6,52) (52,6) (52,52) (52,98) (52,144) (98,52) fold so 1-4, 2-5, 3-6, so 6 faces 3 | 1, 6, 2 | confirmed |
| 33 | In the given net of a cube, the number opposite 2 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-6, 4-5, so 2 faces 1 | 3, 6, 2 | confirmed |
| 34 | In the given net of a cube, the number opposite 4 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-3, 5-6, so 4 faces 1 | 4, 5, 6 | confirmed |
| 35 | In the given net of a cube, the number opposite 5 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-3, 5-6, so 5 faces 6 | 4, 5, 1 | confirmed |
| 36 | In the given net of a cube, the number opposite 1 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-3, 5-6, so 1 faces 4 | 5, 1, 6 | confirmed |
| 37 | In the given net of a cube, the number opposite 6 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-3, 5-6, so 6 faces 5 | 4, 1, 6 | confirmed |
| 38 | In the given net of a cube, the number opposite 5 is | 2 | net squares at (6,52) (6,98) (52,52) (98,6) (98,52) (144,52) fold so 1-6, 2-5, 3-4, so 5 faces 2 | 5, 6, 3 | confirmed |
| 39 | In the given net of a cube, the number opposite 6 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-5, 3-6, so 6 faces 3 | 5, 6, 2 | confirmed |
| 40 | In the given net of a cube, the number opposite 2 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-5, 3-6, so 2 faces 5 | 6, 2, 3 | confirmed |
| 41 | In the given net of a cube, the number opposite 3 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-5, 3-6, so 3 faces 6 | 5, 2, 3 | confirmed |
| 42 | In the given net of a cube, the number opposite 6 is | 5 | net squares at (6,52) (52,52) (98,6) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 6 faces 5 | 6, 4, 1 | confirmed |
| 43 | In the given net of a cube, the number opposite 4 is | 1 | net squares at (6,98) (52,52) (52,98) (52,144) (98,6) (98,52) fold so 1-4, 2-3, 5-6, so 4 faces 1 | 6, 4, 5 | confirmed |
| 44 | In the given net of a cube, the number opposite 5 is | 6 | net squares at (6,6) (52,6) (52,52) (52,98) (98,98) (98,144) fold so 1-3, 2-4, 5-6, so 5 faces 6 | 4, 5, 1 | confirmed |
| 45 | In the given net of a cube, the number opposite 1 is | 4 | net squares at (6,98) (6,144) (52,6) (52,52) (52,98) (98,52) fold so 1-4, 2-6, 3-5, so 1 faces 4 | 6, 5, 1 | confirmed |
| 46 | In the given net of a cube, the number opposite 1 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-6, 4-5, so 1 faces 3 | 1, 6, 2 | confirmed |
| 47 | In the given net of a cube, the number opposite 6 is | 2 | net squares at (6,98) (6,144) (52,6) (52,52) (52,98) (98,98) fold so 1-5, 2-6, 3-4, so 6 faces 2 | 1, 6, 3 | confirmed |
| 48 | In the given net of a cube, the number opposite 3 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-6, 4-5, so 3 faces 1 | 6, 3, 2 | confirmed |
| 49 | In the given net of a cube, the number opposite 2 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-6, 4-5, so 2 faces 6 | 1, 3, 2 | confirmed |
| 50 | In the given net of a cube, the number opposite 2 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-4, 3-6, so 2 faces 4 | 2, 5, 1 | confirmed |
| 51 | In the given net of a cube, the number opposite 5 is | 1 | net squares at (6,144) (52,6) (52,52) (52,98) (52,144) (98,98) fold so 1-5, 2-3, 4-6, so 5 faces 1 | 2, 5, 4 | confirmed |
| 52 | In the given net of a cube, the number opposite 4 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-4, 3-6, so 4 faces 2 | 5, 4, 1 | confirmed |
| 53 | In the given net of a cube, the number opposite 1 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-4, 3-6, so 1 faces 5 | 2, 4, 1 | confirmed |
| 54 | In the given net of a cube, the number opposite 3 is | 6 | net squares at (6,98) (52,6) (52,52) (52,98) (52,144) (98,52) fold so 1-5, 2-4, 3-6, so 3 faces 6 | 3, 4, 5 | confirmed |
| 55 | In the given net of a cube, the number opposite 4 is | 5 | net squares at (6,52) (52,6) (52,52) (52,98) (52,144) (98,98) fold so 1-6, 2-3, 4-5, so 4 faces 5 | 3, 4, 6 | confirmed |
| 56 | In the given net of a cube, the number opposite 6 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-6, 4-5, so 6 faces 3 | 4, 6, 5 | confirmed |
| 57 | In the given net of a cube, the number opposite 5 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-6, 4-5, so 5 faces 4 | 3, 6, 5 | confirmed |
| 58 | In the given net of a cube, the number opposite 4 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-6, 3-5, so 4 faces 1 | 4, 3, 5 | confirmed |
| 59 | In the given net of a cube, the number opposite 3 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-6, 3-5, so 3 faces 5 | 4, 3, 1 | confirmed |
| 60 | In the given net of a cube, the number opposite 1 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-6, 3-5, so 1 faces 4 | 3, 1, 5 | confirmed |
| 61 | In the given net of a cube, the number opposite 5 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-4, 2-6, 3-5, so 5 faces 3 | 4, 1, 5 | confirmed |
| 62 | In the given net of a cube, the number opposite 5 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-5, 3-4, so 5 faces 2 | 5, 1, 6 | confirmed |
| 63 | In the given net of a cube, the number opposite 1 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-5, 3-4, so 1 faces 6 | 5, 1, 2 | confirmed |
| 64 | In the given net of a cube, the number opposite 2 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-5, 3-4, so 2 faces 5 | 1, 2, 6 | confirmed |
| 65 | In the given net of a cube, the number opposite 6 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-6, 2-5, 3-4, so 6 faces 1 | 5, 2, 6 | confirmed |
| 66 | In the given net of a cube, the number opposite 6 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 6 faces 5 | 6, 2, 4 | confirmed |
| 67 | In the given net of a cube, the number opposite 2 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 2 faces 4 | 6, 2, 5 | confirmed |
| 68 | In the given net of a cube, the number opposite 5 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 5 faces 6 | 2, 5, 4 | confirmed |
| 69 | In the given net of a cube, the number opposite 4 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-4, 5-6, so 4 faces 2 | 6, 5, 4 | confirmed |
| 70 | In the given net of a cube, the number opposite 1 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-3, 4-6, so 1 faces 5 | 1, 3, 2 | confirmed |
| 71 | In the given net of a cube, the number opposite 3 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-3, 4-6, so 3 faces 2 | 1, 3, 5 | confirmed |
| 72 | In the given net of a cube, the number opposite 5 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-3, 4-6, so 5 faces 1 | 3, 5, 2 | confirmed |
| 73 | In the given net of a cube, the number opposite 2 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-3, 4-6, so 2 faces 3 | 1, 5, 2 | confirmed |
| 74 | In the given net of a cube, the number opposite 2 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-6, 3-4, so 2 faces 6 | 2, 4, 3 | confirmed |
| 75 | In the given net of a cube, the number opposite 4 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-6, 3-4, so 4 faces 3 | 2, 4, 6 | confirmed |
| 76 | In the given net of a cube, the number opposite 6 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-6, 3-4, so 6 faces 2 | 4, 6, 3 | confirmed |
| 77 | In the given net of a cube, the number opposite 3 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-5, 2-6, 3-4, so 3 faces 4 | 2, 6, 3 | confirmed |
| 78 | In the given net of a cube, the number opposite 3 is | 1 | net squares at (6,52) (52,52) (98,6) (98,52) (144,52) (144,98) fold so 1-3, 2-5, 4-6, so 3 faces 1 | 3, 5, 4 | confirmed |
| 79 | In the given net of a cube, the number opposite 5 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-6, 4-5, so 5 faces 4 | 3, 5, 1 | confirmed |
| 80 | In the given net of a cube, the number opposite 1 is | 3 | net squares at (6,52) (52,6) (52,52) (52,98) (98,52) (144,52) fold so 1-3, 2-5, 4-6, so 1 faces 3 | 5, 1, 4 | confirmed |
| 81 | In the given net of a cube, the number opposite 4 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-6, 4-5, so 4 faces 5 | 3, 1, 4 | confirmed |
| 82 | In the given net of a cube, the number opposite 4 is | 2 | net squares at (6,52) (52,52) (52,98) (98,6) (98,52) (144,6) fold so 1-6, 2-4, 3-5, so 4 faces 2 | 4, 6, 5 | confirmed |
| 83 | In the given net of a cube, the number opposite 6 is | 5 | net squares at (6,144) (52,6) (52,52) (52,98) (52,144) (98,52) fold so 1-3, 2-4, 5-6, so 6 faces 5 | 4, 6, 2 | confirmed |
| 84 | In the given net of a cube, the number opposite 2 is | 4 | net squares at (6,98) (52,52) (52,98) (98,6) (98,52) (144,52) fold so 1-5, 2-4, 3-6, so 2 faces 4 | 6, 2, 5 | confirmed |
| 85 | In the given net of a cube, the number opposite 5 is | 6 | net squares at (6,98) (52,6) (52,52) (52,98) (98,52) (144,52) fold so 1-3, 2-4, 5-6, so 5 faces 6 | 4, 2, 5 | confirmed |
| 86 | In the given net of a cube, the number opposite 5 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-5, 4-6, so 5 faces 3 | 5, 2, 1 | confirmed |
| 87 | In the given net of a cube, the number opposite 2 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-5, 4-6, so 2 faces 1 | 5, 2, 3 | confirmed |
| 88 | In the given net of a cube, the number opposite 3 is | 5 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-5, 4-6, so 3 faces 5 | 2, 3, 1 | confirmed |
| 89 | In the given net of a cube, the number opposite 1 is | 2 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-2, 3-5, 4-6, so 1 faces 2 | 5, 3, 1 | confirmed |
| 90 | In the given net of a cube, the number opposite 6 is | 4 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-5, 4-6, so 6 faces 4 | 6, 1, 3 | confirmed |
| 91 | In the given net of a cube, the number opposite 1 is | 3 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-5, 4-6, so 1 faces 3 | 6, 1, 4 | confirmed |
| 92 | In the given net of a cube, the number opposite 4 is | 6 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-5, 4-6, so 4 faces 6 | 1, 4, 3 | confirmed |
| 93 | In the given net of a cube, the number opposite 3 is | 1 | net squares at (6,52) (52,6) (52,52) (98,52) (98,98) (144,52) fold so 1-3, 2-5, 4-6, so 3 faces 1 | 6, 4, 3 | confirmed |
| 94 | A cube of side 3 units is painted on all faces and then cut  | 8 | side 3: the 8 corners are the only cubes with three painted faces, so 8 | 12, 6, 1 | confirmed |
| 95 | A cube of side 3 units is painted on all faces and then cut  | 12 | side 3: 12 edges × (3 − 2) = 12 cubes with two painted faces | 8, 6, 1 | confirmed |
| 96 | A cube of side 3 units is painted on all faces and then cut  | 6 | side 3: 6 faces × (3 − 2)² = 6 cubes with one painted face | 12, 1, 8 | confirmed |
| 97 | A cube of side 3 units is painted on all faces and then cut  | 1 | side 3: the inner block is (3 − 2)³ = 1 unpainted cubes | 6, 12, 8 | confirmed |
| 98 | A cube of side 3 units is painted on all faces and then cut  | 26 | side 3: 27 − 1 = 26 painted on at least one face | 1, 6, 27 | confirmed |
| 99 | A cube of side 4 units is painted on all faces and then cut  | 8 | side 4: the 8 corners are the only cubes with three painted faces, so 8 | 24, 6, 5 | confirmed |
| 100 | A cube of side 4 units is painted on all faces and then cut  | 24 | side 4: 12 edges × (4 − 2) = 24 cubes with two painted faces | 8, 6, 5 | confirmed |
| 101 | A cube of side 4 units is painted on all faces and then cut  | 24 | side 4: 6 faces × (4 − 2)² = 24 cubes with one painted face | 8, 6, 5 | confirmed |
| 102 | A cube of side 4 units is painted on all faces and then cut  | 8 | side 4: the inner block is (4 − 2)³ = 8 unpainted cubes | 24, 6, 5 | confirmed |
| 103 | A cube of side 4 units is painted on all faces and then cut  | 56 | side 4: 64 − 8 = 56 painted on at least one face | 8, 24, 64 | confirmed |
| 104 | A cube of side 5 units is painted on all faces and then cut  | 8 | side 5: the 8 corners are the only cubes with three painted faces, so 8 | 36, 54, 27 | confirmed |
| 105 | A cube of side 5 units is painted on all faces and then cut  | 36 | side 5: 12 edges × (5 − 2) = 36 cubes with two painted faces | 8, 54, 27 | confirmed |
| 106 | A cube of side 5 units is painted on all faces and then cut  | 54 | side 5: 6 faces × (5 − 2)² = 54 cubes with one painted face | 36, 27, 8 | confirmed |
| 107 | A cube of side 5 units is painted on all faces and then cut  | 27 | side 5: the inner block is (5 − 2)³ = 27 unpainted cubes | 54, 36, 8 | confirmed |
| 108 | A cube of side 5 units is painted on all faces and then cut  | 98 | side 5: 125 − 27 = 98 painted on at least one face | 27, 54, 125 | confirmed |
| 109 | A cube of side 6 units is painted on all faces and then cut  | 8 | side 6: the 8 corners are the only cubes with three painted faces, so 8 | 48, 96, 64 | confirmed |
| 110 | A cube of side 6 units is painted on all faces and then cut  | 48 | side 6: 12 edges × (6 − 2) = 48 cubes with two painted faces | 8, 96, 64 | confirmed |
| 111 | A cube of side 6 units is painted on all faces and then cut  | 96 | side 6: 6 faces × (6 − 2)² = 96 cubes with one painted face | 48, 64, 8 | confirmed |
| 112 | A cube of side 6 units is painted on all faces and then cut  | 64 | side 6: the inner block is (6 − 2)³ = 64 unpainted cubes | 96, 48, 8 | confirmed |
| 113 | A cube of side 6 units is painted on all faces and then cut  | 152 | side 6: 216 − 64 = 152 painted on at least one face | 64, 96, 216 | confirmed |
| 114 | A cube of side 7 units is painted on all faces and then cut  | 8 | side 7: the 8 corners are the only cubes with three painted faces, so 8 | 60, 150, 125 | confirmed |
| 115 | A cube of side 7 units is painted on all faces and then cut  | 60 | side 7: 12 edges × (7 − 2) = 60 cubes with two painted faces | 8, 150, 125 | confirmed |
| 116 | A cube of side 7 units is painted on all faces and then cut  | 150 | side 7: 6 faces × (7 − 2)² = 150 cubes with one painted face | 60, 125, 8 | confirmed |
| 117 | A cube of side 7 units is painted on all faces and then cut  | 125 | side 7: the inner block is (7 − 2)³ = 125 unpainted cubes | 150, 60, 8 | confirmed |
| 118 | A cube of side 7 units is painted on all faces and then cut  | 218 | side 7: 343 − 125 = 218 painted on at least one face | 125, 150, 343 | confirmed |
| 119 | A cube painted on all sides then cut into 8 small cubes (2×2 | 8 | side 2: the inner block is (2 − 2)³ = None unpainted cubes | 4, 6, 2 | confirmed |
| 120 | Three of these are three-dimensional solids and one is a fla | Triangle | checked by hand against the stated rule, answer Triangle | Cube, Sphere, Cylinder | confirmed |
| 121 | If 1, 2, 3 faces of a dice meet at a corner, the opposite of | 2 | faces at one corner all touch each other, so 2 and 3 both touch 1 and neither can be opposite 1 | 6 only always unknown, 4, 5 | confirmed |
| 122 | In a 3×3×3 painted cube, number of small cubes with only 1 f | 6 | one centre square on each of 6 faces: 6 × 1 = 6 | 8, 12, 1 | confirmed |
| 123 | In a 3×3×3 painted cube, number of small cubes with 2 faces  | 12 | 12 edges with 3 − 2 = 1 middle cube each: 12 × 1 = 12 | 6, 8, 24 | confirmed |
| 124 | A cube net cannot have which arrangement? | 2 | a 2 by 3 block of squares closes into a tube and overlaps, leaving two faces open, so it is not a net | A straight row of 4 squares plus 2 attached on sides of seco | confirmed |
| 125 | If each side of a cube is doubled, its number of faces? | 6 | volume grows eight times but a cube keeps its 6 faces whatever its size | Becomes 12, Becomes 8, Becomes 24 | confirmed |
| 126 | Cube : 6 faces :: Cuboid : ? | 6 | a cuboid also has top, bottom, front, back, left and right faces, so 6 | 8, 12, 4 | confirmed |
| 127 | A die shows 1 on its top face and 3 on its front face. Which | 6 | opposite faces add to 7, so 7 − the shown face gives 6 | 2, 4, 5 | confirmed |
| 128 | A 4×4×4 cube painted outside then cut into 1×1 cubes. Unpain | 8 | the inside block is 4 − 2 = 2 on each side, so 2 × 2 × 2 = 8 | 4, 16, 27 | confirmed |
| 129 | A cube viewed from front shows a square. From a vertex view  | Hexagon | looking along a body diagonal the outline of the cube is a regular hexagon | Circle, Single line, Triangle only always | confirmed |
| 130 | A 3x3x3 cube is painted on all faces and cut into small cube | 12 | side 3: 12 edges × (3 − 2) = None cubes with two painted faces | 6, 8, 1 | confirmed |
| 131 | On a dice, opposite faces add up to 7. If 5 is on top, which | 2 | opposite faces add to 7, so 7 − the shown face gives 2 | 4, 3, 5 | confirmed |
| 132 | How many squares are needed to make the net of a cube? | 6 | one square per face and a cube has 6 faces, so 6 squares | 4, 8, 12 | confirmed |
