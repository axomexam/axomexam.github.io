#!/usr/bin/env python3
"""Simple & Compound Interest bank: 20 families, six each, 119 + sample."""

from fractions import Fraction
from combo_bank import add, write_bank, num_str, pct_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, pct=False, money=False):
    if money:
        add(rows, en, as_, f"Rs {num_str(v)}", dists(v, prefix="Rs "), exp_en, exp_as, verify)
    elif pct:
        add(rows, en, as_, pct_str(v), dists(v, suffix="%", pct=True), exp_en, exp_as, verify)
    else:
        add(rows, en, as_, num_str(v), dists(v), exp_en, exp_as, verify)


# 1. Simple interest
for p, r, t in [(6400, 9, 3), (7800, 7, 4), (9600, 11, 2), (12500, 8, 5), (8400, 13, 3), (7200, 12, 4)]:
    v = Fraction(p * r * t, 100)
    put(f"Find the simple interest on Rs {p} at {r}% per annum for {t} years.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে {t} বছৰৰ সৰল সুত নিৰ্ণয় কৰা।",
        v, ("si", [p, r, t]),
        f"SI = P x R x T / 100 = {p} x {r} x {t} / 100 = Rs {num_str(v)}.",
        f"সৰল সুত = P x R x T / 100 = {p} x {r} x {t} / 100 = {num_str(v)} টকা।", money=True)

# 2. Amount under simple interest
for p, r, t in [(6400, 9, 3), (7800, 7, 4), (9600, 11, 2), (12500, 8, 5), (8400, 13, 3), (7200, 12, 4)]:
    v = Fraction(p) + Fraction(p * r * t, 100)
    put(f"Find the amount on Rs {p} at {r}% per annum simple interest for {t} years.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% সৰল সুত হাৰে {t} বছৰৰ মুঠ ধন নিৰ্ণয় কৰা।",
        v, ("si_amount", [p, r, t]),
        f"SI = {p} x {r} x {t} / 100 = {num_str(Fraction(p*r*t,100))}; amount = {p} + {num_str(Fraction(p*r*t,100))} = Rs {num_str(v)}.",
        f"সৰল সুত = {p} x {r} x {t} / 100 = {num_str(Fraction(p*r*t,100))}; মুঠ = {p} + {num_str(Fraction(p*r*t,100))} = {num_str(v)} টকা।", money=True)

# 3. Rate from simple interest
for si, p, t in [(1728, 6400, 3), (2184, 7800, 4), (2112, 9600, 2), (5000, 12500, 5), (3276, 8400, 3), (3456, 7200, 4)]:
    v = Fraction(si * 100, p * t)
    put(f"The simple interest on Rs {p} for {t} years is Rs {si}. Find the rate per annum.",
        f"{p} টকাৰ {t} বছৰৰ সৰল সুত {si} টকা। বছৰি হাৰ নিৰ্ণয় কৰা।",
        v, ("si_rate", [si, p, t]),
        f"R = SI x 100 / (P x T) = {si} x 100 / ({p} x {t}) = {pct_str(v)}.",
        f"R = SI x 100 / (P x T) = {si} x 100 / ({p} x {t}) = {pct_str(v)}।", pct=True)

# 4. Time from simple interest
for si, p, r in [(1728, 6400, 9), (2184, 7800, 7), (2112, 9600, 11), (5000, 12500, 8), (3276, 8400, 13), (3456, 7200, 12)]:
    v = Fraction(si * 100, p * r)
    put(f"The simple interest on Rs {p} at {r}% per annum is Rs {si}. Find the time.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে সৰল সুত {si} টকা। সময় নিৰ্ণয় কৰা।",
        v, ("si_time", [si, p, r]),
        f"T = SI x 100 / (P x R) = {si} x 100 / ({p} x {r}) = {num_str(v)} years.",
        f"T = SI x 100 / (P x R) = {si} x 100 / ({p} x {r}) = {num_str(v)} বছৰ।")

# 5. Principal from simple interest
for si, r, t in [(1728, 9, 3), (2184, 7, 4), (2112, 11, 2), (5000, 8, 5), (3276, 13, 3), (3456, 12, 4)]:
    v = Fraction(si * 100, r * t)
    put(f"The simple interest at {r}% per annum for {t} years is Rs {si}. Find the principal.",
        f"বছৰি {r}% হাৰে {t} বছৰৰ সৰল সুত {si} টকা। মূলধন নিৰ্ণয় কৰা।",
        v, ("si_principal", [si, r, t]),
        f"P = SI x 100 / (R x T) = {si} x 100 / ({r} x {t}) = Rs {num_str(v)}.",
        f"P = SI x 100 / (R x T) = {si} x 100 / ({r} x {t}) = {num_str(v)} টকা।", money=True)

