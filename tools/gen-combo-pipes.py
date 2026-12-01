#!/usr/bin/env python3
"""Pipes & Cisterns bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd, isqrt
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


# 1. Fill pipe and drain pipe (sample family)
for a, b in [(18, 30), (24, 40), (30, 50), (36, 54), (40, 72), (45, 90)]:
    v = Fraction(a * b, b - a)
    put(f"Pipe A fills a tank in {a} hours and pipe B empties it in {b} hours. If both are opened together, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে আৰু B নলে {b} ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_empty", [a, b]),
        f"Net filling per hour = 1/{a} - 1/{b} = {num_str(Fraction(1,a)-Fraction(1,b))}; time = {num_str(v)} hours.",
        f"ঘণ্টাত নিট ভৰণ = 1/{a} - 1/{b} = {num_str(Fraction(1,a)-Fraction(1,b))}; সময় = {num_str(v)} ঘণ্টা।")

# 2. Two fill pipes
for a, b in [(28, 42), (36, 45), (48, 80), (54, 90), (60, 120), (72, 120)]:
    v = Fraction(a * b, a + b)
    put(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. If both are opened together, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰে। দুয়ো একেলগে খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_fill_together", [a, b]),
        f"One hour's filling = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; time = {num_str(v)} hours.",
        f"এঘণ্টাত ভৰণ = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; সময় = {num_str(v)} ঘণ্টা।")

# 3. Three fill pipes
for a, b, c in [(24, 36, 72), (30, 45, 90), (36, 54, 108), (28, 42, 84), (40, 60, 120), (45, 60, 180)]:
    v = Fraction(a * b * c, a * b + a * c + b * c)
    put(f"Three pipes fill a tank in {a}, {b} and {c} hours respectively. Working together, how long will they take?",
        f"তিনিটা নলে ক্ৰমে {a}, {b} আৰু {c} ঘণ্টাত টেংকি ভৰে। একেলগে কিমান সময় লাগিব?",
        v, ("pipe_three_fill", [a, b, c]),
        f"One hour's filling = 1/{a} + 1/{b} + 1/{c}; time = {num_str(v)} hours.",
        f"এঘণ্টাত ভৰণ = 1/{a} + 1/{b} + 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 4. Two fill, one drain
for a, b, c in [(20, 30, 60), (24, 36, 72), (30, 45, 90), (36, 54, 108), (40, 60, 120), (45, 60, 180)]:
    v = 1 / (Fraction(1, a) + Fraction(1, b) - Fraction(1, c))
    put(f"Pipes A and B fill a tank in {a} and {b} hours, while pipe C empties it in {c} hours. If all three are opened, how long will the tank take to fill?",
        f"A আৰু B নলে {a} আৰু {b} ঘণ্টাত টেংকি ভৰে, C নলে {c} ঘণ্টাত খালী কৰে। তিনিও খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_two_fill_one_drain", [a, b, c]),
        f"Net rate = 1/{a} + 1/{b} - 1/{c}; time = {num_str(v)} hours.",
        f"নিট হাৰ = 1/{a} + 1/{b} - 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 5. Second pipe opened later
for a, b, x in [(20, 30, 5), (24, 36, 6), (30, 45, 10), (36, 54, 9), (40, 60, 10), (45, 90, 15)]:
    v = Fraction(x) + (1 - Fraction(x, a)) / (Fraction(1, a) + Fraction(1, b))
    put(f"Pipe A fills a tank in {a} hours. It is opened alone for {x} hours, then pipe B (which alone takes {b} hours) is also opened. Find the total time to fill the tank.",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে। {x} ঘণ্টা অকলে চলাৰ পিছত আৰু B নল (অকলে {b} ঘণ্টা লয়) খোলা হয়। টেংকি ভৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("pipe_remaining", [a, b, x]),
        f"Work in {x} h = {x}/{a}; remaining = 1 - {x}/{a}; combined rate = 1/{a} + 1/{b}; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ কাম = {x}/{a}; বাকী = 1 - {x}/{a}; মুঠ হাৰ = 1/{a} + 1/{b}; মুঠ = {num_str(v)} ঘণ্টা।")

# 6. One pipe closed
for a, b, x in [(20, 30, 8), (24, 36, 9), (30, 45, 12), (36, 54, 12), (40, 60, 15), (45, 90, 18)]:
    v = Fraction(x) + (1 - Fraction(x) * (Fraction(1, a) + Fraction(1, b))) / Fraction(1, b)
    put(f"Pipes A and B fill a tank in {a} and {b} hours. Both are opened for {x} hours, then A is closed. How long in total will the tank take to fill?",
        f"A আৰু B নলে {a} আৰু {b} ঘণ্টাত টেংকি ভৰে। {x} ঘণ্টা দুয়ো খোলাৰ পিছত A বন্ধ কৰা হয়। মুঠতে কিমান সময় লাগিব?",
        v, ("pipe_leave", [a, b, x]),
        f"Work in {x} h = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; remaining is filled by B; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ কাম = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; বাকী B য়ে ভৰায়; মুঠ = {num_str(v)} ঘণ্টা।")

# 7. Capacity and rate
for V, R in [(500, 30), (720, 45), (840, 48), (960, 54), (1080, 60), (1200, 75)]:
    v = Fraction(V, R)
    put(f"A pipe fills {R} litres per minute. How long will it take to fill a tank of {V} litres?",
        f"এটা নলে মিনিটত {R} লিটাৰ ভৰায়। {V} লিটাৰৰ টেংকি ভৰিবলৈ কিমান মিনিট লাগিব?",
        v, ("pipe_capacity", [V, R]),
        f"Time = {V} / {R} = {num_str(v)} minutes.",
        f"সময় = {V} / {R} = {num_str(v)} মিনিট।")

# 8. Efficiency multiple
for k, t in [(2, 18), (3, 24), (4, 30), (5, 36), (6, 42), (8, 45)]:
    v = Fraction(t * (k + 1), k)
    put(f"Pipe A is {k} times as fast as pipe B. Together they fill a tank in {t} hours. How long would A alone take?",
        f"A নল B নলতকৈ {k} গুণ বেগী। একেলগে {t} ঘণ্টাত টেংকি ভৰে। A অকলে কিমান সময় ল'ব?",
        v, ("pipe_efficiency", [k, t]),
        f"Together = {k+1} parts in {t} h; A's {k} parts take {t} x ({k}+1)/{k} = {num_str(v)} hours.",
        f"একেলগে {t} ঘণ্টাত {k+1} অংশ; A ৰ {k} অংশই {t} x ({k}+1)/{k} = {num_str(v)} ঘণ্টা ল'ব।")

# 9. Half tank
for a in [18, 22, 26, 30, 34, 38]:
    v = Fraction(a, 2)
    put(f"A pipe fills a tank in {a} hours. How long will it take to fill half the tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। আধা টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_half", [a]),
        f"Half tank time = {a} / 2 = {num_str(v)} hours.",
        f"আধা টেংকিৰ সময় = {a} / 2 = {num_str(v)} ঘণ্টা।")

# 10. One fill, two drains
for a, b, c in [(12, 36, 72), (15, 45, 90), (18, 54, 108), (20, 60, 120), (24, 72, 144), (30, 90, 180)]:
    v = 1 / (Fraction(1, a) - Fraction(1, b) - Fraction(1, c))
    put(f"Pipe A fills a tank in {a} hours, while pipes B and C empty it in {b} and {c} hours. If all three are opened, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে, B আৰু C নলে {b} আৰু {c} ঘণ্টাত খালী কৰে। তিনিও খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_two_drains", [a, b, c]),
        f"Net rate = 1/{a} - 1/{b} - 1/{c}; time = {num_str(v)} hours.",
        f"নিট হাৰ = 1/{a} - 1/{b} - 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 11. Percent filled
for a, x in [(20, 5), (24, 6), (30, 8), (36, 9), (40, 15), (45, 18)]:
    v = Fraction(x * 100, a)
    put(f"A pipe fills a tank in {a} hours. What percentage of the tank is filled in {x} hours?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। {x} ঘণ্টাত টেংকিৰ কিমান শতাংশ ভৰিব?",
        v, ("pipe_percent", [a, x]),
        f"Fraction filled = {x}/{a}; percentage = {num_str(v)}%.",
        f"ভৰা অংশ = {x}/{a}; শতাংশ = {num_str(v)}%।", pct=True)

# 12. Rate ratio
for a, b in [(28, 42), (30, 50), (36, 45), (40, 72), (48, 84), (54, 90)]:
    ans = ratio(b, a)
    rput(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. Find the ratio of their filling rates.",
         f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰায়। সিহঁতৰ ভৰণ হাৰৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a + 1), ratio(b + 1, a), ratio(a + b, b)], ("pipe_ratio", [a, b]),
         f"Rate ratio = 1/{a} : 1/{b} = {b} : {a} = {ans}.",
         f"হাৰৰ অনুপাত = 1/{a} : 1/{b} = {b} : {a} = {ans}।")

# 13. Alternate hours
for a, b in [(20, 60), (24, 72), (30, 90), (21, 42), (27, 54), (33, 66)]:
    v = Fraction(2 * a * b, a + b)
    put(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. They are opened alternately for one hour each, starting with A. How long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰায়। A ৰ পৰা আৰম্ভ কৰি এঘণ্টা এঘণ্টাকৈ পাল পাতি খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_alternate", [a, b]),
        f"Two hours' filling = 1/{a} + 1/{b}; time = 2 / (1/{a} + 1/{b}) = {num_str(v)} hours.",
        f"দুঘণ্টাৰ ভৰণ = 1/{a} + 1/{b}; সময় = 2 / (1/{a} + 1/{b}) = {num_str(v)} ঘণ্টা।")

# 14. Leak / waste
for a, t in [(20, 30), (24, 36), (30, 45), (36, 60), (40, 60), (45, 72)]:
    v = Fraction(a * t, t - a)
    put(f"A pipe fills a tank in {a} hours, but due to a leak it takes {t} hours. How long would the leak alone take to empty the full tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়, কিন্তু লিকৰ বাবে {t} ঘণ্টা লাগে। লিকে অকলে ভৰা টেংকি কিমান সময়ত খালী কৰিব?",
        v, ("pipe_waste", [a, t]),
        f"Leak rate = 1/{a} - 1/{t}; leak alone = {num_str(v)} hours.",
        f"লিকৰ হাৰ = 1/{a} - 1/{t}; লিক অকলে = {num_str(v)} ঘণ্টা।")

# 15. Open together, then drain closed
for a, b, x in [(20, 40, 6), (24, 48, 8), (30, 60, 10), (36, 72, 12), (40, 80, 10), (45, 90, 15)]:
    v = Fraction(x) + (1 - Fraction(x) * (Fraction(1, a) - Fraction(1, b))) / Fraction(1, a)
    put(f"Pipe A fills a tank in {a} hours and pipe B empties it in {b} hours. Both are opened for {x} hours, then B is closed. Find the total time to fill the tank.",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে আৰু B নলে {b} ঘণ্টাত খালী কৰে। {x} ঘণ্টা দুয়ো খোলাৰ পিছত B বন্ধ কৰা হয়। টেংকি ভৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("pipe_open_close", [a, b, x]),
        f"Net work in {x} h = {num_str(Fraction(x)*(Fraction(1,a)-Fraction(1,b)))}; remaining is filled by A; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ নিট কাম = {num_str(Fraction(x)*(Fraction(1,a)-Fraction(1,b)))}; বাকী A য়ে ভৰায়; মুঠ = {num_str(v)} ঘণ্টা।")

# 16. Three pipes, half tank
for a, b, c in [(24, 36, 72), (30, 45, 90), (36, 54, 108), (28, 42, 84), (40, 60, 120), (45, 60, 180)]:
    full = Fraction(a * b * c, a * b + a * c + b * c)
    v = full / 2
    put(f"Three pipes fill a tank in {a}, {b} and {c} hours. Working together, how long will they take to fill half the tank?",
        f"তিনিটা নলে {a}, {b} আৰু {c} ঘণ্টাত টেংকি ভৰায়। একেলগে আধা টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_three_half", [a, b, c]),
        f"Full time = {num_str(full)} hours; half = {num_str(v)} hours.",
        f"পূৰ্ণ সময় = {num_str(full)} ঘণ্টা; আধা = {num_str(v)} ঘণ্টা।")

# 17. Two tanks
for V1, V2, R1, R2 in [(600, 900, 25, 50), (720, 1080, 30, 60), (800, 1200, 35, 65), (900, 1500, 40, 85), (1000, 1600, 45, 75), (1200, 1800, 50, 70)]:
    v = Fraction(V1 + V2, R1 + R2)
    put(f"Pipe A fills a {V1}-litre tank at {R1} litres per minute, and pipe B fills a {V2}-litre tank at {R2} litres per minute. If both start together, in how many minutes will both tanks be full?",
        f"A নলে মিনিটত {R1} লিটাৰ হাৰে {V1} লিটাৰৰ টেংকি ভৰায়, B নলে মিনিটত {R2} লিটাৰ হাৰে {V2} লিটাৰৰ টেংকি ভৰায়। দুয়ো একেলগে আৰম্ভ কৰিলে কিমান মিনিটত দুয়ো টেংকি ভৰিব?",
        v, ("pipe_two_tanks", [V1, V2, R1, R2]),
        f"Total water = {V1+V2} L; total rate = {R1+R2} L/min; time = {num_str(v)} minutes.",
        f"মুঠ পানী = {V1+V2} লিটাৰ; মুঠ হাৰ = {R1+R2} লিটাৰ/মিনিট; সময় = {num_str(v)} মিনিট।")

# 18. One pipe takes x hours less
for x, t in [(5, 6), (8, 7.5), (4, 3.75), (4, 4.8), (9, 6), (20, 7.5)]:
    s = Fraction(str(t))
    Bcoef = -(Fraction(x) + 2 * s)
    Ccoef = s * x
    D = Bcoef * Bcoef - 4 * Ccoef
    rn, rd = isqrt(D.numerator), isqrt(D.denominator)
    assert rn * rn == D.numerator and rd * rd == D.denominator, (x, t, D)
    v = (-Bcoef + Fraction(rn, rd)) / 2
    put(f"Pipe A takes {x} hours less than pipe B to fill a tank. Together they fill it in {t} hours. How long does B alone take?",
        f"A নলে B নলতকৈ {x} ঘণ্টা কম সময় লয়। একেলগে {t} ঘণ্টাত টেংকি ভৰে। B অকলে কিমান সময় ল'ব?",
        v, ("pipe_time_diff", [x, t]),
        f"Let B take b hours; 1/(b-{x}) + 1/b = 1/{t}; solving gives b = {num_str(v)} hours.",
        f"B য়ে b ঘণ্টা লয় ধৰা হওক; 1/(b-{x}) + 1/b = 1/{t}; সমাধান b = {num_str(v)} ঘণ্টা।")

# 19. Rate from capacity and time
for V, t in [(480, 8), (600, 12), (720, 9), (900, 15), (1080, 18), (1260, 21)]:
    v = Fraction(V, t)
    put(f"A pipe fills a {V}-litre tank in {t} minutes. Find its rate in litres per minute.",
        f"এটা নলে {t} মিনিটত {V} লিটাৰৰ টেংকি ভৰায়। ইয়াৰ হাৰ প্ৰতি মিনিটত কিমান লিটাৰ নিৰ্ণয় কৰা।",
        v, ("pipe_rate", [V, t]),
        f"Rate = {V} / {t} = {num_str(v)} litres per minute.",
        f"হাৰ = {V} / {t} = {num_str(v)} লিটাৰ প্ৰতি মিনিট।")

# 20. Three-quarter tank
for a in [24, 28, 32, 36, 40, 44]:
    v = Fraction(3 * a, 4)
    put(f"A pipe fills a tank in {a} hours. How long will it take to fill three-quarters of the tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। টেংকিৰ তিনি-চতুৰ্থাংশ ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_three_quarter", [a]),
        f"Three-quarter time = 3 x {a} / 4 = {num_str(v)} hours.",
        f"তিনি-চতুৰ্থাংশ সময় = 3 x {a} / 4 = {num_str(v)} ঘণ্টা।")

write_bank("pipes-cisterns", rows)
