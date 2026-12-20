# Deep scan — batch 552, `data/content/reasoning/number-series.json`

48 number-series questions. Every sequence was extended independently of the stored key, using
constant differences, ratios, squares, cubes, Fibonacci, factorials, prime differences or doubling
differences. **47 keys were correct; Q21 was wrong.**

| Q | Type | Key | Answer | Rule |
|---|---|---|---|---|
| 0 | arithmetic | B | 10 | 2,4,6,8: constant difference 2, so 8+2=10. |
| 1 | arithmetic | C | 11 | 3,5,7,9: difference 2, so 9+2=11. |
| 2 | arithmetic | D | 60 | 100,90,80,70: difference -10, so 70-10=60. |
| 3 | arithmetic | D | 12 | 20,18,16,14: difference -2, so 14-2=12. |
| 4 | arithmetic | C | 35 | Multiples of 7; 28+7=35. |
| 5 | geometric | D | 48 | 3,6,12,24: doubling, so 24*2=48. |
| 6 | geometric | C | 80 | 5,10,20,40: doubling, so 40*2=80. |
| 7 | geometric | D | 32 | Powers of 2; 16*2=32. |
| 8 | geometric | C | 6 | 96,48,24,12: halving, so 12/2=6. |
| 9 | geometric | B | 405 | 5,15,45,135: tripling, so 135*3=405. |
| 10 | square | C | 25 | Squares 1,4,9,16; next 5^2=25. |
| 11 | square | A | 36 | Squares 4,9,16,25; next 6^2=36. |
| 12 | square | D | 37 | n^2+1: 1+1,4+1,9+1,16+1,25+1; next 36+1=37. |
| 13 | cube | C | 125 | Cubes 1,8,27,64; next 5^3=125. |
| 14 | cube | A | 216 | Cubes 8,27,64,125; next 6^3=216. |
| 15 | fibonacci | C | 21 | Fibonacci: 8+13=21. |
| 16 | fibonacci | D | 13 | Fibonacci: 5+8=13. |
| 17 | fibonacci | B | 8 | Fibonacci from 0: 3+5=8. |
| 18 | difference | B | 42 | n(n+1): 1*2,2*3,...,5*6; next 6*7=42. |
| 19 | difference | D | 63 | 2^n-1: 2-1,4-1,8-1,16-1,32-1; next 64-1=63. |
| 20 | difference | C | 10 | Differences 5,4,3,2,1; 11-1=10. |
| 21 | difference | B | 146 | The differences 4, 9, 18, 37 double alternately with +1 (4*2+1=9, 9*2=18, 18*2+1=37), so the next difference is 74 and 72+74=146. No consistent rule on 4, 8, 17, 35, 72 produces 145; the old explanation said 'about 72x2+1' and was internally inconsistent. |
| 22 | repeated | D | 55 | Add 11: 44+11=55. |
| 23 | repeated | B | 56 | Add 11: 45+11=56. |
| 24 | arithmetic | A | 26 | Add 5: 21+5=26. |
| 25 | arithmetic | B | 50 | n^2+1 from 3: 9+1,16+1,25+1,36+1; next 49+1=50. |
| 26 | geometric | A | 162 | Tripling: 54*3=162. |
| 27 | arithmetic | C | 88 | Subtract 3: 91-3=88. |
| 28 | square | B | 55 | Cumulative squares: 30+25=55. |
| 29 | mixed | D | 79 | Differences 5,10,20,40; 39+40=79. |
| 30 | arithmetic | C | 65 | Multiples of 13; 52+13=65. |
| 31 | cube | D | 216 | Descending cubes 9^3..7^3; next 6^3=216. |
| 32 | geometric | B | 1 | Divide by 3: 3/3=1. |
| 33 | mixed | C | 94 | Differences 3,6,12,24,48; 46+48=94. |
| 34 | mixed | A | 78 | Differences 5,10,20,40; 38+40=78. |
| 35 | mixed | B | 65 | Differences 4,8,16,32; 33+32=65. |
| 36 | mixed | A | 47 | Differences 3,6,12,24; 23+24=47. |
| 37 | arithmetic | C | 54 | Subtract 9: 63-9=54. |
| 38 | mixed | A | 225 | Double minus 1: 113*2-1=225. |
| 39 | mixed | D | 720 | Factorials 1!..5!; next 6!=720. |
| 40 | geometric | D | 1 | Divide by 5: 5/5=1. |
| 41 | mixed | A | 46 | Prime differences 3,5,7,11,13; 33+13=46. |
| 42 | arithmetic | A | 24 | Differences -5,-6,-7,-8; 32-8=24. |
| 43 | arithmetic | A | 54 | Multiples of 9; 45+9=54. |
| 44 | arithmetic | B | 45 | Multiples of 9; 36+9=45. |
| 45 | square | A | 35 | n^2-1: 4-1,9-1,16-1,25-1; next 36-1=35. |
| 46 | cube | B | 1000 | Consecutive cubes 6^3..9^3; next 10^3=1000. |
| 47 | mixed | A | 240 | Multipliers 2,3,4,5; 48*5=240. |

## The wrong key: Q21

Sequence: 4, 8, 17, 35, 72. The old key was **C (145)** with the explanation "72 x 2 + 1 = 145",
but the earlier steps do not follow that rule (35 x 2 + 1 = 71, not 72), and the explanation itself
said "about". The differences are 4, 9, 18, 37: each doubles, alternately with +1
(4 x 2 + 1 = 9, 9 x 2 = 18, 18 x 2 + 1 = 37). So the next difference is 37 x 2 = 74 and the next
term is 72 + 74 = **146**, option **B**. The same 146 follows from
`a_n = a_(n-1) + 2*a_(n-2) + (n-2)`, so the answer is robust.

## Findings

- **Q21:** key C (145) → **B (146)**, explanation rewritten in EN and AS.
- **Explanations:** 27 Assamese and 7 English explanations were tautologies (under 100 characters
  while containing the answer); all were rewritten with the rule and the arithmetic.
- **Positions:** the file arrived A15 B13 C18 D2, with D at 4%. Ten content swaps rebalanced it to
  **A12 B12 C12 D12** (longest run 3); option labels stayed in place, so no keyed value changed.

## Blind re-audit

`random.seed(552)`; options shuffled and the key hidden. All **48/48** keyed options matched the
independently derived answer.

## Gate

`audit_file.py --check` **PASS 48/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
48→48, 192→192; `verified_coverage.py` PASS; `verify_quotes.py` 48/48 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a`; the arithmetic
scan above replaces it.
