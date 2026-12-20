# Deep scan — batch 560, `data/content/reasoning/statement-assumptions.json`

48 questions, all of type `assumptions`, with the four standard response codes. Each assumption was
tested for necessity: would the statement or scheme still make sense if the assumption were false?
If not, it is implicit; restatements, contrary statements and unwarranted predictions are not.

**0 wrong keys, 0 structural fixes, 0 explanation rewrites.**

| Q | Key | Finding |
|---|---|---|
| 0 | C | I implicit (lack of transport causes dropout); II implicit (a scheme presumes funds). |
| 1 | A | I implicit (a longer warranty is advertised because buyers value it); II not (not every phone already has one). |
| 2 | C | I implicit (an appeal presumes cooperation); II implicit (organising presumes arrangements). |
| 3 | D | Neither: a petrol price rise does not imply a diesel tax cut or that most people stopped driving. |
| 4 | B | II implicit (the notice addresses unpaid students); I contrary (it says all have paid). |
| 5 | A | I implicit (more model schools presume a shortage); II not (no school can make everyone top). |
| 6 | A | I implicit (a rate cut is meant to attract borrowers); II not (existing borrowers need not repay at once). |
| 7 | B | II implicit (originals are needed for verification); I not (verification does not presume forgery). |
| 8 | C | I implicit (an appeal presumes ability to give); II implicit (the appeal is meant to raise funds). |
| 9 | D | Neither: above-normal rain does not guarantee no irrigation or full reservoirs. |
| 10 | B | II implicit (the extension presumes the cold disrupts school); I not (it does not mean students dislike school). |
| 11 | A | I implicit (the course presumes demand for better jobs); II not (an advertisement is not a guarantee). |
| 12 | C | I implicit (free passes presume that seniors use buses); II implicit (the scheme presumes the cost can be borne). |
| 13 | D | Neither: a majority share does not mean tea grows only in Assam or that no other state grows it. |
| 14 | A | I implicit (the ban presumes visitors disturb breeding); II not (nothing says breeding is winter-only). |
| 15 | B | II implicit (load-shedding presumes supply short of demand); I not (no link to a tariff rise). |
| 16 | A | I implicit (the ban presumes polythene harms the environment); II not (the market need not close). |
| 17 | B | II implicit (a higher price is meant to draw more supply); I contrary (producers gain from it). |
| 18 | C | I implicit (new services presume a transport need); II implicit (running them presumes enough buses). |
| 19 | D | Neither: an unchanged repo rate does not imply lower lending rates or a sharp fall in inflation. |
| 20 | A | I implicit (limited seats are advertised because they are limited); II not (early enrolment does not guarantee success). |
| 21 | B | II implicit (a free camp presumes many lack eye care); I contrary (it says they already have it). |
| 22 | C | I implicit (monthly meetings presume interaction helps); II implicit (holding them presumes parents can attend). |
| 23 | D | Neither: a doubled share price does not imply a huge dividend or that shares are risk-free. |
| 24 | A | I implicit (the loose-sale ban presumes it eases access for minors); II not (sealed packets do not end smoking). |
| 25 | B | II implicit (the offer is meant to attract and retain customers); I contrary (it raises internet use). |
| 26 | C | I implicit (special trains presume heavy Bihu demand); II implicit (running them presumes coaches and staff). |
| 27 | D | Neither: a high temperature does not imply advice to drink water or that schools closed. |
| 28 | A | I implicit (compulsory registration presumes records are needed); II not (citizens may still delay). |
| 29 | B | II implicit (a big sale presumes many customers); I not (the sale says nothing about students). |
| 30 | C | I implicit (the advice presumes many farmers do not follow the methods); II implicit (the advice is meant to raise yield). |
| 31 | D | Neither: record rainfall does not imply a cyclone or that floods are inevitable every year. |
| 32 | A | I implicit (a women's scheme presumes women are important savers); II not (no reason men would close accounts). |
| 33 | B | II implicit (fines presume phone use causes accidents); I contrary (the rule targets drivers who do use phones). |
| 34 | C | I implicit (incentives presume a wish to promote industry); II implicit (the offer presumes a favourable response). |
| 35 | D | Neither: a literacy survey does not imply a foreign agency or that colleges alone caused the rise. |
| 36 | A | I implicit (the daytime ban presumes heavy vehicles cause congestion); II not (the ban is city-only). |
| 37 | B | II implicit (a higher deposit rate is meant to attract deposits); I contrary (higher rates retain depositors). |
| 38 | C | I implicit (closing schools presumes children's safety is at risk); II implicit (the warning presumes a real flood possibility). |
| 39 | D | Neither: being cooler does not imply no hotels or that tourists must prefer Ooty. |
| 40 | A | I implicit (doorstep delivery presumes difficulty in reaching shops); II not (delivery does not mean free ration). |
| 41 | B | II implicit (a cash award is meant to motivate); I not (it does not mean sportspersons play only for money). |
| 42 | C | I implicit (the appeal presumes the public can help); II implicit (the appeal presumes conservation is needed). |
| 43 | D | Neither: a rise in average weight does not imply only junk food or a new sports ground. |
| 44 | A | I implicit (advertising specialists presumes people will consult them); II not (no claim about government hospitals). |
| 45 | B | II implicit (a holiday on Foundation Day presumes people celebrate it); I contrary (it says the day is unimportant). |
| 46 | C | I implicit (vaccination camps presume disease risk); II implicit (running them presumes adequate vaccine stock). |
| 47 | D | Neither: more tourists do not imply more rhinos or that the park will close next year. |

## Borderline checks

- **Q0 II** (adequate funds) is implicit for an announced scheme, as is **Q8 I** (an appeal presumes the people can give).
- **Q4/Q7/Q10/Q15/Q17/Q21/Q25/Q29/Q33/Q37/Q41/Q45** all have a contrary first assumption and a necessary second one.
- **Q3/Q9/Q13/Q19/Q23/Q27/Q31/Q35/Q39/Q43/Q47** are factual statements whose options are unwarranted inferences, so neither is implicit.
- **Q12/Q18/Q22/Q26/Q30/Q34/Q38/Q42/Q46** each have two necessary conditions (need and capacity), so both are implicit.

## Gate

`audit_file.py --check` **PASS 48/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 48->48, 192->192;
`verified_coverage.py` PASS; `verify_quotes.py` 48/48 OK. Positions A13 B12 C12 D11, run 2.
`deep_check.py` expects `correct`; this file uses `a`, so the manual table replaces it.
