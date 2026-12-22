# Deep scan, batch 768 - assam-police-si number system, 14 items read one by one

Every item was recomputed from scratch, not read off the key: factorisation for LCM and HCF, the digit cycle for the unit
digit, long division for the decimal, and the definition for the number-set questions. `audit/scan_quality.py` rejects a
missing index, a repeated reasoning cell or a short row.

| # | question | key | the recomputation on this item | options checked | verdict |
|---|---|---|---|---|---|
| 0 | What is the smallest prime number? | 2 | primes start at 2; 1 is a unit and 0 is not prime | 1, 0, 3 all fail the recomputation | holds |
| 1 | The LCM of 12 and 18 is: | 36 | LCM = 2x2x3x3 = 36 (or 12x18/6) | 48, 72, 108 all fail the recomputation | holds |
| 2 | The HCF of two numbers is 6 and their LCM is 36. If one number is 12,  | 18 | other = HCFxLCM/first = 6x36/12 = 18 | 16, 24, 30 all fail the recomputation | holds |
| 3 | The smallest whole number is: | 0 | whole numbers start at 0, negatives are not whole | 1, 2, -1 all fail the recomputation | holds |
| 4 | The unit digit of 7^25 is: | 7 | cycle 7,9,3,1; 25 = 4x6+1 -> first = 7 | 3, 1, 9 all fail the recomputation | holds |
| 5 | The unit digit of 3^30 is: | 9 | cycle 3,9,7,1; 30 = 4x7+2 -> second = 9 | 1, 3, 7 all fail the recomputation | holds |
| 6 | The decimal form of 3/4 is: | 0.75 | 3/4 = 3 divided by 4 = 0.75 | 0.5, 0.25, 0.34 all fail the recomputation | holds |
| 7 | The value of √(0.09) is: | 0.3 | the root must square back: 0.3 x 0.3 = 0.09 exactly | 3, 0.03, 0.9 all fail the recomputation | holds |
| 8 | Simplify: 3/4 + 1/2 | 5/4 | LCD 4: 3/4 + 2/4 = 5/4 | 1/2, 4/6, 1 all fail the recomputation | holds |
| 9 | A number is divisible by 3 if: | the sum of its digits is divisible by 3 | digit-sum rule: 123 -> 6, divisible by 3 | its last digit is 3, it is an even number, its last digit is 0 all fail the recomputation | holds |
| 10 | The LCM of 8, 12 and 15 is: | 120 | 8=2^3, 12=2^2x3, 15=3x5 -> 2^3x3x5 = 120 | 60, 90, 180 all fail the recomputation | holds |
| 11 | 0 is a: | whole number | 0 is whole, not natural (naturals start at 1) and not prime | natural number, irrational number, prime number all fail the recomputation | holds |
| 12 | The smallest natural number is: | 1 | naturals are 1,2,3 ... so the smallest is 1 | 0, -1, 2 all fail the recomputation | holds |
| 13 | The product of a number and its reciprocal is: | 1 | x times 1/x = 1 for every x that is not 0 | 0, the number itself, -1 all fail the recomputation | holds |
