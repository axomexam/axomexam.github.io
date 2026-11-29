#!/usr/bin/env python3
"""HCF & LCM: 120 hard bilingual questions for Assam Police Combo."""

import math
import sys
from fractions import Fraction

sys.path.insert(0, "tools")
from combo_bank import add, write_bank, as_num as A, frac

G = math.gcd
L = math.lcm
rows = []


def prime_factors(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# 1. LCM of two numbers ------------------------------------------------------
for a, b in [(24, 36), (18, 45), (32, 48), (28, 42), (36, 60), (54, 72), (45, 75), (64, 96)]:
    v = L(a, b)
    add(rows, f"Find the LCM of {a} and {b}.",
        f"{A(a)} আৰু {A(b)} ৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        v, [a * b, v // 2, v + G(a, b), v - G(a, b)],
        f"LCM({a}, {b}) = {v}. Prime forms give the highest power of every prime.",
        f"ল.সা.গু.({A(a)}, {A(b)}) = {A(v)}। প্ৰতিটো মৌলিকৰ সৰ্বোচ্চ ঘাত লোৱা হয়।",
        ("lcm", [a, b]))

# 2. HCF of two numbers ------------------------------------------------------
for a, b in [(88, 132), (96, 144), (108, 180), (135, 225), (168, 252), (150, 225)]:
    v = G(a, b)
    add(rows, f"Find the HCF of {a} and {b}.",
        f"{A(a)} আৰু {A(b)} ৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        v, [v * 2, v * 3, v + 1, min(a, b) // v],
        f"HCF({a}, {b}) = {v}. It is the product of the common prime factors.",
        f"গ.সা.গু.({A(a)}, {A(b)}) = {A(v)}। ই সাধাৰণ মৌলিক উৎপাদকসমূহৰ গুণফল।",
        ("hcf", [a, b]))

# 3. LCM of three numbers ----------------------------------------------------
for a, b, c in [(12, 18, 27), (16, 24, 36), (20, 30, 45), (24, 40, 60), (15, 25, 35), (28, 42, 63)]:
    v = L(a, b, c)
    add(rows, f"Find the LCM of {a}, {b} and {c}.",
        f"{A(a)}, {A(b)} আৰু {A(c)} ৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        v, [v * 2, v // 2, a * b * c // G(G(a, b), c), v + 6],
        f"LCM({a}, {b}, {c}) = {v}.",
        f"ল.সা.গু.({A(a)}, {A(b)}, {A(c)}) = {A(v)}।",
        ("lcm", [a, b, c]))

# 4. HCF of three numbers ----------------------------------------------------
for a, b, c in [(72, 108, 180), (90, 150, 225), (144, 180, 240), (105, 140, 175), (126, 168, 210)]:
    v = G(G(a, b), c)
    add(rows, f"Find the HCF of {a}, {b} and {c}.",
        f"{A(a)}, {A(b)} আৰু {A(c)} ৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        v, [v * 2, v * 3, v + 2, L(a, b, c) // v],
        f"HCF({a}, {b}, {c}) = {v}.",
        f"গ.সা.গু.({A(a)}, {A(b)}, {A(c)}) = {A(v)}।",
        ("hcf", [a, b, c]))

# 5. Product relation: other number -----------------------------------------
for H_, L_, a in [(8, 240, 16), (12, 432, 24), (15, 900, 60), (18, 1080, 36),
                  (20, 1260, 45), (25, 1500, 75), (14, 840, 42)]:
    b = H_ * L_ // a
    add(rows, f"The HCF of two numbers is {H_} and their LCM is {L_}. If one number is {a}, what is the other number?",
        f"দুটা সংখ্যাৰ গ.সা.গু. {A(H_)} আৰু ল.সা.গু. {A(L_)}। এটা সংখ্যা {A(a)} হ'লে আনটো সংখ্যা কিমান?",
        b, [H_ * L_, L_ // H_, b + H_, b - H_],
        f"First number x second number = HCF x LCM, so the other number = {H_} x {L_} / {a} = {b}.",
        f"প্ৰথম সংখ্যা x দ্বিতীয় সংখ্যা = গ.সা.গু. x ল.সা.গু., সেয়ে আনটো = {A(H_)} x {A(L_)} / {A(a)} = {A(b)}।",
        ("other", [H_, L_, a]))

# 6. Numbers in a ratio given HCF and LCM ------------------------------------
for r1, r2, H_ in [(2, 3, 12), (3, 5, 10), (4, 5, 9), (5, 7, 6), (5, 7, 12), (7, 9, 4)]:
    a, b = r1 * H_, r2 * H_
    lcm_ = L(a, b)
    add(rows, f"Two numbers are in the ratio {r1}:{r2} and their HCF is {H_}. What is their LCM?",
        f"দুটা সংখ্যা {A(r1)}:{A(r2)} অনুপাতত আছে আৰু সিহঁতৰ গ.সা.গু. {A(H_)}। সিহঁতৰ ল.সা.গু. কিমান?",
        lcm_, [lcm_ * 2, a * b, lcm_ // H_, lcm_ + H_],
        f"The numbers are {a} and {b}; LCM({a}, {b}) = {lcm_}.",
        f"সংখ্যা দুটা {A(a)} আৰু {A(b)}; ল.সা.গু.({A(a)}, {A(b)}) = {A(lcm_)}।",
        ("lcm", [a, b]))

# 7. HCF of fractions --------------------------------------------------------
for fr in [((2, 3), (4, 9)), ((5, 6), (10, 21)), ((8, 15), (12, 25)),
           ((9, 14), (15, 28)), ((7, 12), (21, 32)), ((6, 7), (9, 14))]:
    (n1, d1), (n2, d2) = fr
    v = frac(G(n1, n2), L(d1, d2))
    ratio = f"{G(n1, n2)}/{L(d1, d2)}"
    detail = f"= {v}" if ratio == v else f"= {ratio} = {v}"
    add(rows, f"Find the HCF of the fractions {n1}/{d1} and {n2}/{d2}.",
        f"{A(n1)}/{A(d1)} আৰু {A(n2)}/{A(d2)} ভগ্নাংশৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        v, [frac(L(n1, n2), G(d1, d2)), frac(G(n1, n2) * 2, L(d1, d2)), frac(G(n1, n2), G(d1, d2)), "1/2"],
        f"HCF of fractions = HCF(numerators) / LCM(denominators) {detail}.",
        f"ভগ্নাংশৰ গ.সা.গু. = লবসমূহৰ গ.সা.গু. / হৰসমূহৰ ল.সা.গু. = {A(G(n1, n2))}/{A(L(d1, d2))} = {v}।",
        ("hcf_frac", [[n1, d1], [n2, d2]]))

# 8. LCM of fractions --------------------------------------------------------
for fr in [((3, 8), (5, 12)), ((3, 5), (5, 8)), ((4, 9), (6, 15)),
           ((5, 12), (7, 18)), ((8, 21), (10, 27)), ((9, 16), (15, 24))]:
    (n1, d1), (n2, d2) = fr
    v = frac(L(n1, n2), G(d1, d2))
    ratio = f"{L(n1, n2)}/{G(d1, d2)}"
    detail = f"= {v}" if ratio == v else f"= {ratio} = {v}"
    add(rows, f"What is the least common multiple of the fractions {n1}/{d1} and {n2}/{d2}?",
        f"{A(n1)}/{A(d1)} আৰু {A(n2)}/{A(d2)} ভগ্নাংশৰ লঘিষ্ঠ সাধাৰণ গুণিতক কিমান?",
        v, [frac(G(n1, n2), L(d1, d2)), frac(L(n1, n2) * 2, G(d1, d2)), frac(L(n1, n2), L(d1, d2)), "1"],
        f"LCM of fractions = LCM(numerators) / HCF(denominators) {detail}.",
        f"ভগ্নাংশৰ ল.সা.গু. = লবসমূহৰ ল.সা.গু. / হৰসমূহৰ গ.সা.গু. = {A(L(n1, n2))}/{A(G(d1, d2))} = {v}।",
        ("lcm_frac", [[n1, d1], [n2, d2]]))

# 9. Least number leaving the same remainder ---------------------------------
for a, b, c, r in [(12, 18, 24, 5), (15, 20, 30, 7), (16, 24, 36, 9),
                   (10, 15, 25, 3), (21, 28, 35, 11), (18, 27, 45, 8)]:
    v = L(a, b, c) + r
    add(rows, f"Find the least number which when divided by {a}, {b} and {c} leaves the same remainder {r} in each case.",
        f"আটাইতকৈ সৰু সংখ্যা নিৰ্ণয় কৰা যিটো {A(a)}, {A(b)} আৰু {A(c)} ৰে ভাগ কৰিলে প্ৰতিটোতে একে ভাগশেষ {A(r)} থাকে।",
        v, [L(a, b, c) - r, L(a, b, c), v + 1, v + r],
        f"Required number = LCM({a}, {b}, {c}) + {r} = {L(a, b, c)} + {r} = {v}.",
        f"প্ৰয়োজনীয় সংখ্যা = ল.সা.গু.({A(a)}, {A(b)}, {A(c)}) + {A(r)} = {A(L(a, b, c))} + {A(r)} = {A(v)}।",
        ("remainder_same", [a, b, c, r]))

# 10. Greatest number leaving the same remainder -----------------------------
# Built as a = d*x + r with d > r and gcd(x, y, z) = 1, so the stated remainder
# is genuinely possible and the HCF comes out to d.
for a, b, c, r in [(76, 116, 136, 6), (80, 116, 164, 8), (77, 113, 140, 5),
                   (99, 129, 174, 9), (74, 116, 172, 4)]:
    v = G(G(a - r, b - r), c - r)
    add(rows, f"Find the greatest number that divides {a}, {b} and {c}, leaving the same remainder {r} in each case.",
        f"আটাইতকৈ ডাঙৰ সংখ্যা নিৰ্ণয় কৰা যিটো {A(a)}, {A(b)} আৰু {A(c)} ক ভাগ কৰিলে প্ৰতিটোতে একে ভাগশেষ {A(r)} থাকে।",
        v, [v * 2, v * 3, v + 1, r],
        f"Required number = HCF({a}-{r}, {b}-{r}, {c}-{r}) = HCF({a-r}, {b-r}, {c-r}) = {v}.",
        f"প্ৰয়োজনীয় সংখ্যা = গ.সা.গু.({A(a-r)}, {A(b-r)}, {A(c-r)}) = {A(v)}।",
        ("greatest_remainder", [a, b, c, r]))

# 11. Least number leaving different remainders (equal deficit) --------------
for a, b, c, d in [(16, 24, 36, 5), (12, 20, 30, 7), (15, 25, 40, 4),
                   (18, 30, 45, 8), (21, 35, 56, 11), (24, 40, 60, 9)]:
    v = L(a, b, c) - d
    r1, r2, r3 = a - d, b - d, c - d
    add(rows, f"Find the least number which when divided by {a}, {b} and {c} leaves remainders {r1}, {r2} and {r3} respectively.",
        f"আটাইতকৈ সৰু সংখ্যা নিৰ্ণয় কৰা যিটো {A(a)}, {A(b)} আৰু {A(c)} ৰে ভাগ কৰিলে ক্ৰমে {A(r1)}, {A(r2)} আৰু {A(r3)} ভাগশেষ থাকে।",
        v, [L(a, b, c) + d, L(a, b, c), v + 1, v - 1],
        f"Here {a}-{r1} = {b}-{r2} = {c}-{r3} = {d}, so the number is LCM({a}, {b}, {c}) - {d} = {L(a,b,c)} - {d} = {v}.",
        f"ইয়াত {A(a)}-{A(r1)} = {A(b)}-{A(r2)} = {A(c)}-{A(r3)} = {A(d)}, সেয়ে সংখ্যাটো = ল.সা.গু. - {A(d)} = {A(v)}।",
        ("least_deficit", [a, b, c, d]))

# 12. Greatest number dividing exactly ---------------------------------------
for a, b, c in [(78, 117, 156), (88, 132, 220), (98, 147, 196), (110, 165, 275), (126, 168, 210)]:
    v = G(G(a, b), c)
    add(rows, f"What is the largest number that divides {a}, {b} and {c} with no remainder?",
        f"আটাইতকৈ ডাঙৰ কোনটো সংখ্যাই {A(a)}, {A(b)} আৰু {A(c)} ক ভাগশেষ নোহোৱাকৈ ভাগ কৰে?",
        v, [v * 2, v * 3, v + 1, v - 1],
        f"Required number = HCF({a}, {b}, {c}) = {v}.",
        f"প্ৰয়োজনীয় সংখ্যা = গ.সা.গু.({A(a)}, {A(b)}, {A(c)}) = {A(v)}।",
        ("hcf", [a, b, c]))

# 13. Bells / buses LCM ------------------------------------------------------
def fmt_time(start_h, minutes):
    total = start_h * 60 + minutes
    h, m = divmod(total, 60)
    return f"{h}:{m:02d} a.m."


for a, b, c in [(8, 12, 18), (10, 15, 20), (12, 16, 24), (9, 15, 25), (14, 21, 35), (20, 24, 30)]:
    v = L(a, b, c)
    add(rows, f"Three bells ring at intervals of {a}, {b} and {c} minutes. If they ring together at 9:00 a.m., at what time will they next ring together?",
        f"তিনিটা ঘণ্টাই {A(a)}, {A(b)} আৰু {A(c)} মিনিটৰ বিৰতিৰে বাজে। যদি ৯:০০ বজাত একেলগে বাজে, তেন্তে পুনৰ কেতিয়া একেলগে বাজিব?",
        fmt_time(9, v),
        [fmt_time(9, v + a), fmt_time(9, v + b), fmt_time(9, v + c), fmt_time(9, v - a)],
        f"They meet after LCM({a}, {b}, {c}) = {v} minutes, i.e. {v // 60} h {v % 60} min later; the next time is {fmt_time(9, v)}.",
        f"তেওঁলোক ল.সা.গু.({A(a)}, {A(b)}, {A(c)}) = {A(v)} মিনিটৰ পিছত একেলগে বাজিব, অৰ্থাৎ {A(v // 60)} ঘণ্টা {A(v % 60)} মিনিটৰ পিছত; পৰৱৰ্তী সময় {A(fmt_time(9, v))}।",
        ("time_after", [a, b, c, 9]))

# 14. Ribbons / tiles HCF word problem --------------------------------------
for a, b, c in [(42, 56, 70), (36, 60, 84), (45, 75, 105), (48, 64, 96), (54, 72, 90), (60, 90, 150)]:
    v = G(G(a, b), c)
    add(rows, f"Three ribbons of length {a} cm, {b} cm and {c} cm are cut into equal pieces of the greatest possible length. What is the length of each piece?",
        f"{A(a)} ছে.মি., {A(b)} ছে.মি. আৰু {A(c)} ছে.মি. দীঘল তিনিখন ৰিবনক সৰ্বাধিক দীঘল সমান টুকুৰাত কাটিব লাগে। প্ৰতিটো টুকুৰাৰ দীঘ কিমান?",
        f"{v} cm", [f"{v * 2} cm", f"{v + 2} cm", f"{L(a,b,c)} cm", f"{v - 2} cm"],
        f"The greatest equal length is HCF({a}, {b}, {c}) = {v} cm.",
        f"সৰ্বাধিক সমান দীঘ = গ.সা.গু.({A(a)}, {A(b)}, {A(c)}) = {A(v)} cm।",
        ("hcf", [a, b, c]))

# 15. Least perfect square divisible by two numbers --------------------------
def least_square_divisible(a, b):
    l = L(a, b)
    f = prime_factors(l)
    out = l
    for p, e in f.items():
        if e % 2:
            out *= p
    return out

for a, b in [(8, 12), (18, 24), (20, 45), (28, 63), (50, 75)]:
    v = least_square_divisible(a, b)
    add(rows, f"Find the least perfect square that is exactly divisible by both {a} and {b}.",
        f"আটাইতকৈ সৰু পূৰ্ণবৰ্গ নিৰ্ণয় কৰা যিটো {A(a)} আৰু {A(b)} দুয়োটাই সম্পূৰ্ণৰূপে ভাগ কৰে।",
        v, [L(a, b), v * 4, L(a, b) * 2, v + L(a, b)],
        f"LCM({a}, {b}) = {L(a,b)}; multiply by the missing primes so every exponent becomes even, giving {v}.",
        f"ল.সা.গু.({A(a)}, {A(b)}) = {A(L(a,b))}; প্ৰতিটো ঘাত যুগ্ম কৰিবলৈ বাকী থকা মৌলিকৰে গুণিলে {A(v)} পোৱা যায়।",
        ("least_square", [a, b]))

# 16. Least number to add to make divisible ----------------------------------
for n, a, b in [(1000, 12, 18), (2000, 15, 20), (1500, 16, 24), (2500, 18, 27), (3200, 21, 28)]:
    l = L(a, b)
    v = (l - n % l) % l
    if v == 0:
        v = l
    add(rows, f"What is the least number that must be added to {n} so that the sum is exactly divisible by both {a} and {b}?",
        f"{A(n)} ৰ লগত আটাইতকৈ সৰু কোনটো সংখ্যা যোগ কৰিলে যোগফল {A(a)} আৰু {A(b)} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য হ'ব?",
        v, [n % l, l - (n % l) + l, v + 1, v + a],
        f"LCM({a}, {b}) = {l}; {n} divided by {l} leaves {n % l}, so add {l} - {n % l} = {v}.",
        f"ল.সা.গু.({A(a)}, {A(b)}) = {A(l)}; {A(n)} ক {A(l)} ৰে ভাগ কৰিলে {A(n % l)} ভাগশেষ থাকে, সেয়ে {A(v)} যোগ কৰিব লাগে।",
        ("add_divisible", [n, a, b]))

# 17. Least number to subtract to make divisible -----------------------------
for n, a, b in [(1000, 24, 36), (2500, 18, 45), (3200, 28, 42), (4500, 32, 48), (5600, 36, 54)]:
    l = L(a, b)
    v = n % l
    add(rows, f"What is the least number that must be subtracted from {n} so that the result is exactly divisible by both {a} and {b}?",
        f"{A(n)} ৰ পৰা আটাইতকৈ সৰু কোনটো সংখ্যা বিয়োগ কৰিলে ফলাফল {A(a)} আৰু {A(b)} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য হ'ব?",
        v, [l - v, v + 1, v + a, l],
        f"LCM({a}, {b}) = {l}; the remainder when {n} is divided by {l} is {v}, so subtract {v}.",
        f"ল.সা.গু.({A(a)}, {A(b)}) = {A(l)}; {A(n)} ক {A(l)} ৰে ভাগ কৰিলে ভাগশেষ {A(v)}, সেয়ে {A(v)} বিয়োগ কৰিব লাগে।",
        ("sub_divisible", [n, a, b]))

# 18. LCM and HCF of decimals ------------------------------------------------
for xs, kind in [([0.6, 0.9, 1.2], "lcm"), ([0.12, 0.18, 0.24], "lcm"),
                 ([0.8, 1.2, 2.0], "hcf"), ([0.15, 0.25, 0.35], "hcf")]:
    scale = 10 ** max(len(str(x).split(".")[1]) if "." in str(x) else 0 for x in xs)
    ints = [round(x * scale) for x in xs]
    val = (L(*ints) if kind == "lcm" else G(G(ints[0], ints[1]), ints[2])) / scale
    disp = f"{val:g}"
    add(rows, f"Find the {'LCM' if kind == 'lcm' else 'HCF'} of the decimals {', '.join(f'{x:g}' for x in xs)}.",
        f"দশমিক সংখ্যা {', '.join(A(f'{x:g}') for x in xs)} ৰ {'ল.সা.গু.' if kind == 'lcm' else 'গ.সা.গু.'} নিৰ্ণয় কৰা।",
        disp, [f"{val*2:g}", f"{val/2:g}", f"{val+1:g}", f"{val*10:g}"],
        f"Remove the decimals ({', '.join(str(i) for i in ints)}), take the {'LCM' if kind == 'lcm' else 'HCF'} = {L(*ints) if kind == 'lcm' else G(G(ints[0], ints[1]), ints[2])}, then divide by {scale}; the answer is {disp}.",
        f"দশমিক আঁতৰাই ({', '.join(A(i) for i in ints)}) {'ল.সা.গু.' if kind == 'lcm' else 'গ.সা.গু.'} লোৱা হয়, তাৰ পিছত {A(scale)} ৰে হৰণ কৰিলে {A(disp)} হয়।",
        ("dec_lcm" if kind == "lcm" else "dec_hcf", [ints, scale]))

# 19. Number of pairs with given HCF and LCM --------------------------------
for H_, L_ in [(6, 120), (10, 900), (12, 1440), (15, 450)]:
    m = L_ // H_
    k = len(prime_factors(m))
    v = 2 ** (k - 1) if k else 1
    add(rows, f"How many pairs of positive integers have HCF {H_} and LCM {L_}?",
        f"কিমান যোৰ ধনাত্মক পূৰ্ণসংখ্যাৰ গ.সা.গু. {A(H_)} আৰু ল.সা.গু. {A(L_)}?",
        v, [v + 1, v + 2, v * 2, k, 1, 3],
        f"L/H = {m} has {k} distinct prime factors, so the number of pairs is 2^({k}-1) = {v}.",
        f"ল.সা.গু./গ.সা.গু. = {A(m)} ৰ {A(k)} টা পৃথক মৌলিক উৎপাদক আছে, সেয়ে যোৰৰ সংখ্যা = 2^({A(k)}-1) = {A(v)}।",
        ("pair_count", [H_, L_]))

# 20. Euclid algorithm HCF of large numbers ----------------------------------
for a, b in [(1071, 462), (1288, 560), (4052, 12576), (867, 255)]:
    v = G(a, b)
    add(rows, f"Use Euclid's algorithm to find the HCF of {a} and {b}.",
        f"ইউক্লিডৰ পদ্ধতি ব্যৱহাৰ কৰি {A(a)} আৰু {A(b)} ৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        v, [v * 2, v + 1, v - 1, min(a, b) // v],
        f"Repeated division gives the last non-zero remainder {v}, so HCF({a}, {b}) = {v}.",
        f"পুনৰাবৃত্ত ভাগৰ শেষ অশূন্য ভাগশেষ {A(v)}, সেয়ে গ.সা.গু.({A(a)}, {A(b)}) = {A(v)}।",
        ("hcf", [a, b]))

# 21. LCM of co-prime numbers ------------------------------------------------
for a, b in [(8, 9), (14, 15), (21, 25), (27, 32)]:
    v = a * b
    add(rows, f"The numbers {a} and {b} are co-prime. What is their LCM?",
        f"{A(a)} আৰু {A(b)} সহ-মৌলিক সংখ্যা। সিহঁতৰ ল.সা.গু. কিমান?",
        v, [G(a, b), v // 3, v + a, a + b],
        f"Co-prime numbers share no factor, so LCM = {a} x {b} = {v}.",
        f"সহ-মৌলিক সংখ্যাৰ সাধাৰণ উৎপাদক নাই, সেয়ে ল.সা.গু. = {A(a)} x {A(b)} = {A(v)}।",
        ("lcm", [a, b]))

# 22. Greatest number dividing with different remainders ---------------------
for a, b, c, r1, r2, r3 in [(124, 162, 213, 4, 6, 9), (125, 173, 221, 5, 8, 11),
                            (115, 172, 229, 7, 10, 13), (73, 116, 148, 3, 6, 8),
                            (85, 137, 188, 5, 9, 12)]:
    v = G(G(a - r1, b - r2), c - r3)
    add(rows, f"Find the greatest number that divides {a}, {b} and {c} leaving remainders {r1}, {r2} and {r3} respectively.",
        f"আটাইতকৈ ডাঙৰ সংখ্যা নিৰ্ণয় কৰা যিটো {A(a)}, {A(b)} আৰু {A(c)} ক ভাগ কৰিলে ক্ৰমে {A(r1)}, {A(r2)} আৰু {A(r3)} ভাগশেষ থাকে।",
        v, [v * 2, v + 1, v - 1, G(G(a, b), c)],
        f"Required number = HCF({a}-{r1}, {b}-{r2}, {c}-{r3}) = HCF({a-r1}, {b-r2}, {c-r3}) = {v}.",
        f"প্ৰয়োজনীয় সংখ্যা = গ.সা.গু.({A(a-r1)}, {A(b-r2)}, {A(c-r3)}) = {A(v)}।",
        ("greatest_remainder_diff", [a, b, c, r1, r2, r3]))

# 23. Three-number HCF/LCM relation -----------------------------------------
for a, b, c in [(6, 8, 12), (9, 12, 15), (10, 15, 20), (14, 21, 28)]:
    v = L(a, b, c) // G(G(a, b), c)
    add(rows, f"For the numbers {a}, {b} and {c}, find (LCM / HCF).",
        f"{A(a)}, {A(b)} আৰু {A(c)} ৰ বাবে (ল.সা.গু. / গ.সা.গু.) নিৰ্ণয় কৰা।",
        v, [L(a, b, c) * G(G(a, b), c), v * 2, L(a, b, c), G(G(a, b), c)],
        f"LCM = {L(a,b,c)} and HCF = {G(G(a,b),c)}, so the quotient is {v}.",
        f"ল.সা.গু. = {A(L(a,b,c))} আৰু গ.সা.গু. = {A(G(G(a,b),c))}, সেয়ে ভাগফল {A(v)}।",
        ("lcm_hcf_quotient", [a, b, c]))

write_bank("hcf-lcm", rows)
