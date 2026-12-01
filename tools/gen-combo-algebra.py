#!/usr/bin/env python3
"""Algebra & Data Interpretation bank: 20 families, six each."""

from fractions import Fraction
from math import gcd
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, pct=False):
    if pct:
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


# 1. One-step linear equation (sample family)
for a, b in [(137, 284), (268, 517), (345, 712), (489, 846), (576, 1203), (698, 1451)]:
    v = b - a
    put(f"If x + {a} = {b}, find the value of x.", f"যদি x + {a} = {b}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_linear", [a, b]),
        f"x = {b} - {a} = {v}.", f"x = {b} - {a} = {v}।")

# 2. ax = b
for a, b in [(12, 156), (15, 225), (18, 342), (24, 456), (27, 594), (32, 736)]:
    v = Fraction(b, a)
    put(f"If {a}x = {b}, find the value of x.", f"যদি {a}x = {b}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_linear_mul", [a, b]),
        f"x = {b} / {a} = {num_str(v)}.", f"x = {b} / {a} = {num_str(v)}।")

# 3. ax + b = c
for a, b, c in [(7, 18, 95), (9, -24, 120), (12, 35, 311), (15, -45, 255), (18, 72, 450), (24, -96, 600)]:
    v = Fraction(c - b, a)
    sign = "+" if b >= 0 else "-"
    put(f"If {a}x {sign} {abs(b)} = {c}, find the value of x.",
        f"যদি {a}x {sign} {abs(b)} = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_two_step", [a, b, c]),
        f"{a}x = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {num_str(v)}.",
        f"{a}x = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {num_str(v)}।")

# 4. a(x + b) = c
for a, b, c in [(12, 7, 300), (15, -8, 360), (18, 13, 540), (24, -11, 720), (16, 9, 400), (25, 14, 1000)]:
    v = Fraction(c, a) - b
    sign = "+" if b >= 0 else "-"
    put(f"If {a}(x {sign} {abs(b)}) = {c}, find the value of x.",
        f"যদি {a}(x {sign} {abs(b)}) = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_bracket", [a, b, c]),
        f"x {sign} {abs(b)} = {c}/{a} = {c//a}; x = {num_str(v)}.",
        f"x {sign} {abs(b)} = {c}/{a} = {c//a}; x = {num_str(v)}।")

# 5. x/a + b = c
for a, b, c in [(12, 7, 25), (15, -8, 22), (18, 13, 31), (24, 11, 29), (16, -9, 21), (25, 14, 38)]:
    v = (c - b) * a
    sign = "+" if b >= 0 else "-"
    put(f"If x/{a} {sign} {abs(b)} = {c}, find the value of x.",
        f"যদি x/{a} {sign} {abs(b)} = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_fraction", [a, b, c]),
        f"x/{a} = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {v}.",
        f"x/{a} = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {v}।")

# 6. Sum and difference
for S, D in [(184, 36), (250, 48), (312, 76), (425, 85), (560, 120), (690, 150)]:
    v = Fraction(S + D, 2)
    put(f"The sum of two numbers is {S} and their difference is {D}. Find the larger number.",
        f"দুটা সংখ্যাৰ যোগফল {S} আৰু পাৰ্থক্য {D}। ডাঙৰ সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("alg_two_var_sum", [S, D]),
        f"Larger = ({S} + {D}) / 2 = {num_str(v)}.", f"ডাঙৰ = ({S} + {D}) / ২ = {num_str(v)}।")

# 7. a^2 + b^2 from sum and product
for s, p in [(17, 60), (23, 120), (29, 180), (31, 220), (37, 300), (41, 360)]:
    v = s * s - 2 * p
    put(f"If a + b = {s} and ab = {p}, find a² + b².", f"যদি a + b = {s} আৰু ab = {p}, তেন্তে a² + b² নিৰ্ণয় কৰা।",
        v, ("alg_substitute", [s, p]),
        f"a² + b² = (a+b)² - 2ab = {s}² - 2x{p} = {v}.",
        f"a² + b² = (a+b)² - ২ab = {s}² - ২x{p} = {v}।")

# 8. a^2 - b^2 from sum and difference
for s, d in [(35, 11), (48, 17), (64, 23), (75, 28), (92, 37), (110, 45)]:
    v = s * d
    put(f"If a + b = {s} and a - b = {d}, find a² - b².", f"যদি a + b = {s} আৰু a - b = {d}, তেন্তে a² - b² নিৰ্ণয় কৰা।",
        v, ("alg_diff_square", [s, d]),
        f"a² - b² = (a+b)(a-b) = {s} x {d} = {v}.",
        f"a² - b² = (a+b)(a-b) = {s} x {d} = {v}।")

