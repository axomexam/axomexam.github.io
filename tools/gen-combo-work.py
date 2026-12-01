#!/usr/bin/env python3
"""Work & Wages bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd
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


# 1. Together days (sample family)
for a, b in [(24, 72), (30, 60), (36, 108), (40, 120), (45, 90), (48, 144)]:
    v = Fraction(a * b, a + b)
    put(f"A completes a job in {a} days; B completes the same job in {b} days. If they work together, how many days will the job take?",
        f"A য়ে এটা কাম {a} দিনত আৰু B য়ে একেই কাম {b} দিনত সম্পূৰ্ণ কৰে। একেলগে কাম কৰিলে কিমান দিনত সম্পূৰ্ণ হ'ব?",
        v, ("work_together", [a, b]),
        f"One day's work = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; time = {num_str(v)} days.",
        f"এদিনৰ কাম = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; সময় = {num_str(v)} দিন।")

# 2. B alone
for t, a in [(8, 12), (10, 15), (12, 20), (9, 12), (15, 20), (18, 24)]:
    v = Fraction(a * t, a - t)
    put(f"A and B together can do a work in {t} days. A alone can do it in {a} days. How long will B alone take?",
        f"A আৰু B একেলগে {t} দিনত কাম কৰিব পাৰে। A অকলে {a} দিনত কৰিব পাৰে। B অকলে কিমান দিনত কৰিব?",
        v, ("work_alone", [t, a]),
        f"B's one day = 1/{t} - 1/{a} = {num_str(Fraction(1,t)-Fraction(1,a))}; B alone = {num_str(v)} days.",
        f"B ৰ এদিন = 1/{t} - 1/{a} = {num_str(Fraction(1,t)-Fraction(1,a))}; B অকলে = {num_str(v)} দিন।")

# 3. Three together
for a, b, c in [(18, 27, 54), (22, 33, 66), (24, 36, 72), (15, 30, 30), (28, 42, 84), (30, 45, 90)]:
    v = Fraction(a * b * c, a * b + a * c + b * c)
    put(f"A, B and C can do a work in {a}, {b} and {c} days respectively. Working together, in how many days will they finish it?",
        f"A, B আৰু C য়ে ক্ৰমে {a}, {b} আৰু {c} দিনত এটা কাম কৰিব পাৰে। একেলগে কিমান দিনত শেষ কৰিব?",
        v, ("work_three", [a, b, c]),
        f"One day's work = 1/{a} + 1/{b} + 1/{c}; time = {num_str(v)} days.",
        f"এদিনৰ কাম = 1/{a} + 1/{b} + 1/{c}; সময় = {num_str(v)} দিন।")

# 4. Remaining work done by B
for a, x, b in [(18, 6, 24), (24, 8, 36), (30, 10, 45), (36, 12, 48), (42, 14, 56), (50, 20, 75)]:
    v = Fraction(b * (a - x), a)
    put(f"A can do a work in {a} days. He works for {x} days and leaves. B alone can do the work in {b} days. In how many days will B finish the remaining work?",
        f"A য়ে {a} দিনত কাম কৰিব পাৰে। {x} দিন কাম কৰি তেওঁ যায়। B অকলে {b} দিনত কাম কৰিব পাৰে। বাকী কাম B য়ে কিমান দিনত শেষ কৰিব?",
        v, ("work_days_remaining", [a, x, b]),
        f"Work done = {x}/{a}; remaining = 1 - {x}/{a}; B's time = {b} x (1 - {x}/{a}) = {num_str(v)} days.",
        f"কাম = {x}/{a}; বাকী = 1 - {x}/{a}; B ৰ সময় = {b} x (1 - {x}/{a}) = {num_str(v)} দিন।")

# 5. Efficiency percent
for p, t in [(30, 15), (45, 12), (60, 10), (75, 8), (120, 6), (150, 5)]:
    v = Fraction(t * (100 + p), 100)
    put(f"A is {p}% more efficient than B. A alone takes {t} days. How long will B alone take?",
        f"A, B তকৈ {p}% বেছি দক্ষ। A অকলে {t} দিন লয়। B অকলে কিমান দিন ল'ব?",
        v, ("work_ratio_efficiency", [p, t]),
        f"B's time = {t} x (100 + {p}) / 100 = {num_str(v)} days.",
        f"B ৰ সময় = {t} x (100 + {p}) / 100 = {num_str(v)} দিন।")

# 6. Wages shared by work rate
for a, b, W in [(12, 18, 15000), (15, 20, 21000), (18, 27, 27000), (20, 30, 30000), (24, 36, 36000), (30, 45, 45000)]:
    v = Fraction(W * b, a + b)
    put(f"A and B can do a work in {a} and {b} days. They work together and receive Rs {W}. Find A's share.",
        f"A আৰু B য়ে {a} আৰু {b} দিনত কাম কৰিব পাৰে। একেলগে কাম কৰি {W} টকা পায়। A ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("work_wages", [a, b, W]),
        f"Work ratio = 1/{a} : 1/{b} = {b} : {a}; A's share = ({b} / {a+b}) x {W} = Rs {num_str(v)}.",
        f"কামৰ অনুপাত = 1/{a} : 1/{b} = {b} : {a}; A ৰ অংশ = ({b} / {a+b}) x {W} = {num_str(v)} টকা।", money=True)

# 7. Men needed
for M1, D1, D2 in [(18, 12, 8), (12, 20, 15), (15, 16, 12), (9, 24, 18), (21, 10, 14), (24, 12, 9)]:
    v = Fraction(M1 * D1, D2)
    put(f"{M1} men can do a work in {D1} days. How many men are needed to do it in {D2} days?",
        f"{M1} জন মানুহে {D1} দিনত কাম কৰিব পাৰে। {D2} দিনত কৰিবলৈ কিমান মানুহ লাগিব?",
        v, ("work_more_men", [M1, D1, D2]),
        f"Men x days is constant: {M1} x {D1} = M x {D2}; M = {num_str(v)}.",
        f"মানুহ x দিন স্থিৰ: {M1} x {D1} = M x {D2}; M = {num_str(v)}।")

# 8. Alternate days
for a, b in [(20, 60), (24, 72), (30, 90), (21, 42), (27, 54), (33, 66)]:
    v = Fraction(2 * a * b, a + b)
    put(f"A alone can do a work in {a} days and B alone in {b} days. They work on alternate days, starting with A. In how many days will the work be finished?",
        f"A অকলে {a} দিনত আৰু B অকলে {b} দিনত কাম কৰিব পাৰে। A ৰ পৰা আৰম্ভ কৰি এদিন এজনে কাম কৰিলে কিমান দিনত শেষ হ'ব?",
        v, ("work_alternate", [a, b]),
        f"Two days' work = 1/{a} + 1/{b}; time = 2 / (1/{a} + 1/{b}) = {num_str(v)} days.",
        f"দুদিনৰ কাম = 1/{a} + 1/{b}; সময় = 2 / (1/{a} + 1/{b}) = {num_str(v)} দিন।")

# 9. A leaves, B finishes
for t, x, y in [(15, 5, 20), (18, 6, 24), (20, 4, 30), (24, 8, 36), (30, 10, 45), (36, 12, 54)]:
    v = Fraction(y * t, t - x)
    put(f"A and B together can do a work in {t} days. They work together for {x} days, then A leaves and B finishes the work in {y} more days. How long would B alone take?",
        f"A আৰু B একেলগে {t} দিনত কাম কৰিব পাৰে। {x} দিন একেলগে কাম কৰি A য়ে এৰি যায় আৰু B য়ে {y} দিনত বাকী কাম শেষ কৰে। B অকলে কিমান দিন ল'ব?",
        v, ("work_leave", [t, x, y]),
        f"Work in {x} days = {x}/{t}; remaining = 1 - {x}/{t}; B alone = {y} / (1 - {x}/{t}) = {num_str(v)} days.",
        f"{x} দিনৰ কাম = {x}/{t}; বাকী = 1 - {x}/{t}; B অকলে = {y} / (1 - {x}/{t}) = {num_str(v)} দিন।")

# 10. Efficiency ratio, A alone
for a, b, t in [(3, 5, 12), (5, 7, 20), (7, 9, 30), (4, 7, 24), (8, 11, 18), (9, 13, 27)]:
    v = Fraction(t * (a + b), a)
    put(f"A and B work with efficiencies in the ratio {a} : {b}. Together they finish a work in {t} days. How long would A alone take?",
        f"A আৰু B ৰ দক্ষতা {a} : {b} অনুপাতত আছে। একেলগে {t} দিনত কাম শেষ কৰে। A অকলে কিমান দিন ল'ব?",
        v, ("work_efficiency_ratio", [a, b, t]),
        f"Together = {a+b} parts in {t} days; A's {a} parts take {t} x {a+b} / {a} = {num_str(v)} days.",
        f"একেলগে {t} দিনত {a+b} অংশ; A ৰ {a} অংশই {t} x {a+b} / {a} = {num_str(v)} দিন ল'ব।")

# 11. Days with more men
for M1, D1, M2 in [(16, 15, 10), (20, 18, 12), (14, 25, 10), (22, 12, 8), (25, 16, 20), (28, 15, 21)]:
    v = Fraction(M1 * D1, M2)
    put(f"{M1} men can do a work in {D1} days. How many days will {M2} men take?",
        f"{M1} জন মানুহে {D1} দিনত কাম কৰিব পাৰে। {M2} জনে কিমান দিন ল'ব?",
        v, ("work_men_days", [M1, D1, M2]),
        f"Men x days is constant: {M1} x {D1} = {M2} x D; D = {num_str(v)} days.",
        f"মানুহ x দিন স্থিৰ: {M1} x {D1} = {M2} x D; D = {num_str(v)} দিন।")

# 12. Three-way wage share, A
for a, b, c, W in [(15, 30, 45, 33000), (18, 36, 54, 39600), (20, 45, 60, 48000),
                    (24, 40, 60, 56000), (14, 21, 42, 42000), (16, 24, 48, 48000)]:
    total_rate = Fraction(1, a) + Fraction(1, b) + Fraction(1, c)
    v = Fraction(W) * (Fraction(1, a) / total_rate)
    put(f"A, B and C alone can do a work in {a}, {b} and {c} days. Together they receive Rs {W}. Find A's share.",
        f"A, B আৰু C অকলে {a}, {b} আৰু {c} দিনত কাম কৰিব পাৰে। একেলগে {W} টকা পায়। A ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("work_wages_three", [a, b, c, W]),
        f"Rate ratio = 1/{a} : 1/{b} : 1/{c}; A's share = Rs {num_str(v)}.",
        f"হাৰৰ অনুপাত = 1/{a} : 1/{b} : 1/{c}; A ৰ অংশ = {num_str(v)} টকা।", money=True)

# 13. Hours x days ratio
for h1, d1, h2, d2 in [(9, 18, 12, 15), (10, 24, 8, 20), (7, 24, 9, 14), (11, 18, 13, 12), (8, 27, 12, 15), (15, 16, 20, 9)]:
    ans = ratio(h1 * d1, h2 * d2)
    rput(f"A works {h1} hours a day for {d1} days and B works {h2} hours a day for {d2} days. Find the ratio of the work done by A and B.",
         f"A য়ে {d1} দিনত দিনে {h1} ঘণ্টা আৰু B য়ে {d2} দিনত দিনে {h2} ঘণ্টা কাম কৰে। A আৰু B ৰ কামৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(h1, h2), ratio(d1, d2), ratio(h1 * d2, h2 * d1), ratio(h2 * d2, h1 * d1)],
         ("work_hours_ratio", [h1, d1, h2, d2]),
         f"Work ratio = {h1} x {d1} : {h2} x {d2} = {h1*d1} : {h2*d2} = {ans}.",
         f"কামৰ অনুপাত = {h1} x {d1} : {h2} x {d2} = {h1*d1} : {h2*d2} = {ans}।")

# 14. Daily wage
for a, b, W, t in [(15, 20, 21000, 10), (18, 27, 27000, 12), (20, 30, 30000, 8), (24, 36, 36000, 12), (30, 45, 45000, 15), (12, 18, 15000, 5)]:
    v = Fraction(W * b, (a + b) * t)
    put(f"A and B together finish a work in {t} days and receive Rs {W}. A alone can do it in {a} days and B in {b} days. Find A's daily wage.",
        f"A আৰু B একেলগে {t} দিনত কাম শেষ কৰি {W} টকা পায়। A অকলে {a} দিনত আৰু B য়ে {b} দিনত কৰিব পাৰে। A ৰ দৈনিক মজুৰি নিৰ্ণয় কৰা।",
        v, ("work_wages_daily", [a, b, W, t]),
        f"A's share = {W} x {b} / {a+b} = {num_str(Fraction(W*b,a+b))}; daily = that / {t} = Rs {num_str(v)}.",
        f"A ৰ অংশ = {W} x {b} / {a+b} = {num_str(Fraction(W*b,a+b))}; দৈনিক = {t} ৰে হৰণ = {num_str(v)} টকা।", money=True)

# 15. Together then A leaves, total days
for a, b, x in [(15, 20, 5), (18, 24, 6), (20, 30, 8), (24, 36, 6), (30, 45, 10), (36, 54, 12)]:
    v = Fraction(x) + b * (1 - Fraction(x) * (Fraction(1, a) + Fraction(1, b)))
    put(f"A alone can do a work in {a} days and B alone in {b} days. They work together for {x} days, then A leaves. Find the total time taken to finish the work.",
        f"A অকলে {a} দিনত আৰু B অকলে {b} দিনত কাম কৰিব পাৰে। {x} দিন একেলগে কাম কৰি A য়ে এৰি যায়। কাম শেষ কৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("work_clock", [a, b, x]),
        f"Work in {x} days = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; remaining is finished by B; total = {num_str(v)} days.",
        f"{x} দিনৰ কাম = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; বাকী B য়ে শেষ কৰে; মুঠ = {num_str(v)} দিন।")

# 16. Three pairs, A alone
for a, b, c in [(18, 24, 36), (20, 30, 60), (24, 30, 40), (15, 20, 30), (28, 42, 84), (36, 45, 60)]:
    v = 2 / (Fraction(1, a) + Fraction(1, c) - Fraction(1, b))
    put(f"A and B together can do a work in {a} days, B and C in {b} days, and A and C in {c} days. How long will A alone take?",
        f"A আৰু B একেলগে {a} দিনত, B আৰু C য়ে {b} দিনত, A আৰু C য়ে {c} দিনত কাম কৰিব পাৰে। A অকলে কিমান দিন ল'ব?",
        v, ("work_three_alone", [a, b, c]),
        f"2 x A's rate = 1/{a} + 1/{c} - 1/{b}; A alone = {num_str(v)} days.",
        f"2 x A ৰ হাৰ = 1/{a} + 1/{c} - 1/{b}; A অকলে = {num_str(v)} দিন।")

# 17. A is k times as good
for k, t in [(2.5, 12), (3.5, 10), (4.5, 8), (5, 6), (6, 5), (7.5, 4)]:
    v = (Fraction(str(k)) + 1) * t
    put(f"A is {k} times as good a worker as B. Together they finish a work in {t} days. How long would B alone take?",
        f"A, B তকৈ {k} গুণ ভাল কাম কৰে। একেলগে {t} দিনত কাম শেষ কৰে। B অকলে কিমান দিন ল'ব?",
        v, ("work_more_days", [k, t]),
        f"Combined rate = {k} + 1 = {num_str(Fraction(str(k))+1)} times B; B alone = ({k} + 1) x {t} = {num_str(v)} days.",
        f"মুঠ হাৰ = {k} + 1 = {num_str(Fraction(str(k))+1)} গুণ B; B অকলে = ({k} + 1) x {t} = {num_str(v)} দিন।")

# 18. Remaining fraction
for a, b, x in [(18, 24, 6), (20, 30, 8), (24, 36, 6), (30, 45, 10), (36, 54, 12), (40, 60, 15)]:
    v = 1 - Fraction(x) * (Fraction(1, a) + Fraction(1, b))
    put(f"A alone can do a work in {a} days and B alone in {b} days. They work together for {x} days. What fraction of the work remains?",
        f"A অকলে {a} দিনত আৰু B অকলে {b} দিনত কাম কৰিব পাৰে। {x} দিন একেলগে কাম কৰিলে কিমান অংশ বাকী থাকিব?",
        v, ("work_remaining", [a, b, x]),
        f"Work done = {x} x (1/{a} + 1/{b}) = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; remaining = {num_str(v)}.",
        f"কাম = {x} x (1/{a} + 1/{b}) = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; বাকী = {num_str(v)}।")

# 19. Three-way wage share, C
for a, b, c, W in [(15, 30, 45, 33000), (18, 36, 54, 39600), (20, 45, 60, 48000),
                    (24, 40, 60, 56000), (14, 21, 42, 42000), (16, 24, 48, 48000)]:
    total_rate = Fraction(1, a) + Fraction(1, b) + Fraction(1, c)
    v = Fraction(W) * (Fraction(1, c) / total_rate)
    put(f"A, B and C alone can do a work in {a}, {b} and {c} days. Together they receive Rs {W}. Find C's share.",
        f"A, B আৰু C অকলে {a}, {b} আৰু {c} দিনত কাম কৰিব পাৰে। একেলগে {W} টকা পায়। C ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("work_wages_three_c", [a, b, c, W]),
        f"Rate ratio = 1/{a} : 1/{b} : 1/{c}; C's share = Rs {num_str(v)}.",
        f"হাৰৰ অনুপাত = 1/{a} : 1/{b} : 1/{c}; C ৰ অংশ = {num_str(v)} টকা।", money=True)

# 20. Efficiency ratio from times
for a, b in [(15, 20), (18, 27), (21, 35), (22, 33), (25, 40), (28, 49)]:
    ans = ratio(b, a)
    rput(f"A takes {a} days and B takes {b} days to do a work. Find the ratio of their efficiencies.",
         f"A য়ে {a} দিন আৰু B য়ে {b} দিনত এটা কাম কৰে। সিহঁতৰ দক্ষতাৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a + 1), ratio(b + 1, a), ratio(a + b, b)],
         ("work_time_ratio", [a, b]),
         f"Efficiency is inversely proportional to time: {b} : {a} = {ans}.",
         f"দক্ষতা সময়ৰ ব্যস্তানুপাতিক: {b} : {a} = {ans}।")

write_bank("work-wages", rows)
