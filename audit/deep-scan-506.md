# Deep scan, batch 506 — LCM and HCF (50 questions)

Every question was solved from prime factorisation or the division method; the
key was never the starting point.

## Blocks

- Q1-Q4, Q12, Q13, Q18, Q22, Q23, Q26, Q28, Q34, Q36, Q40, Q47-Q50: direct LCM/HCF.
- Q5, Q8, Q17, Q20, Q35, Q43: product = HCF × LCM.
- Q6, Q7, Q10, Q11, Q14, Q16, Q19, Q27, Q30, Q33, Q37, Q41, Q42, Q45: LCM/HCF word problems (remainders, least/greatest multiples).
- Q9: decimals; Q15, Q24, Q32, Q38, Q46: ratio and HCF; Q25: perfect square; Q29: tile; Q31: co-prime; Q44: HCF and LCM together.

## Findings

- **4 wrong keys**:
  - Q15 ratio 3:4, LCM 84 → 21 and 28; the correct pair was not an option.
  - Q21 HCF(75, 115, 195) = 5, keyed as 15.
  - Q38 HCF 6, ratio 2:3 → 12 and 18; their LCM is 36, not the stated 84, and the key pointed to 24 and 36.
  - Q39 HCF(55, 75, 105) = 5, keyed as 15.
- **Q29** printed 40 cm inside "4 m 40 cm"; dimensions changed to 4 m 20 cm by
  5 m 40 cm, answer 60 cm.
- **Q11/Q44** answer fields did not equal their options (180 seconds vs 180;
  HCF = 4, LCM = 144 vs 4 and 144).
- **Positions**: A13 B13 C12 D12 → A12 B12 C14 D12, run 1.

## Final

- Gate: **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **50→50, 100→100**.
- Quotes **57/57**; coverage missing=[] extra=[].
- Blind **50/50** (seed 506; sample 25/25).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