# 6. Time to double at simple interest
for r in [6, 8, 11, 14, 18, 22]:
    v = Fraction(100) / Fraction(str(r))
    put(f"At what time will a sum double itself at {r}% per annum simple interest?",
        f"বছৰি {r}% সৰল সুত হাৰে কিমান বছৰত এটা ধন দুগুণ হ'ব?",
        v, ("si_double", [r]),
        f"For doubling, SI = P, so T = 100 / R = 100 / {r} = {num_str(v)} years.",
        f"দুগুণ হ'বলৈ SI = P, সেয়ে T = 100 / R = 100 / {r} = {num_str(v)} বছৰ।")

# 7. Time to triple at simple interest
for r in [6, 8, 11, 14, 18, 22]:
    v = Fraction(200) / Fraction(str(r))
    put(f"At what time will a sum triple itself at {r}% per annum simple interest?",
        f"বছৰি {r}% সৰল সুত হাৰে কিমান বছৰত এটা ধন তিনিগুণ হ'ব?",
        v, ("si_triple", [r]),
        f"For tripling, SI = 2P, so T = 200 / R = 200 / {r} = {num_str(v)} years.",
        f"তিনিগুণ হ'বলৈ SI = 2P, সেয়ে T = 200 / R = 200 / {r} = {num_str(v)} বছৰ।")

# 8. CI - SI for 2 years
for p, r in [(6400, 9), (7800, 7), (9600, 11), (12500, 8), (8400, 13), (7200, 12)]:
    v = Fraction(p * r * r, 10000)
    put(f"Find the difference between compound interest and simple interest on Rs {p} at {r}% per annum for 2 years.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে 2 বছৰৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য নিৰ্ণয় কৰা।",
        v, ("si_ci_diff2", [p, r]),
        f"Difference = P(R/100)² = {p} x ({r}/100)² = Rs {num_str(v)}.",
        f"পাৰ্থক্য = P(R/100)² = {p} x ({r}/100)² = {num_str(v)} টকা।", money=True)

# 9. CI - SI for 3 years
for p, r in [(9600, 9), (7800, 7), (12500, 11), (6400, 8), (8400, 13), (7200, 12)]:
    rate = Fraction(r, 100)
    v = Fraction(p) * (3 * rate * rate + rate * rate * rate)
    put(f"Find the difference between compound interest and simple interest on Rs {p} at {r}% per annum for 3 years.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে 3 বছৰৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য নিৰ্ণয় কৰা।",
        v, ("si_ci_diff3", [p, r]),
        f"Difference = P[3(R/100)² + (R/100)³] = Rs {num_str(v)}.",
        f"পাৰ্থক্য = P[3(R/100)² + (R/100)³] = {num_str(v)} টকা।", money=True)

# 10. Compound amount
for p, r, t in [(6400, 9, 2), (7800, 7, 2), (9600, 11, 3), (12500, 8, 2), (8400, 13, 2), (7200, 12, 2)]:
    v = Fraction(p) * (1 + Fraction(r, 100)) ** t
    put(f"Find the compound amount on Rs {p} at {r}% per annum for {t} years, compounded annually.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে {t} বছৰৰ চক্ৰবৃদ্ধি মুঠ ধন নিৰ্ণয় কৰা (বছৰি চক্ৰবৃদ্ধি)।",
        v, ("ci_amount", [p, r, t]),
        f"Amount = P(1 + R/100)^T = {p}(1 + {r}/100)^{t} = Rs {num_str(v)}.",
        f"মুঠ = P(1 + R/100)^T = {p}(1 + {r}/100)^{t} = {num_str(v)} টকা।", money=True)

# 11. Compound interest
for p, r, t in [(6400, 9, 2), (7800, 7, 2), (9600, 11, 3), (12500, 8, 2), (8400, 13, 2), (7200, 12, 2)]:
    amount = Fraction(p) * (1 + Fraction(r, 100)) ** t
    v = amount - p
    put(f"Find the compound interest on Rs {p} at {r}% per annum for {t} years, compounded annually.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে {t} বছৰৰ চক্ৰবৃদ্ধি সুত নিৰ্ণয় কৰা (বছৰি চক্ৰবৃদ্ধি)।",
        v, ("ci_interest", [p, r, t]),
        f"Amount = {num_str(amount)}; CI = {num_str(amount)} - {p} = Rs {num_str(v)}.",
        f"মুঠ = {num_str(amount)}; চক্ৰবৃদ্ধি সুত = {num_str(amount)} - {p} = {num_str(v)} টকা।", money=True)

