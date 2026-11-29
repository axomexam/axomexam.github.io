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
for a, b in [(5, 12), (7, 15), (9, 20), (12, 25), (8, 18), (15, 30)]:
    v = b - a
    put(f"If x + {a} = {b}, find the value of x.", f"যদি x + {a} = {b}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_linear", [a, b]),
        f"x = {b} - {a} = {v}.", f"x = {b} - {a} = {v}।")

# 2. ax = b
for a, b in [(3, 21), (5, 45), (4, 36), (7, 56), (6, 72), (8, 96)]:
    v = Fraction(b, a)
    put(f"If {a}x = {b}, find the value of x.", f"যদি {a}x = {b}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_linear_mul", [a, b]),
        f"x = {b} / {a} = {num_str(v)}.", f"x = {b} / {a} = {num_str(v)}।")

# 3. ax + b = c
for a, b, c in [(2, 3, 11), (3, 5, 20), (4, -7, 21), (5, 2, 27), (6, -4, 32), (7, 3, 45)]:
    v = Fraction(c - b, a)
    sign = "+" if b >= 0 else "-"
    put(f"If {a}x {sign} {abs(b)} = {c}, find the value of x.",
        f"যদি {a}x {sign} {abs(b)} = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_two_step", [a, b, c]),
        f"{a}x = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {num_str(v)}.",
        f"{a}x = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {num_str(v)}।")

# 4. a(x + b) = c
for a, b, c in [(3, 2, 15), (4, 3, 28), (5, -2, 20), (2, 7, 30), (6, -1, 24), (7, 2, 49)]:
    v = Fraction(c, a) - b
    sign = "+" if b >= 0 else "-"
    put(f"If {a}(x {sign} {abs(b)}) = {c}, find the value of x.",
        f"যদি {a}(x {sign} {abs(b)}) = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_bracket", [a, b, c]),
        f"x {sign} {abs(b)} = {c}/{a} = {c//a}; x = {num_str(v)}.",
        f"x {sign} {abs(b)} = {c}/{a} = {c//a}; x = {num_str(v)}।")

# 5. x/a + b = c
for a, b, c in [(3, 2, 7), (4, 3, 8), (5, -2, 3), (2, 5, 12), (6, 1, 4), (7, -3, 2)]:
    v = (c - b) * a
    sign = "+" if b >= 0 else "-"
    put(f"If x/{a} {sign} {abs(b)} = {c}, find the value of x.",
        f"যদি x/{a} {sign} {abs(b)} = {c}, তেন্তে x ৰ মান নিৰ্ণয় কৰা।",
        v, ("alg_fraction", [a, b, c]),
        f"x/{a} = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {v}.",
        f"x/{a} = {c} {'-' if b >= 0 else '+'} {abs(b)} = {c-b}; x = {v}।")

# 6. Sum and difference
for S, D in [(20, 4), (30, 6), (40, 10), (50, 14), (60, 18), (70, 20)]:
    v = Fraction(S + D, 2)
    put(f"The sum of two numbers is {S} and their difference is {D}. Find the larger number.",
        f"দুটা সংখ্যাৰ যোগফল {S} আৰু পাৰ্থক্য {D}। ডাঙৰ সংখ্যাটো নিৰ্ণয় কৰা।",
        v, ("alg_two_var_sum", [S, D]),
        f"Larger = ({S} + {D}) / 2 = {num_str(v)}.", f"ডাঙৰ = ({S} + {D}) / ২ = {num_str(v)}।")

# 7. a^2 + b^2 from sum and product
for s, p in [(7, 10), (8, 12), (9, 20), (10, 24), (11, 30), (12, 35)]:
    v = s * s - 2 * p
    put(f"If a + b = {s} and ab = {p}, find a² + b².", f"যদি a + b = {s} আৰু ab = {p}, তেন্তে a² + b² নিৰ্ণয় কৰা।",
        v, ("alg_substitute", [s, p]),
        f"a² + b² = (a+b)² - 2ab = {s}² - 2x{p} = {v}.",
        f"a² + b² = (a+b)² - ২ab = {s}² - ২x{p} = {v}।")

# 8. a^2 - b^2 from sum and difference
for s, d in [(10, 2), (12, 3), (15, 5), (20, 4), (18, 6), (25, 5)]:
    v = s * d
    put(f"If a + b = {s} and a - b = {d}, find a² - b².", f"যদি a + b = {s} আৰু a - b = {d}, তেন্তে a² - b² নিৰ্ণয় কৰা।",
        v, ("alg_diff_square", [s, d]),
        f"a² - b² = (a+b)(a-b) = {s} x {d} = {v}.",
        f"a² - b² = (a+b)(a-b) = {s} x {d} = {v}।")

