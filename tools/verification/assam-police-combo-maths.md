# Verification manifest — Assam Police Combo Elementary Mathematics (19 banks, 2,280 items)

Scope: `data/exams/assam-police-combo/elementary-mathematics/{hcf-lcm,
fractions-decimals,square-cube-roots,surds-indices,percentage,profit-loss,
discount,simple-compound-interest,ratio-proportion,partnership,
mixture-alligation,work-wages,pipes-cisterns,time-speed-distance,
problems-on-ages,area-perimeter-2d,surface-area-volume-3d,boats-streams,
algebra-data-interpretation}/question-001.json`.

## Method

1. Every generated item carries a sidecar record in
   `tools/verification/combo-maths-<leaf>.json` with the rule kind and the
   numbers taken from the stem.
2. The first four banks (`hcf-lcm`, `fractions-decimals`, `square-cube-roots`,
   `surds-indices`) are now hard-level 30-type sets and use
   `python3 tools/verify-hard-maths.py`, which rebuilds every key from the
   manifest `kind` and `args`. The other fifteen banks use
   `python3 tools/verify-combo-maths.py`, which recomputes the key with
   `math.gcd` / `math.lcm` / `fractions.Fraction` / `decimal.Decimal`
   independently of the writer. Both check four distinct options, a valid key
   index, both languages present, and a balanced key spread.
3. For relation and "which lies between" items the verifier additionally proves
   that exactly one option is true, so a distractor cannot also be correct.
4. The governing rule for each family was checked against English Wikipedia
   (quotes below). Where Wikipedia defines the objects but does not print the
   combined formula, the item is marked "standard rule, recomputed" rather than
   "verbatim".

Result: **2,280/2,280 items recomputed and matched** — 480 hard items in the
first four banks by `verify-hard-maths.py`, and 1,800 items in the other fifteen
banks by `verify-combo-maths.py`.
The original nineteen sample items were checked by hand before the hard
rebuilds; the first items of the rebuilt banks are re-checked in the session
records below. Values included:
LCM(12,18) = 36; 3/8 = 0.375; √1764 = 42; 2³ x 2⁴ = 2⁷ = 128; 15% of 240 = 36;
Rs 500 -> Rs 575 gives 15% profit; 25% off Rs 800 gives Rs 600; SI on Rs 5,000
at 9% for 3 years = Rs 1,350; Rs 1,200 in 2:3 gives B = Rs 720; Rs 10,000:15,000
= 2:3 gives B = Rs 3,000; alligation (60-45):(45-40) = 3:1; 1/18 + 1/36 = 1/12
gives 12 days; 1/12 - 1/20 = 1/30 gives 30 hours; 180/3 = 60 km/h;
4x + 10 = 2(x + 10) gives x = 5; 1/2 x 12 x 8 = 48 cm2; 5³ = 125 cm3;
12 + 3 = 15 km/h downstream; 12 - 5 = 7 for x + 5 = 12.

## Rules confirmed by Wikipedia