# 12. Half-yearly compounding
for p, r, t in [(6400, 9, 2), (7800, 7, 2), (9600, 11, 2), (12500, 8, 2), (8400, 13, 2), (7200, 12, 2)]:
    v = Fraction(p) * (1 + Fraction(r, 200)) ** (2 * t)
    put(f"Find the amount on Rs {p} at {r}% per annum for {t} years, compounded half-yearly.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে {t} বছৰৰ মুঠ ধন নিৰ্ণয় কৰা (ষষ্ঠমাহীয়ে চক্ৰবৃদ্ধি)।",
        v, ("ci_half", [p, r, t]),
        f"Amount = P(1 + R/200)^(2T) = {p}(1 + {r}/200)^{2*t} = Rs {num_str(v)}.",
        f"মুঠ = P(1 + R/200)^(2T) = {p}(1 + {r}/200)^{2*t} = {num_str(v)} টকা।", money=True)

# 13. Quarterly compounding
for p, r, t in [(6400, 8, 1), (7800, 12, 1), (9600, 16, 1), (12500, 20, 1), (8400, 24, 1), (7200, 28, 1)]:
    v = Fraction(p) * (1 + Fraction(r, 400)) ** (4 * t)
    put(f"Find the amount on Rs {p} at {r}% per annum for {t} year, compounded quarterly.",
        f"{p} টকাৰ ওপৰত বছৰি {r}% হাৰে {t} বছৰৰ মুঠ ধন নিৰ্ণয় কৰা (ত্ৰৈমাসিকে চক্ৰবৃদ্ধি)।",
        v, ("ci_quarter", [p, r, t]),
        f"Amount = P(1 + R/400)^(4T) = {p}(1 + {r}/400)^{4*t} = Rs {num_str(v)}.",
        f"মুঠ = P(1 + R/400)^(4T) = {p}(1 + {r}/400)^{4*t} = {num_str(v)} টকা।", money=True)

# 14. Rate from compound amount
for p, a, t in [(8000, 9680, 2), (10000, 13310, 3), (5000, 7200, 2), (12800, 20000, 2), (10000, 12544, 2), (6250, 7290, 2)]:
    v = (Fraction(a, p) ** Fraction(1, t) - 1) * 100
    put(f"A sum of Rs {p} becomes Rs {a} in {t} years at compound interest. Find the rate per annum.",
        f"{p} টকা {t} বছৰত চক্ৰবৃদ্ধি সুতত {a} টকা হয়। বছৰি হাৰ নিৰ্ণয় কৰা।",
        v, ("ci_rate", [p, a, t]),
        f"(1 + R/100)^{t} = {a}/{p}, so R = {pct_str(v)}.",
        f"(1 + R/100)^{t} = {a}/{p}, সেয়ে R = {pct_str(v)}।", pct=True)

# 15. Time from compound amount
for p, a, r in [(8000, 9680, 10), (10000, 13310, 10), (6250, 7290, 8), (5000, 7200, 20), (12800, 20000, 25), (10000, 12544, 12)]:
    v = Fraction(1)
    # solve (1+r/100)^t = a/p by repeated multiplication
    t = 0
    cur = Fraction(p)
    while cur < a and t < 20:
        cur *= (1 + Fraction(r, 100))
        t += 1
    assert cur == a, (p, a, r, cur)
    v = t
    put(f"A sum of Rs {p} becomes Rs {a} at {r}% per annum compound interest. Find the time.",
        f"{p} টকা বছৰি {r}% চক্ৰবৃদ্ধি সুতত {a} টকা হয়। সময় নিৰ্ণয় কৰা।",
        v, ("ci_time", [p, a, r]),
        f"(1 + {r}/100)^T = {a}/{p}, so T = {t} years.",
        f"(1 + {r}/100)^T = {a}/{p}, সেয়ে T = {t} বছৰ।")

