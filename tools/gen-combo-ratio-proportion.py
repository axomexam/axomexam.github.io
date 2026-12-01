#!/usr/bin/env python3
"""Ratio & Proportion bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd, isqrt
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, money=False, pct=False):
    if money:
        add(rows, en, as_, f"Rs {num_str(v)}", dists(v, prefix="Rs "), exp_en, exp_as, verify)
    elif pct:
        add(rows, en, as_, f"{num_str(v)}%", dists(v, suffix="%", pct=True), exp_en, exp_as, verify)
    else:
        add(rows, en, as_, num_str(v), dists(v), exp_en, exp_as, verify)


def rput(en, as_, ans, alts, verify, exp_en, exp_as):
    out = []
    for x in alts:
        if x != ans and x not in out:
            out.append(x)
    assert len(out) >= 3, (ans, alts)
    add(rows, en, as_, ans, out[:3], exp_en, exp_as, verify)


def ratio(a, b):
    g = gcd(a, b)
    return f"{a//g}:{b//g}"


def ratio3(a, b, c):
    g = gcd(gcd(a, b), c)
    return f"{a//g}:{b//g}:{c//g}"


# 1. Divide money in a ratio (sample family)
for N, a, b in [(8400, 7, 9), (12600, 11, 13), (16800, 13, 17), (21600, 17, 19), (25200, 19, 23), (36400, 23, 29)]:
    v = Fraction(N * b, a + b)
    put(f"Rs {N} is divided between A and B in the ratio {a} : {b}. How much does B get?",
        f"{N} টকা A আৰু B ৰ মাজত {a} : {b} অনুপাতত ভাগ কৰা হয়। B য়ে কিমান পায়?",
        v, ("ratio_share", [N, a, b]),
        f"Total parts = {a} + {b} = {a+b}; B's share = ({b} / {a+b}) x {N} = Rs {num_str(v)}.",
        f"মুঠ অংশ = {a} + {b} = {a+b}; B ৰ অংশ = ({b} / {a+b}) x {N} = {num_str(v)} টকা।", money=True)

# 2. Simplify a ratio
for a, b in [(396, 528), (495, 660), (546, 819), (637, 910), (728, 1092), (925, 1295)]:
    ans = ratio(a, b)
    rput(f"Express the ratio {a} : {b} in its simplest form.", f"{a} : {b} অনুপাতক সৰলতম ৰূপত প্ৰকাশ কৰা।",
         ans, [f"{b}:{a}", f"{a//gcd(a,b)+1}:{b//gcd(a,b)}", f"{a}:{b}"], ("ratio_simplify", [a, b]),
         f"HCF({a}, {b}) = {gcd(a,b)}; divide both terms: {a//gcd(a,b)} : {b//gcd(a,b)}.",
         f"গ.সা.গু.({a}, {b}) = {gcd(a,b)}; দুয়োটা পদক হৰণ কৰিলে {a//gcd(a,b)} : {b//gcd(a,b)}।")

# 3. Sum and ratio
for a, b, S in [(7, 9, 480), (11, 13, 720), (13, 17, 900), (17, 19, 1080), (19, 23, 1260), (23, 29, 1560)]:
    v = Fraction(S * a, a + b)
    put(f"Two numbers are in the ratio {a} : {b} and their sum is {S}. Find the smaller number.",
        f"দুটা সংখ্যা {a} : {b} অনুপাতত আছে আৰু সিহঁতৰ যোগফল {S}। সৰু সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("ratio_sum", [a, b, S]),
        f"Total parts = {a+b}; smaller = ({a} / {a+b}) x {S} = {num_str(v)}.",
        f"মুঠ অংশ = {a+b}; সৰু = ({a} / {a+b}) x {S} = {num_str(v)}।")

# 4. Difference and ratio
for a, b, D in [(7, 11, 120), (9, 13, 160), (11, 17, 180), (13, 19, 240), (17, 23, 300), (19, 29, 400)]:
    v = Fraction(D * b, b - a)
    put(f"Two numbers are in the ratio {a} : {b} and their difference is {D}. Find the larger number.",
        f"দুটা সংখ্যা {a} : {b} অনুপাতত আছে আৰু সিহঁতৰ পাৰ্থক্য {D}। ডাঙৰ সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("ratio_diff", [a, b, D]),
        f"Difference of parts = {b-a}; larger = ({b} / {b-a}) x {D} = {num_str(v)}.",
        f"অংশৰ পাৰ্থক্য = {b-a}; ডাঙৰ = ({b} / {b-a}) x {D} = {num_str(v)}।")

# 5. Three-part ratio and sum
for a, b, c, S in [(3, 5, 7, 900), (5, 7, 9, 1260), (7, 9, 11, 1620), (8, 11, 13, 1920), (9, 13, 17, 2340), (11, 15, 19, 2700)]:
    v = Fraction(S * b, a + b + c)
    put(f"Three numbers are in the ratio {a} : {b} : {c} and their sum is {S}. Find the middle number.",
        f"তিনিটা সংখ্যা {a} : {b} : {c} অনুপাতত আছে আৰু সিহঁতৰ যোগফল {S}। মাজৰ সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("ratio_three", [a, b, c, S]),
        f"Total parts = {a+b+c}; middle = ({b} / {a+b+c}) x {S} = {num_str(v)}.",
        f"মুঠ অংশ = {a+b+c}; মাজৰ = ({b} / {a+b+c}) x {S} = {num_str(v)}।")

# 6. Solve a proportion
for a, b, c in [(7, 9, 42), (11, 13, 55), (9, 14, 45), (13, 17, 65), (15, 19, 75), (17, 23, 85)]:
    v = Fraction(b * c, a)
    put(f"Find x if {a} : {b} = {c} : x.", f"{a} : {b} = {c} : x হ'লে x নিৰ্ণয় কৰা।",
        v, ("ratio_prop", [a, b, c]),
        f"{a}x = {b} x {c}, so x = {num_str(v)}.",
        f"{a}x = {b} x {c}, সেয়ে x = {num_str(v)}।")

# 7. Compound ratio
for a, b, c, d in [(3, 4, 7, 9), (5, 7, 9, 11), (7, 9, 11, 13), (8, 11, 13, 17), (9, 13, 15, 19), (11, 17, 19, 23)]:
    ans = ratio(a * c, b * d)
    rput(f"What single ratio is obtained by compounding {a} : {b} with {c} : {d}?", f"{a} : {b} ৰ সৈতে {c} : {d} যৌগ কৰিলে কোনটো অনুপাত পোৱা যায়?",
         ans, [ratio(a*d, b*c), ratio(a*c, b*d+1), ratio(b*d, a*c)], ("ratio_compound", [a, b, c, d]),
         f"Compound ratio = ({a} x {c}) : ({b} x {d}) = {a*c} : {b*d} = {ans}.",
         f"যৌগিক অনুপাত = ({a} x {c}) : ({b} x {d}) = {a*c} : {b*d} = {ans}।")

# 8. Inverse ratio
for a, b in [(13, 17), (17, 23), (19, 29), (23, 31), (29, 37), (31, 43)]:
    ans = f"{b}:{a}"
    rput(f"Find the inverse ratio of {a} : {b}.", f"{a} : {b} ৰ ব্যস্ত অনুপাত নিৰ্ণয় কৰা।",
         ans, [f"{a}:{b}", f"{a+b}:{b}", f"{b}:{a+b}"], ("ratio_inverse", [a, b]),
         f"Inverse ratio is {b} : {a}.", f"ব্যস্ত অনুপাত {b} : {a}।")

# 9. Add the same number to both terms
for a, b, c, d, x in [(3, 4, 4, 5, 40), (5, 7, 7, 9, 20), (4, 5, 6, 7, 60), (7, 9, 9, 11, 40), (8, 11, 10, 13, 60), (9, 13, 12, 17, 30)]:
    k = Fraction(x * (c - d), a * d - b * c)
    assert k.denominator == 1, (a, b, c, d, x, k)
    v = b * k
    put(f"Two numbers are in the ratio {a} : {b}. When {x} is added to each, the ratio becomes {c} : {d}. Find the larger original number.",
        f"দুটা সংখ্যা {a} : {b} অনুপাতত আছে। প্ৰতিটোত {x} যোগ কৰিলে অনুপাত {c} : {d} হয়। মূল ডাঙৰ সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("ratio_add", [a, b, c, d, x]),
        f"Let the numbers be {a}k and {b}k. Then ({a}k + {x})/({b}k + {x}) = {c}/{d}, giving k = {num_str(k)}; larger = {b} x {num_str(k)} = {num_str(v)}.",
        f"সংখ্যা দুটা {a}k আৰু {b}k ধৰা হওক। তেন্তে ({a}k + {x})/({b}k + {x}) = {c}/{d}, সেয়ে k = {num_str(k)}; ডাঙৰ = {b} x {num_str(k)} = {num_str(v)}।")

# 10. Ages in a ratio
for a, b, c, d, t in [(3, 4, 4, 5, 60), (5, 7, 7, 9, 40), (4, 5, 7, 8, 90), (7, 9, 9, 11, 60), (8, 11, 10, 13, 80), (9, 13, 12, 17, 30)]:
    k = Fraction(t * (c - d), a * d - b * c)
    assert k.denominator == 1, (a, b, c, d, t, k)
    v = b * k
    put(f"The present ages of A and B are in the ratio {a} : {b}. After {t} years the ratio will be {c} : {d}. Find B's present age.",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b} অনুপাতত আছে। {t} বছৰৰ পিছত অনুপাত {c} : {d} হ'ব। B ৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("ratio_age", [a, b, c, d, t]),
        f"Let ages be {a}k and {b}k. Then ({a}k + {t})/({b}k + {t}) = {c}/{d}, giving k = {num_str(k)}; B = {b} x {num_str(k)} = {num_str(v)}.",
        f"বয়স {a}k আৰু {b}k ধৰা হওক। তেন্তে ({a}k + {t})/({b}k + {t}) = {c}/{d}, সেয়ে k = {num_str(k)}; B = {b} x {num_str(k)} = {num_str(v)}।")

# 11. Incomes and equal savings
for a, b, c, d, S in [(5, 4, 3, 2, 20000), (7, 5, 4, 2, 30000), (8, 5, 7, 3, 22000), (10, 6, 8, 3, 36000), (11, 7, 9, 4, 38000), (14, 9, 11, 5, 29000)]:
    k = Fraction(S) / (a - Fraction(c * (a - b), c - d))
    assert k.denominator == 1, (a, b, c, d, S, k)
    v = a * k
    put(f"The incomes of A and B are in the ratio {a} : {b} and their expenditures are in the ratio {c} : {d}. If each saves Rs {S}, find A's income.",
        f"A আৰু B ৰ আয় {a} : {b} অনুপাতত আৰু ব্যয় {c} : {d} অনুপাতত আছে। প্ৰত্যেকে {S} টকা সাঁচে। A ৰ আয় নিৰ্ণয় কৰা।",
        v, ("ratio_income", [a, b, c, d, S]),
        f"Let incomes be {a}k and {b}k, expenditures {c}m and {d}m. Equal savings gives m = {c}... solving yields k = {num_str(k)}; A's income = {a} x {num_str(k)} = Rs {num_str(v)}.",
        f"আয় {a}k আৰু {b}k, ব্যয় {c}m আৰু {d}m ধৰা হওক। সমান সাঁচৰ পৰা k = {num_str(k)}; A ৰ আয় = {a} x {num_str(k)} = {num_str(v)} টকা।", money=True)

# 12. Wages ratio from time ratio
for a, b in [(13, 17), (17, 23), (19, 29), (23, 31), (29, 37), (31, 43)]:
    ans = ratio(b, a)
    rput(f"A can do a work in {a} days and B in {b} days. Find the ratio of their daily wages.",
         f"A য়ে {a} দিনত আৰু B য়ে {b} দিনত এটা কাম কৰিব পাৰে। সিহঁতৰ দৈনিক মজুৰিৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a+1), ratio(b+1, a)], ("ratio_work", [a, b]),
         f"Wages are inversely proportional to time: {b} : {a} = {ans}.",
         f"মজুৰি সময়ৰ ব্যস্তানুপাতিক: {b} : {a} = {ans}।")

# 13. Times ratio from speeds ratio
for a, b in [(7, 9), (9, 11), (11, 13), (13, 17), (17, 19), (19, 23)]:
    ans = ratio(b, a)
    rput(f"The speeds of two cars are in the ratio {a} : {b}. Find the ratio of the times they take for the same distance.",
         f"দুটা গাড়ীৰ গতি {a} : {b} অনুপাতত আছে। একে দূৰত্বৰ বাবে লগা সময়ৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a+1), ratio(b+1, a)], ("ratio_speed", [a, b]),
         f"Time is inversely proportional to speed: {b} : {a} = {ans}.",
         f"সময় গতিৰ ব্যস্তানুপাতিক: {b} : {a} = {ans}।")

# 14. Map scale
for n, d in [(250000, 12), (150000, 8), (400000, 7), (125000, 24), (80000, 45), (600000, 3)]:
    v = Fraction(d * n, 100000)
    put(f"A map has a scale of 1 : {n}. A distance of {d} cm on the map represents what actual distance in km?",
        f"এখন মেপৰ স্কেল 1 : {n}। মেপত {d} চেমি দূৰত্বই প্ৰকৃততে কিমান কিলোমিটাৰ বুজায়?",
        v, ("ratio_map", [n, d]),
        f"Actual = {d} x {n} cm = {d*n} cm = {num_str(v)} km.",
        f"প্ৰকৃত = {d} x {n} চেমি = {d*n} চেমি = {num_str(v)} কিলোমিটাৰ।")

# 15. Continued ratio
for p, q, r, s in [(3, 7, 5, 9), (5, 8, 7, 11), (7, 9, 4, 7), (8, 11, 9, 13), (9, 13, 11, 17), (11, 15, 7, 10)]:
    ans = ratio3(p * r, q * r, q * s)
    rput(f"If A : B = {p} : {q} and B : C = {r} : {s}, find A : B : C.", f"A : B = {p} : {q} আৰু B : C = {r} : {s} হ'লে A : B : C নিৰ্ণয় কৰা।",
         ans, [ratio3(p*r, q*r, q*s+1), ratio3(p*r, q*s, q*r), ratio3(q, r, s), ratio3(p, q, s)], ("ratio_continued", [p, q, r, s]),
         f"Make B common: A : B : C = {p*r} : {q*r} : {q*s} = {ans}.",
         f"B ক সাধাৰণ কৰিলে A : B : C = {p*r} : {q*r} : {q*s} = {ans}।")

# 16. Total from one share
for a, b, c, x in [(4, 5, 7, 900), (5, 7, 9, 1400), (7, 9, 11, 1800), (8, 11, 13, 2200), (9, 13, 17, 2600), (11, 15, 19, 3000)]:
    v = Fraction(x * (a + b + c), b)
    put(f"A sum is divided among A, B and C in the ratio {a} : {b} : {c}. If B gets Rs {x}, find the total sum.",
        f"এটা ধন A, B আৰু C ৰ মাজত {a} : {b} : {c} অনুপাতত ভাগ কৰা হয়। B য়ে {x} টকা পায়। মুঠ ধন নিৰ্ণয় কৰা।",
        v, ("ratio_dividend", [a, b, c, x]),
        f"B's {b} parts = Rs {x}, so one part = Rs {num_str(Fraction(x,b))}; total = {a+b+c} parts = Rs {num_str(v)}.",
        f"B ৰ {b} অংশ = {x} টকা, সেয়ে এভাগ = {num_str(Fraction(x,b))} টকা; মুঠ = {a+b+c} ভাগ = {num_str(v)} টকা।", money=True)

# 17. Third proportional
for a, b in [(16, 24), (25, 35), (36, 48), (49, 63), (64, 80), (81, 99)]:
    v = Fraction(b * b, a)
    put(f"Find the third proportional to {a} and {b}.", f"{a} আৰু {b} ৰ তৃতীয় সমানুপাতী নিৰ্ণয় কৰা।",
        v, ("ratio_third", [a, b]),
        f"{a} : {b} = {b} : x, so x = {b}² / {a} = {num_str(v)}.",
        f"{a} : {b} = {b} : x, সেয়ে x = {b}² / {a} = {num_str(v)}।")

# 18. Mean proportional
for a, b in [(36, 196), (49, 256), (64, 289), (81, 400), (100, 441), (121, 484)]:
    v = isqrt(a * b)
    assert v * v == a * b
    put(f"Find the mean proportional between {a} and {b}.", f"{a} আৰু {b} ৰ মধ্য সমানুপাতী নিৰ্ণয় কৰা।",
        v, ("ratio_mean", [a, b]),
        f"Mean proportional = √({a} x {b}) = √{a*b} = {v}.",
        f"মধ্য সমানুপাতী = √({a} x {b}) = √{a*b} = {v}।")

# 19. Duplicate / triplicate ratio
for a, b, p in [(6, 7, 2), (8, 13, 2), (5, 8, 2), (3, 10, 3), (4, 11, 2), (9, 11, 2)]:
    ans = f"{a**p}:{b**p}"
    name = "duplicate" if p == 2 else "triplicate"
    name_as = "দ্বিগুণ" if p == 2 else "ত্ৰিগুণ"
    rput(f"Find the {name} ratio of {a} : {b}.", f"{a} : {b} ৰ {name_as} অনুপাত নিৰ্ণয় কৰা।",
         ans, [f"{a**p}:{b**p+1}", f"{b**p}:{a**p}", f"{a}:{b**p}"], ("ratio_duplicate", [a, b, p]),
         f"{name.capitalize()} ratio = {a}^{p} : {b}^{p} = {ans}.",
         f"{name_as} অনুপাত = {a}^{p} : {b}^{p} = {ans}।")

# 20. Compare two ratios
for a, b, c, d in [(7, 9, 11, 14), (13, 17, 19, 25), (17, 23, 21, 29), (19, 27, 23, 33), (23, 31, 29, 39), (29, 41, 31, 44)]:
    ans = f"{a}:{b}" if a * d > b * c else f"{c}:{d}"
    other = f"{c}:{d}" if ans == f"{a}:{b}" else f"{a}:{b}"
    rput(f"Which ratio is greater, {a} : {b} or {c} : {d}?", f"কোনটো অনুপাত ডাঙৰ, {a} : {b} নে {c} : {d}?",
         ans, [other, "equal", "cannot be determined"], ("ratio_compare", [a, b, c, d]),
         f"Cross-multiply: {a} x {d} = {a*d} and {b} x {c} = {b*c}; the greater product belongs to {ans}.",
         f"ক্ৰছ-গুণ: {a} x {d} = {a*d} আৰু {b} x {c} = {b*c}; ডাঙৰ গুণফলৰ অনুপাত {ans}।")

write_bank("ratio-proportion", rows)
