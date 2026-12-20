# Deep scan — batch 550, `data/content/reasoning/mathematical-operations.json`

42 questions: symbol substitution, sign/number interchange, coded operations, conditional
operations, equation-correct and BODMAS. Every expression was re-evaluated independently of
the stored key. **All 42 keys are correct.**

| Q | Type | Key | Value | Derivation |
|---|---|---|---|---|
| 0 | symbol-substitution | `B` | 3 | 8×3+4−2 with +→−, −→×, ×→+ becomes 8+3−4×2 = 8+3−8 = 3. |
| 1 | symbol-substitution | `D` | 3 | 16+4×2−3÷5 becomes 16÷4−2×3+5 = 4−6+5 = 3. |
| 2 | symbol-substitution | `C` | 8 | 12×2+4÷8−2 becomes 12−2×4+8÷2 = 12−8+4 = 8. |
| 3 | symbol-substitution | `B` | 18 | 18÷6+2×3−4 becomes 18−6×2÷3+4 = 18−4+4 = 18. |
| 4 | symbol-substitution | `C` | 8 | 20−4÷2+5×3 becomes 20÷4×2−5+3 = 10−5+3 = 8. |
| 5 | symbol-substitution | `A` | 5 | 24+4×2÷3−5 becomes 24÷4−2×3+5 = 6−6+5 = 5. |
| 6 | symbol-substitution | `C` | 52 | 20÷5×2+4−6 becomes 20×5÷2−4+6 = 50−4+6 = 52. |
| 7 | symbol-substitution | `D` | 22 | 24÷8−2×4+6 becomes 24+8×2÷4−6 = 24+4−6 = 22. |
| 8 | symbol-substitution | `A` | 8 | 9÷3+4−2×5 becomes 9−3×4÷2+5 = 9−6+5 = 8. |
| 9 | symbol-substitution | `B` | 4 | 24−6×2÷4+8 becomes 24÷6×2+4−8 = 8+4−8 = 4. |
| 10 | interchange | `D` | 14 | Swap 2 and 4: 2+4×6; swap + and ×: 2×4+6 = 14. |
| 11 | interchange | `C` | 11 | Swap 5 and 8: 5−8+2; swap + and −: 5+8−2 = 11. |
| 12 | interchange | `D` | 1 | Swap 6 and 3: 3×6÷2; swap × and ÷: 3÷6×2 = 1. |
| 13 | interchange | `B` | 20 | Swap 3 and 6: 6+3×2; swap + and ×: 6×3+2 = 20. |
| 14 | coded-operation | `C` | 11 | a×b = a+b+ab, so 2×3 = 2+3+6 = 11. |
| 15 | coded-operation | `B` | 27 | a×b = a²+b, so 5×2 = 25+2 = 27. |
| 16 | coded-operation | `D` | 16 | a@b = a²−b², so 5@3 = 25−9 = 16. |
| 17 | coded-operation | `C` | 36 | 4#6 = 24+2 = 26 and 8$5 = 8+5−3 = 10; total 36. |
| 18 | coded-operation | `B` | 5 | a⇒b = a÷b+1, so 12⇒3 = 4+1 = 5. |
| 19 | coded-operation | `D` | 14 | a⊕b = (a×b)−(a+b), so 6⊕4 = 24−10 = 14. |
| 20 | equation-correct | `A` | 2 + 3 × 4 ÷ 2 = 4 | Option A: 2×3−4÷2 = 6−2 = 4, true; B, C and D do not balance. |
| 21 | equation-correct | `A` | 9 − 3 + 2 × 1 = 2 | Option A: 9÷3−2+1 = 3−2+1 = 2, true; the others do not balance. |
| 22 | equation-correct | `A` | 6 − 2 × 3 = 4 | Option A: 6×2÷3 = 12÷3 = 4, true; the others do not balance. |
| 23 | equation-correct | `A` | 6 + 2 × 1 = 13 | Option A: swap 2,6 → 2+6×1; swap +,× → 2×6+1 = 13, true. |
| 24 | bodmas | `D` | 12 | 6×2÷3 = 4, then 12+4−4 = 12. |
| 25 | bodmas | `B` | 16 | 18÷3×2 = 12, then 12+5−1 = 16. |
| 26 | bodmas | `C` | 38 | 7×6 = 42 and 24÷6 = 4, then 42+4−8 = 38. |
| 27 | bodmas | `D` | 58 | 4×12 = 48 and 30÷5 = 6, then 100−48+6 = 58. |
| 28 | bodmas | `B` | 49 | 48÷6×5 = 40, then 40+12−3 = 49. |
| 29 | bodmas | `C` | 94 | 25×4 = 100 and 108÷9 = 12, then 100−12+6 = 94. |
| 30 | conditional-operation | `D` | 11 | 8 > 3, so a+b applies: 8+3 = 11. |
| 31 | conditional-operation | `C` | 24 | a = 6 is even, so a×b applies: 6×4 = 24. |
| 32 | conditional-operation | `A` | 10 | 4 and 6 are both even, so a+b applies: 4+6 = 10. |
| 33 | conditional-operation | `A` | 8 | a = 5 is odd, so a+b applies: 5+3 = 8. |
| 34 | mixed | `B` | 18 | (6+3)÷2×4 = 9÷2×4 = 18. |
| 35 | mixed | `B` | 39 | 36+4−2÷6×3 = 36+4−1 = 39. |
| 36 | coded-operation | `D` | 49 | 5^3 = 25+9 = 34 and 4&1 = 16−1 = 15; total 49. |
| 37 | interchange | `A` | 13 | Swap 2 and 5: 2+5×3; swap + and ×: 2×5+3 = 13. |
| 38 | equation-correct | `A` | ÷, + | '÷' then '+': 12÷4+5 = 3+5 = 8. |
| 39 | mixed | `A` | 48 | 30−6÷3+4×5 = 30−2+20 = 48. |
| 40 | coded-operation | `B` | 24 | a#b = (a×b)÷2, so 6#8 = 48÷2 = 24. |
| 41 | coded-operation | `C` | 8 | 6#4 = 10, then 10$2 = 10−2 = 8. |

## Checks

- **Symbol substitution (Q0-Q9):** each operator replaced by its stated meaning, then BODMAS applied.
- **Interchange (Q10-Q13, Q37):** the named numbers and signs swapped before evaluation.
- **Coded operations (Q14-Q19, Q36, Q40, Q41):** the definition substituted literally.
- **Equation-correct (Q20-Q23, Q38):** every option evaluated; exactly one balances.
- **BODMAS (Q24-Q29):** multiplication/division before addition/subtraction, left to right.
- **Conditional (Q30-Q33):** the condition tested on `a` (or both operands) before applying the rule.
- **Mixed (Q34, Q35, Q39):** brackets and full precedence.

## Findings

**0 wrong answers.** The defects were all explanation quality: 33 explanations were tautologies
or under the 100-character floor and were rewritten with the substitution and the arithmetic.
Answer positions were A12 B19 C11 D0, with B at 45% and D empty; ten content swaps rebalanced
them to **A11 B11 C10 D10** (longest run 4). Option labels were kept in place and only their
text was swapped, so no keyed value changed.

## Blind re-audit

`random.seed(550)`; options shuffled and the key hidden. All **42/42** keyed options matched the
independently computed value.

## Gate

`audit_file.py --check` **PASS 42/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
42→42, 168→168; `verified_coverage.py` PASS; `verify_quotes.py` 42/42 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a`; the
arithmetic scan above is its replacement.