# 16. Principal from compound amount
for a, r, t in [(9680, 10, 2), (13310, 10, 3), (7290, 8, 2), (7200, 20, 2), (20000, 25, 2), (12544, 12, 2)]:
    v = Fraction(a) / (1 + Fraction(r, 100)) ** t
    put(f"The compound amount after {t} years at {r}% per annum is Rs {a}. Find the principal.",
        f"বছৰি {r}% হাৰে {t} বছৰৰ পিছত চক্ৰবৃদ্ধি মুঠ ধন {a} টকা। মূলধন নিৰ্ণয় কৰা।",
        v, ("ci_principal", [a, r, t]),
        f"P = A / (1 + R/100)^T = {a} / (1 + {r}/100)^{t} = Rs {num_str(v)}.",
        f"P = A / (1 + R/100)^T = {a} / (1 + {r}/100)^{t} = {num_str(v)} টকা।", money=True)

# 17. Depreciation
for p, r, t in [(12000, 11, 2), (20000, 9, 2), (50000, 15, 2), (8000, 20, 2), (12000, 13, 3), (16000, 25, 2)]:
    v = Fraction(p) * (1 - Fraction(r, 100)) ** t
    put(f"A machine worth Rs {p} depreciates at {r}% per annum. Find its value after {t} years.",
        f"{p} টকা মূল্যৰ এটা যন্ত্ৰ বছৰি {r}% হাৰে অৱমূল্যন হয়। {t} বছৰৰ পিছত ইয়াৰ মূল্য নিৰ্ণয় কৰা।",
        v, ("ci_depreciate", [p, r, t]),
        f"Value = P(1 - R/100)^T = {p}(1 - {r}/100)^{t} = Rs {num_str(v)}.",
        f"মূল্য = P(1 - R/100)^T = {p}(1 - {r}/100)^{t} = {num_str(v)} টকা।", money=True)

# 18. Ratio of SI to CI for 2 years
for r in [8, 12, 18, 24, 32, 40]:
    correct = f"200:{200 + r}"
    add(rows, f"The simple interest and compound interest on a sum for 2 years at {r}% per annum are in which ratio?",
        f"এটা ধনৰ ওপৰত বছৰি {r}% হাৰে 2 বছৰৰ সৰল সুত আৰু চক্ৰবৃদ্ধি সুতৰ অনুপাত কিমান?",
        correct, ["200:%d" % (200 - r), "%d:200" % (200 + r), "100:%d" % (100 + r)],
        f"SI : CI = 200 : (200 + R) = 200 : {200+r}.",
        f"সৰল সুত : চক্ৰবৃদ্ধি সুত = 200 : (200 + R) = 200 : {200+r}।",
        ("si_ci_ratio", [r]))

# 19. Two different rates
for p, r1, r2 in [(10000, 9, 11), (8000, 11, 13), (5000, 12, 15), (12000, 8, 10), (6000, 15, 12), (4000, 13, 17)]:
    v = Fraction(p) * (1 + Fraction(r1, 100)) * (1 + Fraction(r2, 100))
    put(f"Find the amount on Rs {p} at {r1}% for the first year and {r2}% for the second year, compounded annually.",
        f"{p} টকাৰ ওপৰত প্ৰথম বছৰ {r1}% আৰু দ্বিতীয় বছৰ {r2}% হাৰে বছৰি চক্ৰবৃদ্ধি কৰিলে মুঠ ধন নিৰ্ণয় কৰা।",
        v, ("ci_two_rates", [p, r1, r2]),
        f"Amount = {p}(1 + {r1}/100)(1 + {r2}/100) = Rs {num_str(v)}.",
        f"মুঠ = {p}(1 + {r1}/100)(1 + {r2}/100) = {num_str(v)} টকা।", money=True)

# 20. Population growth at compound rate
for p, r, t in [(12500, 9, 2), (18000, 7, 3), (24000, 11, 2), (32000, 8, 2), (45000, 13, 2), (56000, 12, 2)]:
    v = Fraction(p) * (1 + Fraction(r, 100)) ** t
    put(f"The population of a town is {p}. It grows at {r}% per annum. Find the population after {t} years.",
        f"এখন নগৰৰ জনসংখ্যা {p}। বছৰি {r}% হাৰে বৃদ্ধি হয়। {t} বছৰৰ পিছত জনসংখ্যা নিৰ্ণয় কৰা।",
        v, ("ci_growth", [p, r, t]),
        f"Population = {p}(1 + {r}/100)^{t} = {num_str(v)}.",
        f"জনসংখ্যা = {p}(1 + {r}/100)^{t} = {num_str(v)}।")

write_bank("simple-compound-interest", rows)