# 9. Simplify like terms
for a, b, c in [(17, -9, 5), (25, 14, -8), (32, -17, 9), (44, 23, -15), (58, -31, 12), (73, 26, -19)]:
    v = a + b + c
    s1 = "+" if b >= 0 else "-"
    s2 = "+" if c >= 0 else "-"
    put(f"Simplify: {a}x {s1} {abs(b)}x {s2} {abs(c)}x.", f"সৰল কৰা: {a}x {s1} {abs(b)}x {s2} {abs(c)}x।",
        v, ("alg_simplify", [a, b, c]),
        f"Coefficient = {a} {'+' if b>=0 else '-'} {abs(b)} {'+' if c>=0 else '-'} {abs(c)} = {v}.",
        f"সহগ = {a} {'+' if b>=0 else '-'} {abs(b)} {'+' if c>=0 else '-'} {abs(c)} = {v}।")

# 10. Constant term of (x+a)(x+b)
for a, b in [(12, 15), (17, 23), (21, 29), (24, 35), (32, 41), (45, 52)]:
    v = a * b
    put(f"Find the constant term in the expansion of (x + {a})(x + {b}).",
        f"(x + {a})(x + {b}) ৰ বিস্তাৰত স্থিৰ পদটো নিৰ্ণয় কৰা।",
        v, ("alg_expand", [a, b]),
        f"Constant term = {a} x {b} = {v}.", f"স্থিৰ পদ = {a} x {b} = {v}।")

# 11. Ratio and sum
for a, b, S in [(3, 5, 240), (4, 7, 330), (5, 9, 420), (7, 11, 540), (8, 13, 630), (9, 16, 750)]:
    v = Fraction(S * a, a + b)
    put(f"If a : b = {a} : {b} and a + b = {S}, find a.", f"যদি a : b = {a} : {b} আৰু a + b = {S}, তেন্তে a নিৰ্ণয় কৰা।",
        v, ("alg_ratio", [a, b, S]),
        f"a = ({a}/{a+b}) x {S} = {num_str(v)}.", f"a = ({a}/{a+b}) x {S} = {num_str(v)}।")

# 12. Percentage equation
for p, v0 in [(18, 270), (24, 312), (36, 468), (45, 540), (55, 715), (65, 845)]:
    v = Fraction(v0 * 100, p)
    put(f"If {p}% of x is {v0}, find x.", f"যদি x ৰ {p}% = {v0}, তেন্তে x নিৰ্ণয় কৰা।",
        v, ("alg_percent", [p, v0]),
        f"x = {v0} x 100 / {p} = {num_str(v)}.", f"x = {v0} x ১০০ / {p} = {num_str(v)}।")

# 13. Average and sum
for A in [46, 58, 67, 83, 95, 112]:
    v = 5 * A
    put(f"The average of 5 numbers is {A}. Find their sum.", f"৫টা সংখ্যাৰ গড় {A}। সিহঁতৰ যোগফল নিৰ্ণয় কৰা।",
        v, ("alg_avg", [A]),
        f"Sum = 5 x {A} = {v}.", f"যোগফল = ৫ x {A} = {v}।")

# 14. nth term of an AP
for a, d, n in [(12, 7, 25), (18, 11, 30), (25, 9, 40), (31, 13, 35), (44, 17, 28), (57, 21, 33)]:
    v = a + (n - 1) * d
    put(f"Find the {n}th term of the arithmetic sequence with first term {a} and common difference {d}.",
        f"প্ৰথম পদ {a} আৰু সাধাৰণ পাৰ্থক্য {d} থকা সমান্তৰ প্ৰগতিতৰ {n}তম পদ নিৰ্ণয় কৰা।",
        v, ("alg_sequence", [a, d, n]),
        f"a_n = {a} + ({n}-1)x{d} = {v}.", f"a_n = {a} + ({n}-১)x{d} = {v}।")

# 15. Sum of an AP
for a, d, n in [(7, 6, 25), (11, 9, 30), (15, 12, 20), (21, 15, 24), (9, 7, 35), (13, 11, 28)]:
    v = Fraction(n, 2) * (2 * a + (n - 1) * d)
    put(f"Find the sum of the first {n} terms of the arithmetic sequence with first term {a} and common difference {d}.",
        f"প্ৰথম পদ {a} আৰু সাধাৰণ পাৰ্থক্য {d} থকা সমান্তৰ প্ৰগতিতৰ প্ৰথম {n} টা পদৰ যোগফল নিৰ্ণয় কৰা।",
        v, ("alg_sum_sequence", [a, d, n]),
        f"S_n = {n}/2 x (2x{a} + ({n}-1)x{d}) = {num_str(v)}.",
        f"S_n = {n}/২ x (২x{a} + ({n}-১)x{d}) = {num_str(v)}।")

