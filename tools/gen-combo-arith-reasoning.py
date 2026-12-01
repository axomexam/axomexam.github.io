#!/usr/bin/env python3
"""Arithmetic reasoning: 20 types x 6 hard bilingual questions."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_reasoning_bank import add, as_num, write_bank


def fmt(x):
    if isinstance(x, int) or (isinstance(x, float) and x.is_integer()):
        return str(int(x))
    return f"{x:.2f}".rstrip("0").rstrip(".")


def ordinal(n):
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def wrongs_num(ans, steps):
    out = []
    for d in steps:
        v = ans + d
        if v > 0 and fmt(v) != fmt(ans) and fmt(v) not in out:
            out.append(fmt(v))
        if len(out) == 3:
            return out
    k = 1
    while len(out) < 3:
        v = ans + k
        if fmt(v) not in out:
            out.append(fmt(v))
        k += 1
    return out


rows = []
SRC = {
    "arith_cost": "https://en.wikipedia.org/wiki/Unitary_method",
    "arith_ratio": "https://en.wikipedia.org/wiki/Ratio",
    "arith_average": "https://en.wikipedia.org/wiki/Average",
    "arith_percent": "https://en.wikipedia.org/wiki/Percentage",
    "arith_work": "https://en.wikipedia.org/wiki/Work_rate",
    "arith_speed": "https://en.wikipedia.org/wiki/Speed",
    "arith_si": "https://en.wikipedia.org/wiki/Interest",
    "arith_profit": "https://en.wikipedia.org/wiki/Profit_(economics)",
    "arith_age": "https://en.wikipedia.org/wiki/Linear_equation",
    "arith_tank": "https://en.wikipedia.org/wiki/Fraction",
    "arith_series": "https://en.wikipedia.org/wiki/Sequence",
    "arith_rank": "https://en.wikipedia.org/wiki/Ranking",
    "arith_partnership": "https://en.wikipedia.org/wiki/Partnership",
    "arith_mixture": "https://en.wikipedia.org/wiki/Mixture",
    "arith_pipes": "https://en.wikipedia.org/wiki/Rate_(mathematics)",
    "arith_boat": "https://en.wikipedia.org/wiki/Relative_velocity",
    "arith_fraction": "https://en.wikipedia.org/wiki/Fraction",
    "arith_analogy": "https://en.wikipedia.org/wiki/Analogy",
    "arith_alpha": "https://en.wikipedia.org/wiki/Alphabet",
    "arith_data": "https://en.wikipedia.org/wiki/Average",
}

# 1. Unitary method
for n, c, m in [(12, 144, 25), (15, 585, 34), (8, 96, 21), (20, 340, 17), (6, 90, 13), (18, 630, 25)]:
    u = c // n
    ans = u * m
    add(rows,
        f"If {n} notebooks cost Rs {c}, what do {m} notebooks cost?",
        f"{n} টা খাতাৰ মূল্য Rs {c} হ'লে {m} টা খাতাৰ মূল্য কিমান?",
        ans, wrongs_num(ans, [-u, u, 2 * u]),
        f"One notebook costs {c} ÷ {n} = Rs {u}; {m} notebooks cost {u} × {m} = Rs {ans}.",
        f"এটা খাতাৰ মূল্য {c} ÷ {n} = Rs {u}; {m} টা খাতাৰ মূল্য {u} × {m} = Rs {ans}।",
        "arith_cost", [n, c, m], SRC["arith_cost"])

# 2. Ratio share
for total, a, b, c in [(153, 2, 3, 4), (560, 4, 1, 2), (112, 4, 1, 3), (590, 1, 5, 4), (576, 3, 5, 4), (720, 2, 3, 5)]:
    s = a + b + c
    ans = total * a // s
    add(rows,
        f"Rs {total} is divided among A, B and C in the ratio {a}:{b}:{c}. What is A's share?",
        f"Rs {total} ক A, B আৰু C ৰ মাজত {a}:{b}:{c} অনুপাতত ভাগ কৰা হ'ল। A ৰ অংশ কিমান?",
        ans, wrongs_num(ans, [total * b // s - ans, total * c // s - ans, total - ans]),
        f"Total parts = {a}+{b}+{c} = {s}; one part = {total} ÷ {s} = {total//s}; A's share = {a} × {total//s} = Rs {ans}.",
        f"মুঠ অংশ = {a}+{b}+{c} = {s}; এটা অংশ = {total} ÷ {s} = {total//s}; A ৰ অংশ = {a} × {total//s} = Rs {ans}।",
        "arith_ratio", [total, a, b, c], SRC["arith_ratio"])

# 3. Missing average
for nums, avg in [((30, 44, 24, 45), 35), ((12, 18, 20, 30), 20), ((25, 35, 45, 55), 40), ((8, 14, 22, 26), 18), ((40, 50, 60, 70), 56), ((15, 25, 35, 45), 30)]:
    ans = avg * 5 - sum(nums)
    add(rows,
        f"The average of five numbers is {avg}. Four of them are {nums[0]}, {nums[1]}, {nums[2]} and {nums[3]}. What is the fifth number?",
        f"পাঁচটা সংখ্যাৰ গড় {avg}। তাৰ চাৰিটা {nums[0]}, {nums[1]}, {nums[2]} আৰু {nums[3]}। পঞ্চম সংখ্যাটো কিমান?",
        ans, wrongs_num(ans, [10, -10, 5]),
        f"Sum of five numbers = 5 × {avg} = {5*avg}; given sum = {sum(nums)}; fifth = {5*avg} − {sum(nums)} = {ans}.",
        f"পাঁচটা সংখ্যাৰ যোগফল = 5 × {avg} = {5*avg}; দিয়া সংখ্যাৰ যোগফল = {sum(nums)}; পঞ্চম = {5*avg} − {sum(nums)} = {ans}।",
        "arith_average", [*nums, avg], SRC["arith_average"])

# 4. Percentage of a number
for p, n in [(15, 1500), (24, 850), (12.5, 640), (35, 240), (18, 1250), (45, 720)]:
    ans = p * n / 100
    add(rows,
        f"What is {fmt(p)}% of {n}?",
        f"{n} ৰ {as_num(fmt(p))}% কিমান?",
        fmt(ans), wrongs_num(ans, [n / 10, -n / 20, n / 100]),
        f"{fmt(p)}% of {n} = ({fmt(p)} ÷ 100) × {n} = {fmt(ans)}.",
        f"{n} ৰ {as_num(fmt(p))}% = ({as_num(fmt(p))} ÷ ১০০) × {n} = {as_num(fmt(ans))}।",
        "arith_percent", [p, n], SRC["arith_percent"])

# 5. Work together
for x, y in [(18, 9), (12, 6), (10, 15), (20, 30), (8, 24), (16, 48)]:
    ans = x * y / (x + y)
    add(rows,
        f"A can do a piece of work in {x} days and B can do it in {y} days. Working together, in how many days will they finish it?",
        f"A এ এটা কাম {x} দিনত আৰু B এ {y} দিনত কৰিব পাৰে। দুয়ো একেলগে কাম কৰিলে কিমান দিনত শেষ কৰিব?",
        fmt(ans), wrongs_num(ans, [1, -1, 2]),
        f"One day's work = 1/{x} + 1/{y} = ({y}+{x})/{x*y}; time = {x*y}/{x+y} = {fmt(ans)} days.",
        f"এদিনৰ কাম = ১/{x} + ১/{y} = ({y}+{x})/{x*y}; সময় = {x*y}/{x+y} = {as_num(fmt(ans))} দিন।",
        "arith_work", [x, y], SRC["arith_work"])

# 6. Speed and distance
for s, t in [(40, 2), (55, 3), (72, 2.5), (60, 1.5), (45, 4), (80, 0.75)]:
    ans = s * t
    add(rows,
        f"A car travels at a speed of {fmt(s)} km/h for {fmt(t)} hours. What distance does it cover?",
        f"এখন গাড়ীয়ে {as_num(fmt(s))} km/h বেগেৰে {as_num(fmt(t))} ঘণ্টা ভ্ৰমণ কৰে। ই কিমান দূৰত্ব অতিক্ৰম কৰে?",
        fmt(ans), wrongs_num(ans, [s, -s / 2, 10]),
        f"Distance = speed × time = {fmt(s)} × {fmt(t)} = {fmt(ans)} km.",
        f"দূৰত্ব = বেগ × সময় = {as_num(fmt(s))} × {as_num(fmt(t))} = {as_num(fmt(ans))} km।",
        "arith_speed", [s, t], SRC["arith_speed"])

# 7. Simple interest
for p, r, t in [(2500, 12, 5), (4800, 8, 3), (7200, 10, 2.5), (15000, 6, 4), (9000, 9, 5), (12000, 7.5, 2)]:
    ans = p * r * t / 100
    add(rows,
        f"Find the simple interest on Rs {p} at {fmt(r)}% per annum for {fmt(t)} years.",
        f"Rs {p} ৰ ওপৰত বছৰি {as_num(fmt(r))}% হাৰে {as_num(fmt(t))} বছৰৰ সৰল সুত নিৰ্ণয় কৰা।",
        fmt(ans), wrongs_num(ans, [p / 10, -p / 20, 100]),
        f"SI = P × R × T ÷ 100 = {p} × {fmt(r)} × {fmt(t)} ÷ 100 = Rs {fmt(ans)}.",
        f"সৰল সুত = P × R × T ÷ ১০০ = {p} × {as_num(fmt(r))} × {as_num(fmt(t))} ÷ ১০০ = Rs {as_num(fmt(ans))}।",
        "arith_si", [p, r, t], SRC["arith_si"])

# 8. Profit per cent
for cp, p in [(1200, 15), (800, 25), (1500, 12), (2400, 8), (960, 20), (1800, 10)]:
    ans = cp * (100 + p) / 100
    add(rows,
        f"An article bought for Rs {cp} is sold at a profit of {p}%. What is the selling price?",
        f"Rs {cp} ত কিনা এটা বস্তু {p}% লাভত বিক্ৰী কৰা হ'ল। বিক্ৰী মূল্য কিমান?",
        fmt(ans), wrongs_num(ans, [cp * p / 100, -cp * p / 200, 50]),
        f"SP = CP × (100 + profit%) ÷ 100 = {cp} × {100+p} ÷ 100 = Rs {fmt(ans)}.",
        f"বিক্ৰী মূল্য = ক্ৰয় মূল্য × (১০০ + লাভ%) ÷ ১০০ = {cp} × {100+p} ÷ ১০০ = Rs {as_num(fmt(ans))}।",
        "arith_profit", [cp, p], SRC["arith_profit"])

# 9. Age ratio
for k, m, n in [(3, 2, 10), (4, 3, 12), (5, 3, 16), (3, 2, 12), (4, 2, 12), (5, 2, 12)]:
    ans = n * (m - 1) / (k - m)
    add(rows,
        f"A father is {k} times as old as his son. After {n} years, he will be {m} times as old as his son. What is the son's present age?",
        f"এজন পিতাৰ বয়স তেওঁৰ পুত্ৰৰ বয়সৰ {k} গুণ। {n} বছৰৰ পিছত তেওঁ পুত্ৰৰ বয়সৰ {m} গুণ হ'ব। পুত্ৰৰ বৰ্তমান বয়স কিমান?",
        fmt(ans), wrongs_num(ans, [2, -2, 4]),
        f"Let son = x, father = {k}x. Then {k}x + {n} = {m}(x + {n}); x = {fmt(ans)} years.",
        f"পুত্ৰৰ বয়স x, পিতাৰ {k}x। তেন্তে {k}x + {n} = {m}(x + {n}); x = {as_num(fmt(ans))} বছৰ।",
        "arith_age", [k, m, n], SRC["arith_age"])

# 10. Tank fraction
for num, den, litres in [(5, 8, 45), (2, 5, 60), (3, 4, 30), (1, 3, 80), (7, 10, 36), (5, 6, 25)]:
    ans = litres * den / (den - num)
    add(rows,
        f"A tank is {num}/{den} full. Adding {litres} litres fills it completely. What is the capacity of the tank?",
        f"এটা টেংকী {num}/{den} ভৰ্তি। {litres} লিটাৰ যোগ কৰিলে ই সম্পূৰ্ণৰূপে ভৰে। টেংকীৰ ধাৰণক্ষমতা কিমান?",
        fmt(ans), wrongs_num(ans, [litres, -litres / 2, 20]),
        f"Empty part = 1 − {num}/{den} = {den-num}/{den}; capacity = {litres} × {den}/{den-num} = {fmt(ans)} litres.",
        f"খালী অংশ = ১ − {num}/{den} = {den-num}/{den}; ধাৰণক্ষমতা = {litres} × {den}/{den-num} = {as_num(fmt(ans))} লিটাৰ।",
        "arith_tank", [num, den, litres], SRC["arith_tank"])

# 11. Number series
series = [
    ([2, 6, 12, 20, 30], 42, "n(n+1)"),
    ([3, 8, 15, 24, 35], 48, "n² − 1"),
    ([5, 10, 20, 40, 80], 160, "each term doubles"),
    ([1, 4, 9, 16, 25], 36, "perfect squares"),
    ([2, 3, 5, 8, 12], 17, "differences 1, 2, 3, 4, 5"),
    ([7, 14, 28, 56, 112], 224, "each term doubles"),
]
for seq, ans, rule in series:
    add(rows,
        f"Find the next number in the series: {', '.join(map(str, seq))}, ?",
        f"শ্ৰেণীটোত পৰৱৰ্তী সংখ্যাটো নিৰ্ণয় কৰা: {', '.join(as_num(x) for x in seq)}, ?",
        ans, wrongs_num(ans, [seq[-1] - seq[-2], -(seq[-1] - seq[-2]), 2]),
        f"The pattern is {rule}; the next term is {ans}.",
        f"শৃংখলাটো {rule}; পৰৱৰ্তী পদ {as_num(ans)}।",
        "arith_series", [seq, ans], SRC["arith_series"])

# 12. Ranking
for n, r in [(40, 12), (35, 8), (50, 27), (60, 45), (25, 7), (48, 33)]:
    ans = n - r + 1
    add(rows,
        f"In a class of {n} students, Ritu is {ordinal(r)} from the top. What is her rank from the bottom?",
        f"{n} জন ছাত্ৰ-ছাত্ৰীৰ শ্ৰেণীত ৰিতু ওপৰৰ পৰা {r} তম। তলৰ পৰা তেওঁৰ স্থান কিমান?",
        ans, wrongs_num(ans, [2, -2, 1]),
        f"Rank from bottom = total − rank from top + 1 = {n} − {r} + 1 = {ans}.",
        f"তলৰ পৰা স্থান = মুঠ − ওপৰৰ পৰা স্থান + ১ = {n} − {r} + ১ = {as_num(ans)}।",
        "arith_rank", [n, r], SRC["arith_rank"])

# 13. Partnership
for a, b, total in [(6000, 4000, 5000), (8000, 12000, 10000), (15000, 10000, 12500), (9000, 6000, 7500), (12000, 18000, 15000), (5000, 7000, 6000)]:
    ans = total * a / (a + b)
    add(rows,
        f"A and B invest Rs {a} and Rs {b} for the same period and earn a profit of Rs {total}. What is A's share?",
        f"A আৰু B এ একে সময়ৰ বাবে Rs {a} আৰু Rs {b} বিনিয়োগ কৰি Rs {total} লাভ কৰে। A ৰ অংশ কিমান?",
        fmt(ans), wrongs_num(ans, [total - ans - ans if total - ans != ans else 500, 100, -100]),
        f"Profit is shared in the investment ratio {a}:{b}; A's share = {total} × {a}/{a+b} = Rs {fmt(ans)}.",
        f"লাভ {a}:{b} অনুপাতত ভাগ হয়; A ৰ অংশ = {total} × {a}/{a+b} = Rs {as_num(fmt(ans))}।",
        "arith_partnership", [a, b, total], SRC["arith_partnership"])

# 14. Mixture
for a, b, total in [(3, 2, 60), (5, 3, 80), (7, 4, 88), (2, 5, 63), (4, 1, 75), (5, 7, 96)]:
    ans = total * a / (a + b)
    add(rows,
        f"A vessel contains {total} litres of a milk-water mixture in the ratio {a}:{b}. How much milk is in it?",
        f"এটা পাত্ৰত {total} লিটাৰ দুধ-পানীৰ মিশ্ৰণ {a}:{b} অনুপাতত আছে। তাত কিমান দুধ আছে?",
        fmt(ans), wrongs_num(ans, [total - ans - ans if total - ans != ans else 5, -5, 10]),
        f"Milk = total × {a}/{a+b} = {total} × {a}/{a+b} = {fmt(ans)} litres.",
        f"দুধ = মুঠ × {a}/{a+b} = {total} × {a}/{a+b} = {as_num(fmt(ans))} লিটাৰ।",
        "arith_mixture", [a, b, total], SRC["arith_mixture"])

# 15. Pipes and cisterns
for x, y in [(6, 12), (8, 24), (10, 15), (4, 12), (9, 12), (12, 18)]:
    ans = x * y / (y - x)
    add(rows,
        f"A pipe fills a tank in {x} hours and a drain empties it in {y} hours. If both are opened together, in how many hours will the tank be full?",
        f"এটা নলে {x} ঘণ্টাত টেংকী ভৰ্তি কৰে আৰু এটা নিগৰি নলে {y} ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে কিমান ঘণ্টাত টেংকী ভৰিব?",
        fmt(ans), wrongs_num(ans, [1, -1, 2]),
        f"Net filling in 1 hour = 1/{x} − 1/{y} = {y-x}/{x*y}; time = {x*y}/{y-x} = {fmt(ans)} hours.",
        f"১ ঘণ্টাত নেট ভৰা = ১/{x} − ১/{y} = {y-x}/{x*y}; সময় = {x*y}/{y-x} = {as_num(fmt(ans))} ঘণ্টা।",
        "arith_pipes", [x, y], SRC["arith_pipes"])

# 16. Boats and streams
for d, u in [(18, 12), (20, 10), (24, 16), (15, 9), (22, 14), (16, 8)]:
    ans = (d + u) / 2
    add(rows,
        f"A boat goes {d} km/h downstream and {u} km/h upstream. What is its speed in still water?",
        f"এখন নাওৱে সোঁতৰ সৈতে {d} km/h আৰু সোঁতৰ বিৰুদ্ধে {u} km/h গতি কৰে। স্থিৰ পানীত তাৰ গতি কিমান?",
        fmt(ans), wrongs_num(ans, [2, -2, 1]),
        f"Speed in still water = (downstream + upstream) ÷ 2 = ({d}+{u}) ÷ 2 = {fmt(ans)} km/h.",
        f"স্থিৰ পানীত গতি = (সোঁতৰ সৈতে + সোঁতৰ বিৰুদ্ধে) ÷ ২ = ({d}+{u}) ÷ ২ = {as_num(fmt(ans))} km/h।",
        "arith_boat", [d, u], SRC["arith_boat"])

# 17. Largest fraction
fractions = [
    ("1/2", "2/3", "3/5", "5/8", "2/3"),
    ("3/4", "5/6", "7/12", "2/3", "5/6"),
    ("4/5", "7/10", "9/20", "3/4", "4/5"),
    ("5/8", "3/4", "7/12", "2/3", "3/4"),
    ("2/5", "3/7", "4/9", "5/11", "5/11"),
    ("7/9", "5/6", "11/12", "3/4", "11/12"),
]
for a, b, c, d, ans in fractions:
    add(rows,
        f"Which is the largest fraction: {a}, {b}, {c} or {d}?",
        f"কোনটো আটাইতকৈ ডাঙৰ ভগ্নাংশ: {as_num(a)}, {as_num(b)}, {as_num(c)} নে {as_num(d)}?",
        ans, [x for x in (a, b, c, d) if x != ans],
        f"Converting to decimals gives {a}≈{eval(a):.3f}, {b}≈{eval(b):.3f}, {c}≈{eval(c):.3f}, {d}≈{eval(d):.3f}; the largest is {ans}.",
        f"দশমিকলৈ ৰূপান্তৰ কৰিলে {as_num(a)}≈{as_num(f'{eval(a):.3f}')}, {as_num(b)}≈{as_num(f'{eval(b):.3f}')}, {as_num(c)}≈{as_num(f'{eval(c):.3f}')}, {as_num(d)}≈{as_num(f'{eval(d):.3f}')}; আটাইতকৈ ডাঙৰ {as_num(ans)}।",
        "arith_fraction", [a, b, c, d], SRC["arith_fraction"])

# 18. Number analogy
for a, b, c in [(4, 20, 7), (6, 42, 9), (5, 35, 8), (9, 72, 11), (3, 21, 6), (8, 64, 12)]:
    ans = c * (b // a)
    add(rows,
        f"Find the missing number: {a} : {b} :: {c} : ?",
        f"অনুপস্থিত সংখ্যাটো নিৰ্ণয় কৰা: {a} : {b} :: {c} : ?",
        ans, wrongs_num(ans, [a, -a, c]),
        f"The relation is ×{b//a}; so {c} × {b//a} = {ans}.",
        f"সম্পৰ্ক ×{b//a}; গতিকে {c} × {b//a} = {as_num(ans)}।",
        "arith_analogy", [a, b, c], SRC["arith_analogy"])

# 19. Alphabet series
alpha = [
    (["A", "C", "E", "G"], "I", 2),
    (["B", "D", "F", "H"], "J", 2),
    (["C", "F", "I", "L"], "O", 3),
    (["A", "D", "G", "J"], "M", 3),
    (["Z", "X", "V", "T"], "R", -2),
    (["B", "E", "H", "K"], "N", 3),
]
for seq, ans, step in alpha:
    wrongs = [chr(ord(ans) + 1), chr(ord(ans) - 1), chr(ord(ans) + 2)]
    add(rows,
        f"Find the next letter in the series: {', '.join(seq)}, ?",
        f"শৃংখলাটোত পৰৱৰ্তী আখৰটো নিৰ্ণয় কৰা: {', '.join(seq)}, ?",
        ans, wrongs,
        f"Each letter moves {step:+d} place(s); after {seq[-1]} the next letter is {ans}.",
        f"প্ৰতিটো আখৰ {step:+d} ঠাই আগবাঢ়ে; {seq[-1]} ৰ পিছত পৰৱৰ্তী আখৰ {ans}।",
        "arith_alpha", [seq, ans], SRC["arith_alpha"])

# 20. Data interpretation average
for nums in [(12, 18, 24, 30, 36), (45, 50, 55, 60, 65), (8, 12, 16, 20, 24), (70, 75, 80, 85, 90), (15, 25, 35, 45, 55), (22, 28, 34, 40, 46)]:
    ans = sum(nums) / 5
    add(rows,
        f"The daily sales of a shop for five days were {nums[0]}, {nums[1]}, {nums[2]}, {nums[3]} and {nums[4]}. What was the average daily sale?",
        f"এখন দোকানৰ পাঁচ দিনৰ দৈনিক বিক্ৰী {nums[0]}, {nums[1]}, {nums[2]}, {nums[3]} আৰু {nums[4]} আছিল। দৈনিক গড় বিক্ৰী কিমান আছিল?",
        fmt(ans), wrongs_num(ans, [5, -5, 10]),
        f"Average = total ÷ 5 = {sum(nums)} ÷ 5 = {fmt(ans)}.",
        f"গড় = মুঠ ÷ ৫ = {sum(nums)} ÷ ৫ = {as_num(fmt(ans))}।",
        "arith_data", list(nums), SRC["arith_data"])

write_bank("arithmetic-reasoning", rows)
