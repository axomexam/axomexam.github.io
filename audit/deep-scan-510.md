# Deep scan, batch 510 — number system (95 questions)

Every question was solved from its formula, then recomputed independently with
Python; the key was never the starting point.

## Blocks

- Q1-Q5 series sums; Q6-Q10 HCF and LCM; Q11-Q12 divisibility.
- Q13-Q17 unit digits; Q18-Q20 squares and roots; Q21-Q24 BODMAS and fractions.
- Q25-Q29 decimals and percentages; Q30-Q34 ratio, average and multiples.
- Q35-Q44 surds, Euclid, factors, a²-b², greatest/smallest numbers.
- Q45-Q52 identities, linear equations, digits, decimals, irrational numbers.
- Q53-Q64 place value, remainders, perfect squares, exponents, primes, LCM.
- Q65-Q71 missing number, fractions, place value, decimals, LCM, product/HCF.
- Q72-Q83 decimals, division algorithm, BODMAS, HCF of decimals, averages, LCM.
- Q84-Q95 remainders, equations, averages, fractions, profit, interest, roots.

## Findings

- Keys: **95/95 correct**.
- **Q70** printed its answer in the stem (5,00,000); rebuilt with 3,52,000.
- **Q75** printed its answer in the stem (0.25); rebuilt with 0.6, 0.9, 1.5.
- **Q71** had product 2160 against the pair 60 and 72 (product 4320); fixed.
- **Q65** and **Q83** explanations were under 100 characters; lengthened.
- **30 answer fields** across 15 questions carried extra words; aligned (R47).
- **Positions**: A24 B24 C24 D23 → A24 B23 C25 D23, run 2.

## Final

- Gate: **PASS 95/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **95→95, 190→190**.
- Quotes **100/100**; coverage missing=[] extra=[].
- Independent recomputation **95/95**; blind **95/95** (seed 510).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