# Data Interpretation tables
TABLES = [
    [480, 620, 750, 560, 690],
    [1250, 980, 1140, 1360, 1070],
    [240, 360, 300, 480, 420],
    [175, 225, 200, 275, 250],
    [840, 960, 780, 1020, 900],
    [315, 405, 360, 450, 495],
]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def table(vals):
    return ", ".join(f"{d} {v}" for d, v in zip(DAYS, vals))


# 16. Total
for vals in TABLES:
    v = sum(vals)
    put(f"The table shows the number of books sold from Monday to Friday: {table(vals)}. Find the total number of books sold.",
        f"তালিকাত সোমবাৰৰ পৰা শুক্ৰবাৰলৈ বিক্ৰী হোৱা কিতাপৰ সংখ্যা দিয়া আছে: {table(vals)}। মুঠ কিতাপৰ সংখ্যা নিৰ্ণয় কৰা।",
        v, ("di_total", vals),
        f"Total = {' + '.join(map(str, vals))} = {v}.", f"মুঠ = {' + '.join(map(str, vals))} = {v}।")

# 17. Average
for vals in TABLES:
    v = Fraction(sum(vals), 5)
    put(f"The table shows the number of books sold from Monday to Friday: {table(vals)}. Find the average number sold per day.",
        f"তালিকাত সোমবাৰৰ পৰা শুক্ৰবাৰলৈ বিক্ৰী হোৱা কিতাপৰ সংখ্যা দিয়া আছে: {table(vals)}। প্ৰতিদিনে বিক্ৰী হোৱা কিতাপৰ গড় নিৰ্ণয় কৰা।",
        v, ("di_average", vals),
        f"Average = {sum(vals)} / 5 = {num_str(v)}.", f"গড় = {sum(vals)} / ৫ = {num_str(v)}।")

# 18. Percentage on Tuesday
for vals in TABLES:
    v = Fraction(vals[1] * 100, sum(vals))
    put(f"The table shows the number of books sold from Monday to Friday: {table(vals)}. What percentage of the total sales was on Tuesday?",
        f"তালিকাত সোমবাৰৰ পৰা শুক্ৰবাৰলৈ বিক্ৰী হোৱা কিতাপৰ সংখ্যা দিয়া আছে: {table(vals)}। মুঠ বিক্ৰীৰ কিমান শতাংশ মঙ্গলবাৰে হৈছিল?",
        v, ("di_percent", vals),
        f"Tuesday = {vals[1]}; total = {sum(vals)}; percentage = {vals[1]}/{sum(vals)} x 100 = {num_str(v)}%.",
        f"মঙ্গলবাৰ = {vals[1]}; মুঠ = {sum(vals)}; শতাংশ = {vals[1]}/{sum(vals)} x ১০০ = {num_str(v)}%।", pct=True)

# 19. Ratio Monday to Friday
for vals in TABLES:
    ans = ratio(vals[0], vals[4])
    rput(f"The table shows the number of books sold from Monday to Friday: {table(vals)}. Find the ratio of Monday's sales to Friday's sales.",
         f"তালিকাত সোমবাৰৰ পৰা শুক্ৰবাৰলৈ বিক্ৰী হোৱা কিতাপৰ সংখ্যা দিয়া আছে: {table(vals)}। সোমবাৰ আৰু শুক্ৰবাৰৰ বিক্ৰীৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(vals[4], vals[0]), ratio(vals[0], vals[1]), ratio(vals[1], vals[4]), ratio(vals[0] + 1, vals[4])],
         ("di_ratio", vals),
         f"Monday : Friday = {vals[0]} : {vals[4]} = {ans}.", f"সোমবাৰ : শুক্ৰবাৰ = {vals[0]} : {vals[4]} = {ans}।")

# 20. Range
for vals in TABLES:
    v = max(vals) - min(vals)
    put(f"The table shows the number of books sold from Monday to Friday: {table(vals)}. Find the difference between the highest and lowest daily sales.",
        f"তালিকাত সোমবাৰৰ পৰা শুক্ৰবাৰলৈ বিক্ৰী হোৱা কিতাপৰ সংখ্যা দিয়া আছে: {table(vals)}। সৰ্বাধিক আৰু ন্যূনতম দৈনিক বিক্ৰীৰ পাৰ্থক্য নিৰ্ণয় কৰা।",
        v, ("di_range", vals),
        f"Highest = {max(vals)}, lowest = {min(vals)}; difference = {v}.",
        f"সৰ্বাধিক = {max(vals)}, ন্যূনতম = {min(vals)}; পাৰ্থক্য = {v}।")

write_bank("algebra-data-interpretation", rows)