# 9. Simplify like terms
for a, b, c in [(3, 5, -2), (7, 2, -4), (9, -3, 5), (4, 8, -6), (12, -5, 3), (15, 5, -8)]:
    v = a + b + c
    s1 = "+" if b >= 0 else "-"
    s2 = "+" if c >= 0 else "-"
    put(f"Simplify: {a}x {s1} {abs(b)}x {s2} {abs(c)}x.", f"সৰল কৰা: {a}x {s1} {abs(b)}x {s2} {abs(c)}x।",
        v, ("alg_simplify", [a, b, c]),
        f"Coefficient = {a} {'+' if b>=0 else '-'} {abs(b)} {'+' if c>=0 else '-'} {abs(c)} = {v}.",
        f"সহগ = {a} {'+' if b>=0 else '-'} {abs(b)} {'+' if c>=0 else '-'} {abs(c)} = {v}।")

# 10. Constant term of (x+a)(x+b)
for a, b in [(2, 3), (4, 5), (6, 7), (3, 8), (5, 9), (7, 8)]:
    v = a * b
    put(f"Find the constant term in the expansion of (x + {a})(x + {b}).",
        f"(x + {a})(x + {b}) ৰ বিস্তাৰত স্থিৰ পদটো নিৰ্ণয় কৰা।",
        v, ("alg_expand", [a, b]),
        f"Constant term = {a} x {b} = {v}.", f"স্থিৰ পদ = {a} x {b} = {v}।")

# 11. Ratio and sum
for a, b, S in [(2, 3, 25), (3, 4, 35), (4, 5, 45), (5, 7, 60), (7, 9, 80), (8, 11, 95)]:
    v = Fraction(S * a, a + b)
    put(f"If a : b = {a} : {b} and a + b = {S}, find a.", f"যদি a : b = {a} : {b} আৰু a + b = {S}, তেন্তে a নিৰ্ণয় কৰা।",
        v, ("alg_ratio", [a, b, S]),
        f"a = ({a}/{a+b}) x {S} = {num_str(v)}.", f"a = ({a}/{a+b}) x {S} = {num_str(v)}।")

# 12. Percentage equation
for p, v0 in [(20, 30), (25, 40), (30, 45), (40, 60), (50, 80), (10, 25)]:
    v = Fraction(v0 * 100, p)
    put(f"If {p}% of x is {v0}, find x.", f"যদি x ৰ {p}% = {v0}, তেন্তে x নিৰ্ণয় কৰা।",
        v, ("alg_percent", [p, v0]),
        f"x = {v0} x 100 / {p} = {num_str(v)}.", f"x = {v0} x ১০০ / {p} = {num_str(v)}।")

# 13. Average and sum
for A in [12, 15, 18, 20, 25, 30]:
    v = 5 * A
    put(f"The average of 5 numbers is {A}. Find their sum.", f"৫টা সংখ্যাৰ গড় {A}। সিহঁতৰ যোগফল নিৰ্ণয় কৰা।",
        v, ("alg_avg", [A]),
        f"Sum = 5 x {A} = {v}.", f"যোগফল = ৫ x {A} = {v}।")

# 14. nth term of an AP
for a, d, n in [(3, 4, 10), (5, 3, 12), (7, 5, 9), (2, 6, 15), (10, 2, 20), (4, 7, 11)]:
    v = a + (n - 1) * d
    put(f"Find the {n}th term of the arithmetic sequence with first term {a} and common difference {d}.",
        f"প্ৰথম পদ {a} আৰু সাধাৰণ পাৰ্থক্য {d} থকা সমান্তৰ প্ৰগতিতৰ {n}তম পদ নিৰ্ণয় কৰা।",
        v, ("alg_sequence", [a, d, n]),
        f"a_n = {a} + ({n}-1)x{d} = {v}.", f"a_n = {a} + ({n}-১)x{d} = {v}।")

# 15. Sum of an AP
for a, d, n in [(1, 1, 10), (2, 2, 10), (3, 3, 10), (5, 5, 10), (1, 2, 10), (10, 10, 10)]:
    v = Fraction(n, 2) * (2 * a + (n - 1) * d)
    put(f"Find the sum of the first {n} terms of the arithmetic sequence with first term {a} and common difference {d}.",
        f"প্ৰথম পদ {a} আৰু সাধাৰণ পাৰ্থক্য {d} থকা সমান্তৰ প্ৰগতিতৰ প্ৰথম {n} টা পদৰ যোগফল নিৰ্ণয় কৰা।",
        v, ("alg_sum_sequence", [a, d, n]),
        f"S_n = {n}/2 x (2x{a} + ({n}-1)x{d}) = {num_str(v)}.",
        f"S_n = {n}/২ x (২x{a} + ({n}-১)x{d}) = {num_str(v)}।")

# Data Interpretation tables
TABLES = [
    [20, 25, 30, 35, 40],
    [15, 20, 25, 30, 35],
    [10, 15, 20, 25, 30],
    [12, 18, 24, 30, 36],
    [8, 12, 16, 20, 24],
    [25, 30, 35, 40, 45],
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
