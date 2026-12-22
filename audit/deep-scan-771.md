# Deep scan, batch 771 - assam-police-si LCM and HCF, 17 items read one by one

Every item was factored from scratch: prime factorisation for both LCM and HCF, the difference rule for the 'same
remainder' items (subtract first, then HCF), LCM plus the remainder for the 'leaves remainder k' items, the m x 180
division for the largest n-digit multiple items, and HCF/LCM of fractions as HCF of numerators over LCM of denominators.

| # | question | key | the recomputation on this item | options checked | verdict |
|---|---|---|---|---|---|
| 0 | Find the LCM of 12 and 18. | 36 | 2^2 x 3^2 = 36 (24 fails: 18 does not divide 24) | 32, 24, 72 fail the same step | holds |
| 1 | Find the HCF of 24 and 36. | 12 | common primes to the lowest power: 2^2 x 3 = 12 | 6, 18, 24 fail the same step | holds |
| 2 | Three bells ring at intervals of 6, 8 and 12 minutes. If they st | 24 | LCM(6,8,12) = 8 x 3 = 24 | 12, 18, 36 fail the same step | holds |
| 3 | Find the smallest number which is exactly divisible by 12, 15 an | 60 | LCM(12,15,20) = 2^2 x 3 x 5 = 60 | 180, 30, 120 fail the same step | holds |
| 4 | Find the largest number that divides 62, 132 and 237 leaving the | 35 | HCF(70,105,175) = 35 from the differences | 15, 5, 70 fail the same step | holds |
| 5 | Find the HCF of the fractions 3/4, 5/6 and 7/8. | 1/24 | the fraction rule gives HCF of 3,5,7 over LCM of 4,6,8, which is 1/24 | 1/8, 1/12, 21/24 fail the same step | holds |
| 6 | Find the smallest number which when divided by 12, 15 and 18 lea | 185 | LCM(12,15,18) = 180; 180 + 5 = 185 | 175, 180, 190 fail the same step | holds |
| 7 | Find the greatest number that divides 125 and 200 leaving a rema | 15 | subtract the remainder first: HCF of 120 and 195 is 15 | 5, 45, 25 fail the same step | holds |
| 8 | Find the LCM of 8, 9, 12 and 15. | 360 | 2^3 x 3^2 x 5 = 360 | 240, 180, 720 fail the same step | holds |
| 9 | Two numbers are in the ratio 3 : 4 and their HCF is 5. Find thei | 60 | numbers 15 and 20; LCM = 60 = 3x4x5 | 30, 45, 75 fail the same step | holds |
| 10 | Find the least number which when divided by 5, 6, 7 and 8 leaves | 843 | LCM(5,6,7,8) = 840; 840 + 3 = 843 | 840, 841, 846 fail the same step | holds |
| 11 | Find the largest 4-digit number exactly divisible by 12, 15 and  | 9900 | 9999/180 = 55.55 -> 55 x 180 = 9900 | 9000, 990, 9990 fail the same step | holds |
| 12 | Find the LCM of 21, 28 and 36. | 252 | 2^2 x 3^2 x 7 = 252 | 210, 126, 504 fail the same step | holds |
| 13 | The HCF of two numbers is 9 and their LCM is 108. If one number  | 36 | 9 x 108 / 27 = 36 | 54, 12, 18 fail the same step | holds |
| 14 | Three traffic lights change after every 48, 72 and 108 seconds.  | 432 seconds | 2^4 x 3^3 = 432 seconds = 7 min 12 s | 360 seconds, 420 seconds, 480 seconds fail the same step | holds |
| 15 | Find the greatest 3-digit number exactly divisible by 8, 10 and  | 960 | 8 x 120 = 960 (9 x 120 is four digits) | 900, 990, 980 fail the same step | holds |
| 16 | Find the greatest number that divides 245 and 1029 leaving a rem | 16 | subtract 5 first: the common power of 2 in 240 and 1024 gives 16 | 12, 32, 8 fail the same step | holds |