| Rule used | Wikipedia sentence | Article |
|---|---|---|
| LCM is the smallest common multiple | "the smallest positive integer that is divisible by both a and b" | [Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) |
| HCF/GCD is the greatest common divisor | "the largest positive integer that divides each of the integers" | [Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) |
| A fraction is numerator over denominator | "A simple fraction ... consists of an integer numerator ... and a denominator" | [Fraction](https://en.wikipedia.org/wiki/Fraction) |
| Decimals are base-ten positional numerals | "A decimal system ... uses ten as its radix (base)" | [Decimal](https://en.wikipedia.org/wiki/Decimal) |
| A repeating decimal has a periodic digit block | "a decimal representation of a number whose digits are eventually periodic" | [Repeating decimal](https://en.wikipedia.org/wiki/Repeating_decimal) |
| Square root means y with y² = x | "a square root of a number x is a number y such that y²=x" | [Square root](https://en.wikipedia.org/wiki/Square_root) |
| Cube root means y with y³ = x | "a cube root of a number x is a number y that has the given number as its third power; that is y³=x" | [Cube root](https://en.wikipedia.org/wiki/Cube_root) |
| Index/degree and radicand | "The positive integer n is called the index or degree, and the number x of which the root is taken is the radicand." | [Nth root](https://en.wikipedia.org/wiki/Nth_root) |
| Multiplying powers of one base adds indices | "the product is the same base b to the power of the sum m + n" | [Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) |
| Rationalising a monomial radical denominator | "multiplying the numerator and the denominator by ... and replacing ..." | [Rationalisation](https://en.wikipedia.org/wiki/Rationalisation_(mathematics)) |
| Rationalising a binomial radical denominator uses the conjugate | "rationalisation consists of multiplying the numerator and the denominator by the conjugate a−b√x" | [Rationalisation](https://en.wikipedia.org/wiki/Rationalisation_(mathematics)) |
| Percent means a fraction of 100 | "a percentage, percent, or per cent is a number or ratio expressed as a fraction of 100" | [Percentage](https://en.wikipedia.org/wiki/Percentage) |
| Percentage change divides by the starting value | "By multiplying these ratios by 100 they can be expressed as percentages so the terms percentage change ... are also commonly used" | [Relative change](https://en.wikipedia.org/wiki/Relative_change_and_difference) |
| Weighted mean gives larger weight to some points | "some data points contribute more than others" | [Weighted arithmetic mean](https://en.wikipedia.org/wiki/Weighted_arithmetic_mean) |
| Profit margin compares profit with revenue | "Profit margin is a financial ratio that measures the percentage of profit earned by a company in relation to its revenue" | [Profit margin](https://en.wikipedia.org/wiki/Profit_margin) |
| Cost price is the purchase value of inventory | "the cost price represents the specific inventory value that represents unit price purchased" | [Cost price](https://en.wikipedia.org/wiki/Cost_price) |
| Discount reduces the basic sale price | "Discounts are reductions applied to the basic sale price of goods or services" | [Discounts and allowances](https://en.wikipedia.org/wiki/Discounts_and_allowances) |
| Interest is a payment above the principal | "interest is payment from a debtor or deposit-taking financial institution to a lender or depositor of an amount above repayment of the principal sum, at a particular rate" | [Interest (economics)](https://en.wikipedia.org/wiki/Interest_(economics)) |
| Compound interest is interest on interest | "Compound interest or anatocism is interest accumulated from a principal sum and previously accumulated interest" | [Compound interest](https://en.wikipedia.org/wiki/Compound_interest) |
| Depreciation is a fall in the value of an asset | "an actual reduction in the fair value of an asset, such as the decrease in value of factory equipment each year as it is used and wears" | [Depreciation](https://en.wikipedia.org/wiki/Depreciation) |
| A ratio compares two quantities | "a ratio shows how many times one number contains another" | [Ratio](https://en.wikipedia.org/wiki/Ratio) |
| Direct proportion means a constant ratio | "two sequences ... are proportional or directly proportional if their corresponding elements have a constant ratio" | [Proportionality](https://en.wikipedia.org/wiki/Proportionality_(mathematics)) |
| Inverse proportion means a constant product | "Two sequences are inversely proportional if corresponding elements have a constant product." | [Proportionality](https://en.wikipedia.org/wiki/Proportionality_(mathematics)) |
| Partnership is a cooperative agreement | "A partnership is an agreement where parties agree to cooperate to advance their mutual interests." | [Partnership](https://en.wikipedia.org/wiki/Partnership) |
| A mixture is a physical combination | "a mixture is a material made up of two or more different chemical substances which can be separated by physical method" | [Mixture](https://en.wikipedia.org/wiki/Mixture) |
| Alligation solves mixture problems | "Alligation is an old-fashioned and practical method of solving arithmetic problems related to mixtures of ingredients or materials." | [Alligation](https://en.wikipedia.org/wiki/Alligation) |
| Speed is distance per unit time | "the speed of a moving object is the rate at which the distance travelled by the object changes with time" | [Speed](https://en.wikipedia.org/wiki/Speed) |
| Area measures the size of a region | "Area is the measure of a region's size on a surface." | [Area](https://en.wikipedia.org/wiki/Area) |
| Perimeter is the boundary length | "A perimeter is the length of a closed boundary that encompasses, surrounds, or outlines either a two-dimensional shape or a one-dimensional line." | [Perimeter](https://en.wikipedia.org/wiki/Perimeter) |
| Area of a circle is πr² | "the area enclosed by a circle of radius r is πr2" | [Area of a circle](https://en.wikipedia.org/wiki/Area_of_a_circle) |
| Volume measures 3D space | "Volume is a measure of regions in three-dimensional space." | [Volume](https://en.wikipedia.org/wiki/Volume) |
| Algebra manipulates expressions with variables | "Algebra is a branch of mathematics that deals with abstract systems, known as algebraic structures, and the manipulation of expressions within those systems." | [Algebra](https://en.wikipedia.org/wiki/Algebra) |
| Relative velocity uses the observer frame | "The relative velocity of an object B with respect to an observer A ... is the velocity vector of B measured in the rest frame of A." | [Relative velocity](https://en.wikipedia.org/wiki/Relative_velocity) |

## Standard rules applied and recomputed (not printed verbatim on Wikipedia)

These follow directly from the definitions above. Every item was recomputed, so
the answer is checked even though the sentence is not quoted:

- HCF of fractions = HCF(numerators) / LCM(denominators); LCM of fractions =
  LCM(numerators) / HCF(denominators).
- Greatest number leaving a fixed remainder r: HCF(a−r, b−r, c−r), valid only
  when the divisor exceeds r (the verifier asserts this).
- Least number leaving a fixed remainder r: LCM(a, b, c) + r.
- Least number leaving remainders with a common deficit d: LCM(a, b, c) − d.
- Least perfect square divisible by a and b: raise each odd prime exponent of
  LCM(a, b) to the next even power.
- Least multiplier/divisor that makes a number a perfect square or cube: make
  every prime exponent even (square) or a multiple of 3 (cube).
- Least number to add/subtract to reach a multiple or a perfect square:
  remainder arithmetic, asserted by the verifier.
- Difference of squares a² − b² = (a−b)(a+b); "ending in 5" square shortcut
  (10k+5)² = 100k(k+1) + 25.
- √(a+2√b) = √x + √y when x+y = a and xy = b.
- x = a+√b with a²−b = 1 gives 1/x = a−√b, so x + 1/x = 2a.
- Percentage of a number = pN/100; what percent = (M/N)100; whole from a percent
  = 100M/p; increase/decrease multiply by (100±p)/100; successive changes
  multiply the factors; reverse a change by dividing by the factor.
- Profit% = (SP−CP)/CP x 100; loss% = (CP−SP)/CP x 100; SP = CP(100±p)/100;
  CP = SP x 100/(100±p); two items at the same price, one +p% and one −p%,
  give a net loss of p²/100%.
- Discount% = (MP−SP)/MP x 100; SP = MP(100−d)/100; MP = SP x 100/(100−d);
  successive discounts multiply (100−d1)(100−d2).../100; markup m and discount d
  give profit ((100+m)(100−d)/100 − 100)%.
- SI = PRT/100; amount = P + SI; CI = P[(1+R/100)^T − 1]; half-yearly uses R/2
  and 2T; quarterly uses R/4 and 4T; CI−SI for 2 years = P(R/100)²; for 3 years
  = P[3(R/100)² + (R/100)³]; SI:CI for 2 years = 200:(200+R).
- Ratio a:b means a/b; divide N in a:b:c by parts; if a:b and b:c, make b
  common; fourth proportional x = bc/a; third proportional x = b²/a; mean
  proportional x = √(ab); duplicate a²:b², triplicate a³:b³.
- Partnership profit ratio = capital x time; share = total x C_i T_i / ΣC_j T_j;
  equal-savings problems solve the linear system; a working partner's salary is
  paid before the profit split.
- Mixture concentration = weighted average; alligation ratio =
  (dearer − mean):(mean − cheaper); dilution and evaporation preserve the
  solute; repeated replacement leaves V(1 − x/V)^n; dry matter is conserved.
- Work rate = 1/days; combined rate = sum; time = 1/rate; wages split by work
  rate; men x days is constant; alternate-day work uses a two-day block.
- Pipe rate = 1/hours; net rate = fill rates - drain rates; capacity = rate x
  time; a leak that turns a hours into t hours has rate 1/a - 1/t.
- Speed = distance/time; relative speed is the sum for opposite motion and the
  difference for same-direction motion; a train crossing a pole covers its own
  length, and crossing a platform covers length + platform; equal-distance
  average speed is 2ab/(a+b); late/early distance = ab(x+y)/(60(b-a)).
- Ages: turn each sentence into a linear equation; ratio k means ages ak and bk;
  after t years add t to both, before t years subtract t from both.
- Area/perimeter: rectangle lb and 2(l+b); square a² and 4a; triangle bh/2;
  parallelogram bh; trapezium (a+b)h/2; rhombus d1d2/2; circle πr² and 2πr;
  semicircle πr²/2 and πr+2r; ring π(R²-r²); equilateral perimeter 3a;
  square from diagonal d²/2; rectangle diagonal √(l²+b²).
- 3D: cube a³ and 6a²; cuboid lbh and 2(lb+bh+hl); cylinder πr²h, 2πr(r+h)
  and 2πrh; sphere 4/3πr³ and 4πr²; cone 1/3πr²h, πrl and πr(l+r); hemisphere
  2/3πr³ and 3πr²; cuboid diagonal √(l²+b²+h²); 1 litre = 1000 cm³.
- Boats: downstream b+s, upstream b-s; b = (down+up)/2, s = (down-up)/2;
  round-trip average 2du/(d+u); equal-distance time ratio (b+s):(b-s);
  two boats approaching have relative speed b1+b2 (stream cancels).
- Algebra: isolate x by inverse operations; (a+b)² = a²+2ab+b²;
  a²-b² = (a+b)(a-b); AP nth term a+(n-1)d and sum n/2(2a+(n-1)d).
- Data interpretation: read the table, add the row, divide by the number of
  days for the average, and compare two entries as a ratio or percentage.

## Duplicate review

- Exact stem matches against the whole `data/` tree: **0**.
- Same-number near-duplicates at similarity >= 0.90: **90**. All are the same
  formula with different numbers (mostly circle, square, cube and boat
  templates); no two questions ask the same operation on the same numbers.
  Exact duplicates were removed by changing the numbers or the wording.
- Answer-key spread in every bank: 29/30/31/30 or 29/31/30/30.

## Absent from Wikipedia (own-data fallback)

None. Every family has a definition or formula on the articles above, and every
answer was independently recomputed. No item in these eight banks is marked
`unverified`.

## Reproduce

```bash
python3 tools/verify-combo-maths.py          # all nineteen banks
python3 tools/verify-combo-maths.py percentage  # one bank
python3 tools/audit-combo-banks.py --all-data --near  # options, explanations, duplicates
```

## Hard rebuild — percentage, profit-loss, discount, simple-compound-interest (1 Dec 2026)

The owner asked for the next four Elementary Mathematics topics at hard level.
Each now has **20 question types x 6 parameter variants = 120 items**. This is
deliberately broader than one template per topic: the banks cover direct
percentage, reverse percentage, successive change, commodity consumption,
mixture percentages, exam pass marks and population; cost/selling price,
markup, false weight, two-article loss, dishonest dealer and overheads; marked
price, successive discounts, buy-x-get-y, tax, break-even and equivalent
discount; simple interest, amount, rate, time, doubling/tripling, CI-SI
difference for two and three years, half-yearly and quarterly compounding,
depreciation, growth, two-rate compounding and principal/rate/time from amount.

- Builders: `tools/gen-combo-percentage.py`,
  `tools/gen-combo-profit-loss.py`, `tools/gen-combo-discount.py`,
  `tools/gen-combo-interest.py`.
- Each item has `difficulty: "hard"`, `tags: [leaf, kind]`, `_kind`, `_args`,
  and a Wikipedia `source` URL.
- Source coverage: 120/120 in each bank. URLs used:
  `Percentage`, `Profit_and_loss`, `Discounting`, `Interest`,
  `Simple_interest`, `Compound_interest`. All six returned HTTP 200.
- Wikipedia defines the concepts and the governing rules. For each item the
  numeric key was recomputed independently from the stem by
  `tools/verify-combo-maths.py`; the article supports the rule, while the
  arithmetic is checked by the verifier, not copied from Wikipedia.
- Gate results:
  - `python3 tools/verify-combo-maths.py percentage` -> 120/120, `OK`
  - `python3 tools/verify-combo-maths.py profit-loss` -> 120/120, `OK`
  - `python3 tools/verify-combo-maths.py discount` -> 120/120, `OK`
  - `python3 tools/verify-combo-maths.py simple-compound-interest` -> 120/120, `OK`
  - `python3 tools/audit-combo-banks.py percentage profit-loss discount
    simple-compound-interest --all-data --near` -> `checked 480 items in 4
    bank(s)` / `OK`; same-number near-duplicates >= 0.90: 0.
  - `node tools/balance-answer-keys.js --check` -> 0 skewed topics; key spread
    30/30/30/30 in each bank.
  - `python3 tools/render-combo-qa.py --check` -> `drift: 0`.
  - `node tools/check-topic-notes.js` -> 176 topics, 0 problems.
  - `node tools/seo-audit.js` -> thin 0, sitemap alt drift 0, sitemap alt miss 0.
- Study notes added to EN and `/as/` pages. Word counts EN/AS: percentage
  1571/1327; profit-loss 1517/1328; discount 1511/1314;
  simple-compound-interest 1619/1344.
- Sample hand-checks: 17% of 1360 = 231.2; Rs 1240 -> Rs 1513 gives profit
  1365/62% (about 22.02%); 17% off Rs 1240 gives Rs 1029.20; SI on Rs 6400 at
  9% for 3 years is Rs 1728.

## Hard-first ordering (29 Nov 2026)

The four opening banks (`hcf-lcm`, `fractions-decimals`, `square-cube-roots`,
`surds-indices`) are ordered by `tools/order-combo-hard-first.py`. It keeps all
120 items and their ids, but interleaves the hardest item from each type first
so page 1 opens with multi-step questions. `--check` fails if the order drifts.
The verifier, audit, key-balance and render checks were re-run after ordering.


## Hard four banks rebuilt (30 Nov 2026)

The four opening leaves were replaced with **30 question types x 4 parameter
variants = 120 items each** (480 total). The builders are
`tools/gen_hard_maths_four.py`, `tools/hard_maths_frac.py`,
`tools/hard_maths_roots.py` and `tools/hard_maths_surds.py`.

Each item stores `difficulty: "hard"`, topic/type tags and a Wikipedia concept
URL in `source`. Seven concept URLs were checked and returned HTTP 200:
`Greatest_common_divisor`, `Least_common_multiple`, `Fraction`, `Decimal`,
`Square_root`, `Cube_root`, `Exponentiation`. Every numeric answer is
recomputed from the stem; no item is marked unverified.

Gates:

- `python3 tools/verify-hard-maths.py` -> 4 x 120 checked, `OK`.
- `python3 tools/audit-combo-banks.py --dir ... hcf-lcm fractions-decimals square-cube-roots surds-indices --near`
  -> `checked 480 items in 4 bank(s)` / `OK`; `same-number near-duplicates >= 0.90: 0`.
- `python3 tools/render-combo-qa.py --check` -> `drift: 0`.
- `node tools/build-question-counts.js`, `node tools/sync-sitemap-alts.js`,
  `node tools/seo-audit.js` all clean for the standard fields.

## Next four banks rebuilt hard (29 Nov 2026)

Banks: `ratio-proportion`, `partnership`, `mixture-alligation`, `work-wages`.
Each has 120 items (20 types x 6 variants), all `difficulty: "hard"`, bilingual,
with a live Wikipedia `source`.

Source URLs, all HTTP 200 on 29 Nov 2026:

- Ratio: `https://en.wikipedia.org/wiki/Ratio`
- Proportionality: `https://en.wikipedia.org/wiki/Proportionality_(mathematics)`
- Map scale: `https://en.wikipedia.org/wiki/Scale_(map)`
- Partnership: `https://en.wikipedia.org/wiki/Partnership`
- Alligation: `https://en.wikipedia.org/wiki/Alligation`
- Mixture: `https://en.wikipedia.org/wiki/Mixture`
- Work: `https://en.wikipedia.org/wiki/Work_(human_activity)`
- Wage: `https://en.wikipedia.org/wiki/Wage`

The previous dead `https://en.wikipedia.org/wiki/Time_and_work` link is retired.
`tools/combo_bank.py` maps each kind to the appropriate article, and every
numeric key is recomputed from the stem by `tools/verify-combo-maths.py`.

Gate results:

- `python3 tools/verify-combo-maths.py <leaf>` for each of the four leaves:
  120/120 recomputed, key spread 30/30/30/30, `OK`.
- `python3 tools/audit-combo-banks.py ratio-proportion partnership
  mixture-alligation work-wages --all-data --near`: 480 items, `OK`,
  same-number near-duplicates >= 0.90: 0.
- `python3 tools/render-combo-qa.py --check`: `drift: 0`.
- `node tools/check-topic-notes.js`: 176 topics, 0 problems.
- `node tools/seo-audit.js`: thin 0, sitemap alt drift 0.
- `node tools/sync-home-hero-count.js --check`: 107,721 questions / 981 topics /
  21 PDFs, no drift.

Study notes were added on all eight EN/AS pages, adapted from the older Assam
Police and ADRE pages. Word counts (EN/AS): ratio-proportion 1493/1416,
partnership 1885/1411, mixture-alligation 1861/1445, work-wages 1572/1450.

## Pipes, TSD, boats and ages rebuilt hard (2 Dec 2026)

Banks: `pipes-cisterns`, `time-speed-distance`, `boats-streams`,
`problems-on-ages`. Each has 120 items (20 types x 6 variants), all
`difficulty: "hard"`, bilingual, with a live Wikipedia `source`.

Sources, all HTTP 200:

- Pipes: `https://en.wikipedia.org/wiki/Cistern`
- Speed/distance: `https://en.wikipedia.org/wiki/Speed`
- Relative motion: `https://en.wikipedia.org/wiki/Relative_velocity`
- Boats: `https://en.wikipedia.org/wiki/Boat`
- Ages: `https://en.wikipedia.org/wiki/Elementary_algebra`

`v_age_years_since` was corrected to `son x (m-k)/(m-1)`, because the father
was a larger multiple in the past. Age answers are whole numbers.

Gates:

- `python3 tools/verify-combo-maths.py <leaf>` for the four leaves:
  120/120 recomputed, key spread 30/30/30/30, `OK`.
- `python3 tools/audit-combo-banks.py pipes-cisterns time-speed-distance
  boats-streams problems-on-ages --all-data --near`: 480 items, `OK`,
  same-number near-duplicates >= 0.90: 0.
- `python3 tools/render-combo-qa.py --check`: `drift: 0`.
- `node tools/seo-audit.js`: thin 0, sitemap alt drift 0.
- `node tools/sync-home-hero-count.js --check`: 107,721 questions / 981 topics /
  21 PDFs, no drift.

Study notes were added on all eight EN/AS pages. Word counts (EN/AS):
pipes-cisterns 1967/1415, time-speed-distance 2327/1762,
boats-streams 1874/1444, problems-on-ages 1821/1432.

## Algebra, 2D mensuration and 3D mensuration rebuilt hard (2 Dec 2026)

Final three Elementary Mathematics banks: `algebra-data-interpretation`,
`area-perimeter-2d`, `surface-area-volume-3d`. Each has 120 items
(20 types x 6 variants), all `difficulty: "hard"`, bilingual, with a live
Wikipedia `source`. All 19 elementary topics are now at 120 hard items.

Sources checked live: Elementary algebra, Arithmetic progression, Average,
Table (information), Area, Perimeter, Triangle, Rectangle, Square, Circle,
Parallelogram, Trapezoid, Rhombus, Cube, Cuboid, Cylinder, Sphere, Cone,
Hemisphere, Volume and Surface area.

Gates:

- `python3 tools/verify-combo-maths.py <leaf>` for the three leaves:
  120/120 recomputed, key spread 30/30/30/30, `OK`.
- `python3 tools/audit-combo-banks.py algebra-data-interpretation
  area-perimeter-2d surface-area-volume-3d --all-data --near`: 360 items,
  `OK`, same-number near-duplicates >= 0.90: 0.
- `python3 tools/render-combo-qa.py --check`: `drift: 0`.
- `node tools/seo-audit.js`: thin 0, missing canonical/JSON-LD 0, sitemap alt
  drift 0.
- `node tools/sync-home-hero-count.js --check`: 107,721 questions / 981 topics /
  21 PDFs, no drift.

Study notes were added on all six EN/AS pages. Word counts (EN/AS):
algebra-data-interpretation 2456/1870, area-perimeter-2d 1954/1440,
surface-area-volume-3d 1986/1333.
