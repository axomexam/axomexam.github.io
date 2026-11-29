#!/usr/bin/env python3
"""Surds & Indices: 120 hard bilingual questions for Assam Police Combo."""

import math
import sys
from fractions import Fraction

sys.path.insert(0, "tools")
from combo_bank import add, write_bank, as_num as A, frac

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


def simplify_rad(n):
    a, b = 1, n
    for p, e in prime_factors(n).items():
        a *= p ** (e // 2)
        b //= p ** (2 * (e // 2))
    return a, b


def surd(c, r):
    c, r = int(c), int(r)
    if r == 1:
        return str(c)
    return f"{c}\u221a{r}"


# 1. Simplify a surd ---------------------------------------------------------
for n in [48, 75, 98, 128, 147, 200]:
    a, b = simplify_rad(n)
    add(rows, f"Simplify the surd √{n}.",
        f"কৰণী √{A(n)} সৰল কৰা।",
        surd(a, b), [surd(a, b + 1), surd(a + 1, b), surd(a * b, b), surd(a, b * 2)],
        f"√{n} = √({a*a} x {b}) = {a}√{b}.",
        f"√{A(n)} = √({A(a*a)} x {A(b)}) = {A(a)}√{A(b)}।",
        ("simplify_surd", [n]))

# 2. Add / subtract like surds ----------------------------------------------
for terms in [[(4, 2), (6, 2), (-3, 2)], [(7, 3), (-2, 3), (4, 3)],
              [(5, 5), (3, 5), (-6, 5)], [(8, 6), (-3, 6), (2, 6)],
              [(9, 7), (4, 7), (-5, 7)], [(6, 10), (-2, 10), (5, 10)]]:
    r = terms[0][1]
    v = sum(c for c, _ in terms)
    disp = surd(v, r) if v else "0"

    def expr(nums):
        out = f"{nums[0]}\u221a{r}"
        for c in nums[1:]:
            out += f" {'+' if c >= 0 else '-'} {abs(c)}\u221a{r}"
        return out

    def coefs(nums):
        out = str(nums[0])
        for c in nums[1:]:
            out += f" {'+' if c >= 0 else '-'} {abs(c)}"
        return out

    en_expr = expr([c for c, _ in terms])
    as_expr = A(en_expr)
    en_coefs = coefs([c for c, _ in terms])
    add(rows, f"Simplify: {en_expr}.",
        f"সৰল কৰা: {as_expr}।",
        disp, [surd(v + 1, r), surd(v - 1, r), surd(v, r + 1), surd(v * r, r)],
        f"The radicands are equal, so add the coefficients: ({en_coefs})\u221a{r} = {disp}.",
        f"কৰণী একে, সেয়ে সহগবোৰ যোগ কৰা হয়: ({A(en_coefs)})\u221a{A(r)} = {A(disp)}।",
        ("add_surds", [list(t) for t in terms]))

# 3. Multiply surds ----------------------------------------------------------
for c1, r1, c2, r2 in [(2, 3, 3, 5), (4, 2, 5, 3), (3, 7, 2, 5), (5, 6, 2, 3), (6, 5, 2, 7), (4, 3, 3, 6)]:
    coef = c1 * c2
    rad = r1 * r2
    a, b = simplify_rad(rad)
    v = surd(coef * a, b)
    add(rows, f"Multiply: {c1}√{r1} x {c2}√{r2}.",
        f"গুণ কৰা: {A(c1)}√{A(r1)} x {A(c2)}√{A(r2)}।",
        v, [surd(coef + 1, a * b), surd(coef - 1, a * b), surd(coef, b + 1), surd(coef * 2, b)],
        f"{c1} x {c2} = {coef} and √{r1} x √{r2} = √{rad} = {a}√{b}, so the product is {v}.",
        f"{A(c1)} x {A(c2)} = {A(coef)} আৰু √{A(r1)} x √{A(r2)} = √{A(rad)} = {A(a)}√{A(b)}, সেয়ে গুণফল {v}।",
        ("mul_surds", [c1, r1, c2, r2]))

# 4. Divide surds ------------------------------------------------------------
for c1, r1, c2, r2 in [(6, 15, 3, 5), (10, 6, 5, 2), (8, 10, 2, 5),
                        (12, 21, 4, 3), (15, 6, 5, 2), (18, 35, 6, 5)]:
    coef = c1 // c2
    rad = r1 // r2
    a, b = simplify_rad(rad)
    v = surd(coef * a, b)
    add(rows, f"Divide: {c1}√{r1} / {c2}√{r2}.",
        f"হৰণ কৰা: {A(c1)}√{A(r1)} / {A(c2)}√{A(r2)}।",
        v, [surd(coef + 1, a * b), surd(coef - 1, a * b), surd(coef, b + 1), surd(coef * 2, b)],
        f"{c1}/{c2} = {coef} and √{r1}/√{r2} = √{rad} = {a}√{b}, so the quotient is {v}.",
        f"{A(c1)}/{A(c2)} = {A(coef)} আৰু √{A(r1)}/√{A(r2)} = √{A(rad)} = {A(a)}√{A(b)}, সেয়ে ভাগফল {v}।",
        ("div_surds", [c1, r1, c2, r2]))

# 5. Rationalize a monomial denominator -------------------------------------
for a, b in [(6, 3), (10, 5), (8, 2), (15, 3), (12, 6), (14, 7)]:
    v = surd(a // b, b)
    add(rows, f"Rationalize the denominator: {a}/√{b}.",
        f"হৰ পৰিমেয় কৰা: {A(a)}/√{A(b)}।",
        v, [surd(a, b), surd(a // b, b + 1), f"√{b}/{a}", surd(a // b + 1, b)],
        f"Multiply numerator and denominator by √{b}: {a}√{b}/{b} = {a//b}√{b}.",
        f"লব আৰু হৰক √{A(b)} ৰে গুণ কৰিলে {A(a)}√{A(b)}/{A(b)} = {A(a//b)}√{A(b)}।",
        ("rationalize1", [a, b]))

# 6. Rationalize a binomial denominator -------------------------------------
for a, b in [(6, 2), (7, 3), (8, 5), (10, 6), (11, 7), (13, 9)]:
    v = f"(√{a}-√{b})/{a-b}"
    add(rows, f"Rationalise the denominator of 1/(√{a}+√{b}).",
        f"1/(√{A(a)}+√{A(b)}) ৰ হৰ পৰিমেয় কৰা।",
        v, [f"(√{a}+√{b})/{a-b}", f"(√{a}-√{b})/{a+b}", f"1/({a}-{b})", f"(√{a}-√{b})/{a-b+1}"],
        f"Multiply by the conjugate (√{a}-√{b}): the denominator becomes {a} - {b} = {a-b}, giving {v}.",
        f"সংযুক্ত (√{A(a)}-√{A(b)}) ৰে গুণ কৰিলে হৰ {A(a)} - {A(b)} = {A(a-b)} হয়, সেয়ে {v}।",
        ("rationalize2", [a, b]))

# 7. Compare two surds -------------------------------------------------------
for c1, r1, c2, r2 in [(2, 3, 3, 2), (3, 5, 5, 3), (4, 2, 2, 7),
                        (2, 11, 3, 5), (5, 2, 3, 6), (4, 3, 2, 13)]:
    v1, v2 = c1 * c1 * r1, c2 * c2 * r2
    hi, lo = ((c1, r1), (c2, r2)) if v1 > v2 else ((c2, r2), (c1, r1))
    big, small = f"{hi[0]}√{hi[1]}", f"{lo[0]}√{lo[1]}"
    add(rows, f"Compare the surds {c1}√{r1} and {c2}√{r2}. Which relation is correct?",
        f"{A(c1)}√{A(r1)} আৰু {A(c2)}√{A(r2)} কৰণী দুটা তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        f"{big} > {small}",
        [f"{big} < {small}", f"{big} = {small}", f"{small} > {big}"],
        f"Squaring gives {c1}² x {r1} = {v1} and {c2}² x {r2} = {v2}; so {big} > {small}.",
        f"বৰ্গ কৰিলে {A(c1)}² x {A(r1)} = {A(v1)} আৰু {A(c2)}² x {A(r2)} = {A(v2)}; সেয়ে {big} > {small}।",
        ("cmp_surds", [c1, r1, c2, r2]))

# 8. Order surds -------------------------------------------------------------
for terms in [[(3, 2), (2, 5), (4, 2)], [(5, 3), (4, 5), (3, 7)],
              [(2, 6), (3, 3), (5, 2)], [(6, 2), (4, 5), (5, 3)],
              [(7, 2), (5, 4), (4, 7)], [(3, 10), (4, 6), (5, 4)]]:
    asc = sorted(terms, key=lambda t: t[0] * t[0] * t[1])
    asc_s = " < ".join(f"{c}√{r}" for c, r in asc)
    wrong = []
    for perm in [list(reversed(asc))] + [asc[i:] + asc[:i] for i in range(1, len(asc))]:
        s = " < ".join(f"{c}√{r}" for c, r in perm)
        if s != asc_s and s not in wrong:
            wrong.append(s)
    add(rows, f"Arrange the surds {', '.join(f'{c}√{r}' for c, r in terms)} in ascending order.",
        f"{', '.join(f'{A(c)}√{A(r)}' for c, r in terms)} কৰণীসমূহ আৰোহী ক্ৰমত সজোৱা।",
        asc_s, wrong[:3],
        f"Comparing squares ({', '.join(str(c*c*r) for c, r in asc)}) gives {asc_s}.",
        f"বৰ্গ তুলনা কৰিলে ({', '.join(A(c*c*r) for c, r in asc)}) {asc_s} পোৱা যায়।",
        ("order_surds", [list(t) for t in terms]))

# 9. Index law: multiply powers ---------------------------------------------
for a, m, n in [(2, 7, 5), (3, 6, 4), (5, 8, 3), (7, 5, 6), (2, 10, 7), (3, 9, 5)]:
    v = f"{a}^{m+n}"
    add(rows, f"Simplify: {a}^{m} x {a}^{n}.",
        f"সৰল কৰা: {A(a)}^{A(m)} x {A(a)}^{A(n)}।",
        v, [f"{a}^{m*n}", f"{a}^{abs(m-n)}", f"{a*a}^{m+n}", f"{a}^{m+n+1}"],
        f"Same base, so add the indices: {a}^{m} x {a}^{n} = {a}^{m+n}.",
        f"একে ভিত্তি, সেয়ে সূচক যোগ হয়: {A(a)}^{A(m)} x {A(a)}^{A(n)} = {A(a)}^{A(m+n)}।",
        ("idx_mul", [a, m, n]))

# 10. Index law: divide powers ----------------------------------------------
for a, m, n in [(5, 9, 4), (2, 10, 6), (3, 8, 3), (7, 7, 2), (6, 9, 5), (10, 8, 3)]:
    v = f"{a}^{m-n}"
    add(rows, f"Simplify: {a}^{m} / {a}^{n}.",
        f"সৰল কৰা: {A(a)}^{A(m)} / {A(a)}^{A(n)}।",
        v, [f"{a}^{m+n}", f"{a}^{m*n}", f"{a}^{n-m}", f"{a}^{m-n+1}"],
        f"Same base, so subtract the indices: {a}^{m} / {a}^{n} = {a}^{m-n}.",
        f"একে ভিত্তি, সেয়ে সূচক বিয়োগ হয়: {A(a)}^{A(m)} / {A(a)}^{A(n)} = {A(a)}^{A(m-n)}।",
        ("idx_div", [a, m, n]))

# 11. Index law: power of a power -------------------------------------------
for a, m, n in [(3, 4, 2), (2, 6, 3), (5, 2, 5), (7, 2, 5), (4, 3, 3), (6, 2, 4)]:
    v = f"{a}^{m*n}"
    add(rows, f"Write ({a}^{m})^{n} as a single power of {a}.",
        f"({A(a)}^{A(m)})^{A(n)} ক {A(a)} ৰ এটা ঘাত হিচাপে লিখা।",
        v, [f"{a}^{m+n}", f"{a}^{m-n}", f"{a*a}^{m*n}", f"{a}^{m*n+1}"],
        f"Multiply the indices: ({a}^{m})^{n} = {a}^{m*n}.",
        f"সূচকবোৰ গুণ কৰা হয়: ({A(a)}^{A(m)})^{A(n)} = {A(a)}^{A(m*n)}।",
        ("idx_pow", [a, m, n]))

# 12. Negative exponents -----------------------------------------------------
for a, n in [(2, 3), (3, 2), (5, 3), (4, 3), (2, 5), (10, 3)]:
    v = frac(1, a ** n)
    add(rows, f"Find the value of {a}^(-{n}).",
        f"{A(a)}^(-{A(n)}) ৰ মান নিৰ্ণয় কৰা।",
        v, [frac(1, a * n), f"-{a**n}", frac(1, a ** (n + 1)), str(a ** n)],
        f"a^(-n) = 1/a^n, so {a}^(-{n}) = 1/{a}^{n} = {v}.",
        f"a^(-n) = 1/a^n, সেয়ে {A(a)}^(-{A(n)}) = 1/{A(a)}^{A(n)} = {v}।",
        ("neg_exp", [a, n]))

# 13. Fractional exponents ---------------------------------------------------
for b, n, d in [(16, 3, 4), (27, 2, 3), (32, 3, 5), (81, 3, 4), (64, 2, 3), (125, 2, 3)]:
    v = int(round(b ** (n / d)))
    assert v ** d == b ** n, (b, n, d)
    add(rows, f"Evaluate: {b}^({n}/{d}).",
        f"মান নিৰ্ণয় কৰা: {A(b)}^{A(n)}/{A(d)}।",
        v, [b ** n, v * 2, b * n, v + d],
        f"{b}^(1/{d}) = {int(round(b ** (1/d)))}, and raising it to {n} gives {v}.",
        f"{A(b)}^(1/{A(d)}) = {A(int(round(b ** (1/d))))}, ইয়াক {A(n)} ঘাতলৈ তুলিলে {A(v)}।",
        ("frac_exp", [b, n, d]))

# 14. Solve an exponential equation -----------------------------------------
for base, rhs_num, rhs_den, ans in [(3, 81, 1, 4), (2, 64, 1, 6), (5, 125, 1, 3),
                                     (2, 1, 32, -5), (7, 2401, 1, 4), (4, 256, 1, 4)]:
    rhs = f"{rhs_num}" if rhs_den == 1 else f"1/{rhs_den}"
    add(rows, f"Find the value of x if {base}^x = {rhs}.",
        f"যদি {A(base)}^x = {A(rhs)}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        ans, [ans + 1, ans - 1, -ans, ans + 2],
        f"Write {rhs} as a power of {base}: {base}^{ans} = {rhs}, so x = {ans}.",
        f"{A(rhs)} ক {A(base)} ৰ ঘাত হিচাপে লিখিলে {A(base)}^{A(ans)} = {A(rhs)}, সেয়ে x = {A(ans)}।",
        ("solve_exp", [base, rhs_num, rhs_den]))

# 15. Nested radical ---------------------------------------------------------
for x, y in [(4, 3), (4, 5), (6, 5), (7, 6), (9, 2), (9, 5)]:
    a, b = x + y, x * y
    xr = str(int(math.isqrt(x))) if math.isqrt(x) ** 2 == x else f"√{x}"
    v = f"{xr}+√{y}" if not xr.startswith("√") else f"√{x}+√{y}"
    add(rows, f"Simplify: √({a}+2√{b}).",
        f"সৰল কৰা: √({A(a)}+2√{A(b)})।",
        v, [f"{xr}-√{y}", f"√{y}-{xr}", f"{a}+√{b}", f"√{a}+√{b}"],
        f"√({a}+2√{b}) = √(({x}+{y})+2√({x}x{y})) = √{x}+√{y} = {v}.",
        f"√({A(a)}+2√{A(b)}) = √(({A(x)}+{A(y)})+2√({A(x)}x{A(y)})) = √{A(x)}+√{A(y)} = {v}।",
        ("nested", [x, y]))

# 16. Evaluate a product of powers ------------------------------------------
for base, exps in [(3, [4, 2, -3]), (2, [5, -2, 3]), (5, [3, -1, 2]),
                   (7, [2, 3, -4]), (4, [3, 2, -3]), (6, [2, -1, 3])]:
    s = sum(exps)
    v = base ** s
    disp = " x ".join(f"{base}^{e}" for e in exps)
    add(rows, f"Evaluate: {disp}.",
        f"মান নিৰ্ণয় কৰা: {disp}।",
        v, [base ** (sum(abs(e) for e in exps)), base ** (s + 1), base ** (s - 1), base ** len(exps)],
        f"Add the indices: {s}, so {base}^{s} = {v}.",
        f"সূচকবোৰ যোগ কৰিলে {A(s)} পোৱা যায়, সেয়ে {A(base)}^{A(s)} = {A(v)}।",
        ("eval_indices", [base, exps]))

# 17. Mixed index expression -------------------------------------------------
for base, exps, dexp in [(2, [3, 5], 4), (3, [4, 2], 3), (5, [6, 2], 4),
                          (2, [7, 3], 5), (7, [5, 4], 3), (10, [6, 2], 5)]:
    s = sum(exps) - dexp
    v = base ** s
    add(rows, f"Simplify: ({base}^{exps[0]} x {base}^{exps[1]}) / {base}^{dexp}.",
        f"সৰল কৰা: ({A(base)}^{A(exps[0])} x {A(base)}^{A(exps[1])}) / {A(base)}^{A(dexp)}।",
        v, [base ** (sum(exps) + dexp), base ** (dexp - sum(exps)), base ** (sum(exps)), base ** (s + 1)],
        f"The numerator has index {sum(exps)}; subtracting {dexp} gives {s}, so the value is {v}.",
        f"লবৰ সূচক {A(sum(exps))}; {A(dexp)} বিয়োগ কৰিলে {A(s)} হয়, সেয়ে মান {A(v)}।",
        ("mix_idx", [base, exps, dexp]))

# 18. Sum of two rationalized surds -----------------------------------------
for n in [3, 5, 6, 7, 8, 10]:
    a, b = simplify_rad(n)
    coef = Fraction(2, n - 1) * a
    if coef.denominator == 1:
        v = f"{coef.numerator}√{b}" if b != 1 else str(coef.numerator)
    else:
        v = f"{coef.numerator}√{b}/{coef.denominator}"
    add(rows, f"Simplify: 1/(√{n}+1) + 1/(√{n}-1).",
        f"সৰল কৰা: 1/(√{A(n)}+1) + 1/(√{A(n)}-1)।",
        v, [f"√{n}", f"2√{n}", f"1/{n-1}", f"√{n}/{n-1}"],
        f"Conjugates give (√{n}-1)/{n-1} + (√{n}+1)/{n-1} = 2√{n}/{n-1} = {v}.",
        f"সংযুক্ত ৰাশিৰ পৰা (√{A(n)}-1)/{A(n-1)} + (√{A(n)}+1)/{A(n-1)} = 2√{A(n)}/{A(n-1)} = {v}।",
        ("rat_sum", [n]))

# 19. Two fractional powers --------------------------------------------------
for b1, n1, d1, b2, n2, d2 in [(8, 2, 3, 4, 1, 2), (27, 2, 3, 16, 1, 2),
                                 (16, 3, 4, 25, 1, 2), (32, 2, 5, 9, 1, 2),
                                 (64, 2, 3, 16, 3, 4), (81, 3, 4, 27, 2, 3)]:
    v1 = int(round(b1 ** (n1 / d1)))
    v2 = int(round(b2 ** (n2 / d2)))
    assert v1 ** d1 == b1 ** n1 and v2 ** d2 == b2 ** n2
    v = v1 + v2
    add(rows, f"Evaluate: {b1}^({n1}/{d1}) + {b2}^({n2}/{d2}).",
        f"মান নিৰ্ণয় কৰা: {A(b1)}^{A(n1)}/{A(d1)} + {A(b2)}^{A(n2)}/{A(d2)}।",
        v, [v1 * v2, abs(v1 - v2), v + 1, v - 1],
        f"{b1}^({n1}/{d1}) = {v1} and {b2}^({n2}/{d2}) = {v2}, so the sum is {v}.",
        f"{A(b1)}^{A(n1)}/{A(d1)} = {A(v1)} আৰু {A(b2)}^{A(n2)}/{A(d2)} = {A(v2)}, যোগফল {A(v)}।",
        ("eval_two", [b1, n1, d1, b2, n2, d2]))

# 20. Identity with a surd ---------------------------------------------------
for a, b in [(8, 63), (3, 8), (4, 15), (5, 24), (6, 35), (7, 48)]:
    assert a * a - b == 1
    v = 2 * a
    add(rows, f"If x = {a}+√{b}, find the value of x + 1/x.",
        f"যদি x = {A(a)}+√{A(b)}, তেন্তে x + 1/x ৰ মান নিৰ্ণয় কৰা।",
        v, [a, a + 1, 2 * a + 1, b],
        f"1/x = {a}-√{b} (conjugate), so x + 1/x = ({a}+√{b}) + ({a}-√{b}) = {v}.",
        f"1/x = {A(a)}-√{A(b)} (সংযুক্ত), সেয়ে x + 1/x = {A(v)}।",
        ("identity_surd", [a, b]))

write_bank("surds-indices", rows)
