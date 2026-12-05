#!/usr/bin/env python3
"""Square & Cube Roots: 120 hard bilingual questions for Assam Police Combo."""

import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

sys.path.insert(0, "tools")
from combo_bank import add, write_bank, as_num as A, frac

getcontext().prec = 30
rows = []


def dec_str(d):
    if isinstance(d, Fraction):
        d = Decimal(d.numerator) / Decimal(d.denominator)
    return format(Decimal(d).normalize(), "f")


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


def factor_str(n):
    return " x ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(prime_factors(n).items()))


def simplify_rad(n):
    a, b = 1, n
    for p, e in prime_factors(n).items():
        a *= p ** (e // 2)
        b //= p ** (2 * (e // 2))
    return a, b


# 1. Square root of a perfect square ----------------------------------------
for n in [38, 47, 56, 63, 74, 89]:
    v = n * n
    add(rows, f"Find the square root of {v}.",
        f"{A(v)} ৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        n, [n + 1, n - 1, n + 2, n - 3],
        f"{n} x {n} = {v}, so √{v} = {n}.",
        f"{A(n)} x {A(n)} = {A(v)}, সেয়ে √{A(v)} = {A(n)}।",
        ("sqrt_int", [n]))

# 2. Square root of a decimal ------------------------------------------------
for k in [14, 18, 9, 3, 24, 35]:
    val = Fraction(k, 100) ** 2
    v = dec_str(Fraction(k, 100))
    add(rows, f"Find the square root of {float(val):.4f}.",
        f"{A(float(val))} ৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        v, [dec_str(Fraction(k, 10)), dec_str(Fraction(k + 1, 100)), dec_str(Fraction(k, 1000)), dec_str(Fraction(k + 2, 100))],
        f"{v} x {v} = {float(val):.4f}, so the square root is {v}.",
        f"{A(v)} x {A(v)} = {A(float(val))}, সেয়ে বৰ্গমূল {A(v)}।",
        ("sqrt_dec", [k, 100]))

# 3. Square root of a fraction ----------------------------------------------
for n, d in [(7, 8), (11, 12), (13, 14), (15, 16), (19, 20), (21, 22)]:
    v = f"{n}/{d}"
    add(rows, f"Find the square root of the fraction {n*n}/{d*d}.",
        f"{A(n*n)}/{A(d*d)} ভগ্নাংশৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        v, [f"{n}/{d+1}", f"{n+1}/{d}", f"{n*n}/{d}", f"{d}/{n}"],
        f"√({n*n}/{d*d}) = {n}/{d}.",
        f"√({A(n*n)}/{A(d*d)}) = {A(n)}/{A(d)}।",
        ("sqrt_frac", [n, d]))

# 4. Cube root of a perfect cube --------------------------------------------
for n in [12, 15, 18, 21, 24, 27]:
    v = n ** 3
    add(rows, f"Find the cube root of {v}.",
        f"{A(v)} ৰ ঘনমূল নিৰ্ণয় কৰা।",
        n, [n + 1, n - 1, n + 2, n - 2],
        f"{n} x {n} x {n} = {v}, so ∛{v} = {n}.",
        f"{A(n)} x {A(n)} x {A(n)} = {A(v)}, সেয়ে ∛{A(v)} = {A(n)}।",
        ("cbrt_int", [n]))

# 5. Cube root of a decimal --------------------------------------------------
for k in [3, 4, 5, 6, 7, 8]:
    v = Fraction(k, 10) ** 3
    add(rows, f"Find the cube root of {dec_str(v)}.",
        f"{A(dec_str(v))} ৰ ঘনমূল নিৰ্ণয় কৰা।",
        dec_str(Fraction(k, 10)),
        [dec_str(Fraction(k, 100)), dec_str(Fraction(k + 1, 10)), dec_str(Fraction(k, 1)), dec_str(Fraction(k, 1000))],
        f"{dec_str(Fraction(k,10))} x {dec_str(Fraction(k,10))} x {dec_str(Fraction(k,10))} = {dec_str(v)}, so the cube root is {dec_str(Fraction(k,10))}.",
        f"{A(dec_str(Fraction(k,10)))} ৰ ঘন = {A(dec_str(v))}, সেয়ে ঘনমূল {A(dec_str(Fraction(k,10)))}।",
        ("cbrt_dec", [k, 10]))

# 6. Cube root of a fraction (including negatives) ---------------------------
for n, d in [(-2, 3), (-4, 5), (-3, 4), (5, 6), (-6, 7), (7, 8)]:
    v = f"{n}/{d}"
    add(rows, f"Find the cube root of the fraction {n**3}/{d**3}.",
        f"{A(n**3)}/{A(d**3)} ভগ্নাংশৰ ঘনমূল নিৰ্ণয় কৰা।",
        v, [f"{-n}/{d}", f"{n}/{d+1}", f"{n+1}/{d}", f"{abs(n)}/{abs(d)}"],
        f"∛({n**3}/{d**3}) = {n}/{d}.",
        f"∛({A(n**3)}/{A(d**3)}) = {v}।",
        ("cbrt_frac", [n, d]))

# 7. Least number multiplied to make a perfect square -----------------------
for n in [72, 108, 180, 252, 300, 396]:
    v = 1
    for p, e in prime_factors(n).items():
        if e % 2:
            v *= p
    add(rows, f"What is the least number by which {n} must be multiplied so that the product is a perfect square?",
        f"{A(n)} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে গুণ কৰিলে গুণফল পূৰ্ণবৰ্গ হ'ব?",
        v, [v + 1, v + 2, v * 2, v * 3, 2, 3],
        f"{n} = {factor_str(n)}; multiplying by {v} makes every exponent even: {n*v} = {factor_str(n*v)} = {math.isqrt(n*v)}².",
        f"{A(n)} ৰ যুগ্ম নহোৱা ঘাতৰ মৌলিকসমূহৰ গুণফল {A(v)}, সেয়ে {A(v)} ৰে গুণিলে {A(n*v)} পোৱা যায়।",
        ("mult_square", [n]))

# 8. Least number divided to make a perfect square --------------------------
for n in [72, 108, 180, 252, 300, 396]:
    v = 1
    for p, e in prime_factors(n).items():
        if e % 2:
            v *= p
    add(rows, f"What is the least number by which {n} must be divided so that the quotient is a perfect square?",
        f"{A(n)} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে হৰণ কৰিলে ভাগফল পূৰ্ণবৰ্গ হ'ব?",
        v, [v + 1, v + 2, v * 2, v * 3, 2, 3],
        f"{n} = {factor_str(n)}; dividing by {v} leaves {n//v} = {factor_str(n//v)} = {math.isqrt(n//v)}².",
        f"{A(n)} ক {A(v)} ৰে হৰণ কৰিলে {A(n//v)} থাকে, যি এটা পূৰ্ণবৰ্গ।",
        ("div_square", [n]))

# 9. Least number added to make a perfect square ----------------------------
for n in [1500, 2100, 2500, 3200, 4000, 4500]:
    r = math.isqrt(n)
    v = (r + 1) ** 2 - n
    add(rows, f"Find the least number to add to {n} so that the total is a perfect square.",
        f"{A(n)} ৰ লগত আটাইতকৈ সৰু কোনটো সংখ্যা যোগ কৰিলে যোগফল পূৰ্ণবৰ্গ হ'ব?",
        v, [(r + 1) ** 2 - n + 1, n - r * r, v + 2, v + 3],
        f"The next square after {n} is {r+1}² = {(r+1)**2}, so add {(r+1)**2} - {n} = {v}.",
        f"{A(n)} ৰ পিছৰ পূৰ্ণবৰ্গ {A((r+1)**2)}, সেয়ে {A((r+1)**2)} - {A(n)} = {A(v)} যোগ কৰিব লাগে।",
        ("add_square", [n]))

# 10. Least number subtracted to make a perfect square ----------------------
for n in [1500, 2100, 2500, 3200, 4000, 4500]:
    r = math.isqrt(n)
    v = n - r * r
    add(rows, f"What is the least number that must be subtracted from {n} to make it a perfect square?",
        f"{A(n)} ৰ পৰা আটাইতকৈ সৰু কোনটো সংখ্যা বিয়োগ কৰিলে ই পূৰ্ণবৰ্গ হ'ব?",
        v, [(r + 1) ** 2 - n, v + 1, v + 2, n - (r - 1) ** 2],
        f"The largest square below {n} is {r}² = {r*r}, so subtract {n} - {r*r} = {v}.",
        f"{A(n)} ৰ তলৰ সৰ্বোচ্চ পূৰ্ণবৰ্গ {A(r*r)}, সেয়ে {A(n)} - {A(r*r)} = {A(v)} বিয়োগ কৰিব লাগে।",
        ("sub_square", [n]))

# 11. Least number multiplied to make a perfect cube ------------------------
for n in [24, 40, 54, 72, 108, 135]:
    v = 1
    for p, e in prime_factors(n).items():
        if e % 3:
            v *= p ** (3 - e % 3)
    add(rows, f"What is the least number by which {n} must be multiplied so that the product is a perfect cube?",
        f"{A(n)} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে গুণ কৰিলে গুণফল পূৰ্ণঘন হ'ব?",
        v, [v + 1, v + 2, v * 2, v * 3, 2, 3],
        f"{n} = {factor_str(n)}; multiplying by {v} makes every exponent a multiple of 3: {n*v} = {factor_str(n*v)} = {round((n*v) ** (1/3))}³.",
        f"{A(v)} ৰে গুণ কৰিলে {A(n*v)} ৰ প্ৰতিটো মৌলিক ঘাত 3 ৰ গুণিতক হয়, সেয়ে {A(n*v)} এটা পূৰ্ণঘন।",
        ("mult_cube", [n]))

# 12. Least number divided to make a perfect cube ---------------------------
for n in [24, 40, 54, 72, 108, 135]:
    v = 1
    for p, e in prime_factors(n).items():
        if e % 3:
            v *= p ** (e % 3)
    add(rows, f"What is the least number by which {n} must be divided so that the quotient is a perfect cube?",
        f"{A(n)} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে হৰণ কৰিলে ভাগফল পূৰ্ণঘন হ'ব?",
        v, [v + 1, v + 2, v * 2, v * 3, 2, 3],
        f"{n} = {factor_str(n)}; dividing by {v} leaves {n//v} = {factor_str(n//v)} = {round((n//v) ** (1/3))}³.",
        f"{A(n)} ক {A(v)} ৰে হৰণ কৰিলে {A(n//v)} থাকে, যি এটা পূৰ্ণঘন।",
        ("div_cube", [n]))

# 13. Square root of a product ----------------------------------------------
for a, b in [(18, 8), (12, 27), (32, 50), (45, 20), (75, 12), (98, 18)]:
    v = math.isqrt(a * b)
    assert v * v == a * b
    add(rows, f"Evaluate: √{a} x √{b}.",
        f"মান নিৰ্ণয় কৰা: √{A(a)} x √{A(b)}।",
        v, [a * b, v + 1, v - 1, math.isqrt(a * b) + 2],
        f"√{a} x √{b} = √({a} x {b}) = √{a*b} = {v}.",
        f"√{A(a)} x √{A(b)} = √({A(a)} x {A(b)}) = √{A(a*b)} = {A(v)}।",
        ("sqrt_prod", [a, b]))

# 14. Square root of a quotient ---------------------------------------------
for a, b in [(243, 3), (175, 7), (288, 2), (392, 8), (432, 3), (605, 5)]:
    v = math.isqrt(a // b)
    assert v * v == a // b
    add(rows, f"Evaluate: √{a} / √{b}.",
        f"মান নিৰ্ণয় কৰা: √{A(a)} / √{A(b)}।",
        v, [a // b, v + 1, v - 1, math.isqrt(a // b) + 2],
        f"√{a} / √{b} = √({a}/{b}) = √{a//b} = {v}.",
        f"√{A(a)} / √{A(b)} = √({A(a)}/{A(b)}) = √{A(a//b)} = {A(v)}।",
        ("sqrt_quot", [a, b]))

# 15. Number of digits in a square root -------------------------------------
for n in [1521, 10201, 998001, 1002001, 12321, 1234321]:
    v = len(str(math.isqrt(n)))
    add(rows, f"How many digits are there in the square root of {n}?",
        f"{A(n)} ৰ বৰ্গমূলত কিমান অংক আছে?",
        v, [v + 1, v - 1, len(str(n)), len(str(n)) // 2],
        f"√{n} = {math.isqrt(n)}, which has {v} digits.",
        f"√{A(n)} = {A(math.isqrt(n))}, য'ত {A(v)} টা অংক আছে।",
        ("digits_sqrt", [n]))

# 16. Unit digit of a square -------------------------------------------------
for n in [123, 247, 356, 468, 579, 684]:
    v = (n * n) % 10
    add(rows, f"What is the unit digit of the square of {n}?",
        f"{A(n)} ৰ বৰ্গৰ একক স্থানৰ অংক কিমান?",
        v, [(v + 1) % 10, (v + 2) % 10, (v + 5) % 10, (v + 3) % 10],
        f"The unit digit of {n} is {n%10}; squaring it gives {n%10}² = {n*n}, whose unit digit is {v}.",
        f"{A(n)} ৰ একক অংক {A(n%10)}; ইয়াৰ বৰ্গৰ একক অংক {A(v)}।",
        ("unit_square", [n]))

# 17. Square of a number ending in 5 ----------------------------------------
for k in [3, 4, 6, 7, 8, 9]:
    n = 10 * k + 5
    v = n * n
    add(rows, f"Find the square of {n} using the 'ending in 5' shortcut.",
        f"'5 ত শেষ হোৱা' চমু পদ্ধতিৰে {A(n)} ৰ বৰ্গ নিৰ্ণয় কৰা।",
        v, [v + 100, v - 100, v + 25, v - 25],
        f"{k} x {k+1} = {k*(k+1)}; append 25, so {n}² = {v}.",
        f"{A(k)} x {A(k+1)} = {A(k*(k+1))}; শেষত 25 লগালে {A(n)}² = {A(v)}।",
        ("square5", [k]))

# 18. Difference of squares --------------------------------------------------
for a, b in [(87, 13), (64, 36), (105, 95), (123, 77), (58, 42), (91, 9)]:
    v = a * a - b * b
    add(rows, f"Evaluate: {a}² - {b}².",
        f"মান নিৰ্ণয় কৰা: {A(a)}² - {A(b)}²।",
        v, [a * a + b * b, (a - b) * (a - b), (a + b) * (a + b), v + a],
        f"a² - b² = (a - b)(a + b) = ({a-b})({a+b}) = {v}.",
        f"a² - b² = (a - b)(a + b) = ({A(a-b)})({A(a+b)}) = {A(v)}।",
        ("diff_sq", [a, b]))

# 19. Simplify a radical -----------------------------------------------------
for n in [72, 108, 180, 252, 300, 396]:
    a, b = simplify_rad(n)
    v = f"{a}√{b}"
    add(rows, f"Simplify the surd √{n}.",
        f"কৰণী √{A(n)} সৰল কৰা।",
        v, [f"{a}√{b+1}", f"{a+1}√{b}", f"{a*b}√{b}", f"{a}√{b*2}"],
        f"√{n} = √({a*a} x {b}) = {a}√{b}.",
        f"√{A(n)} = √({A(a*a)} x {A(b)}) = {A(a)}√{A(b)}।",
        ("simplify_rad", [n]))

# 20. Combined square and cube roots ----------------------------------------
for s_n, s_d, c_n, c_d in [(3, 100, 2, 10), (4, 100, 3, 10), (5, 100, 4, 10),
                            (12, 100, 5, 10), (7, 100, 6, 10), (9, 100, 7, 10)]:
    v = dec_str(Fraction(s_n, s_d) + Fraction(c_n, c_d))
    add(rows, f"Evaluate: √({s_n}²/{s_d}²) + ∛({c_n}³/{c_d}³).",
        f"মান নিৰ্ণয় কৰা: √({A(s_n)}²/{A(s_d)}²) + ∛({A(c_n)}³/{A(c_d)}³)।",
        v, [dec_str(Fraction(s_n, s_d) * Fraction(c_n, c_d)), dec_str(Fraction(s_n, s_d) - Fraction(c_n, c_d)), dec_str(Fraction(s_n + c_n, s_d)), dec_str(Fraction(s_n, s_d) + Fraction(c_n, c_d) + Fraction(1, 10))],
        f"√({s_n}²/{s_d}²) = {dec_str(Fraction(s_n,s_d))} and ∛({c_n}³/{c_d}³) = {dec_str(Fraction(c_n,c_d))}; their sum is {v}.",
        f"√({A(s_n)}²/{A(s_d)}²) = {A(dec_str(Fraction(s_n,s_d)))} আৰু ∛({A(c_n)}³/{A(c_d)}³) = {A(dec_str(Fraction(c_n,c_d)))}, যোগফল {A(v)}।",
        ("combined_root", [s_n, s_d, c_n, c_d]))

write_bank("square-cube-roots", rows)
