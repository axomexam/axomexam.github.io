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
for a, b in [(12, 20), (10, 15), (8, 12), (6, 10), (15, 25), (9, 12)]:
    v = Fraction(a * b, b - a)
    put(f"Pipe A fills a tank in {a} hours and pipe B empties it in {b} hours. If both are opened together, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে আৰু B নলে {b} ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_empty", [a, b]),
        f"Net filling per hour = 1/{a} - 1/{b} = {num_str(Fraction(1,a)-Fraction(1,b))}; time = {num_str(v)} hours.",
        f"ঘণ্টাত নিট ভৰণ = 1/{a} - 1/{b} = {num_str(Fraction(1,a)-Fraction(1,b))}; সময় = {num_str(v)} ঘণ্টা।")

# 2. Two fill pipes
for a, b in [(6, 12), (10, 15), (12, 18), (8, 24), (15, 20), (9, 18)]:
    v = Fraction(a * b, a + b)
    put(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. If both are opened together, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰে। দুয়ো একেলগে খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_fill_together", [a, b]),
        f"One hour's filling = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; time = {num_str(v)} hours.",
        f"এঘণ্টাত ভৰণ = 1/{a} + 1/{b} = {num_str(Fraction(1,a)+Fraction(1,b))}; সময় = {num_str(v)} ঘণ্টা।")

# 3. Three fill pipes
for a, b, c in [(10, 15, 30), (12, 18, 36), (20, 30, 60), (12, 24, 24), (18, 36, 36), (15, 30, 30)]:
    v = Fraction(a * b * c, a * b + a * c + b * c)
    put(f"Three pipes fill a tank in {a}, {b} and {c} hours respectively. Working together, how long will they take?",
        f"তিনিটা নলে ক্ৰমে {a}, {b} আৰু {c} ঘণ্টাত টেংকি ভৰে। একেলগে কিমান সময় লাগিব?",
        v, ("pipe_three_fill", [a, b, c]),
        f"One hour's filling = 1/{a} + 1/{b} + 1/{c}; time = {num_str(v)} hours.",
        f"এঘণ্টাত ভৰণ = 1/{a} + 1/{b} + 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 4. Two fill, one drain
for a, b, c in [(10, 15, 30), (12, 18, 36), (8, 24, 12), (6, 12, 24), (15, 20, 60), (9, 18, 36)]:
    v = 1 / (Fraction(1, a) + Fraction(1, b) - Fraction(1, c))
    put(f"Pipes A and B fill a tank in {a} and {b} hours, while pipe C empties it in {c} hours. If all three are opened, how long will the tank take to fill?",
        f"A আৰু B নলে {a} আৰু {b} ঘণ্টাত টেংকি ভৰে, C নলে {c} ঘণ্টাত খালী কৰে। তিনিও খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_two_fill_one_drain", [a, b, c]),
        f"Net rate = 1/{a} + 1/{b} - 1/{c}; time = {num_str(v)} hours.",
        f"নিট হাৰ = 1/{a} + 1/{b} - 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 5. Second pipe opened later
for a, b, x in [(10, 15, 2), (12, 18, 3), (8, 12, 2), (15, 20, 5), (6, 9, 2), (20, 30, 4)]:
    v = Fraction(x) + (1 - Fraction(x, a)) / (Fraction(1, a) + Fraction(1, b))
    put(f"Pipe A fills a tank in {a} hours. It is opened alone for {x} hours, then pipe B (which alone takes {b} hours) is also opened. Find the total time to fill the tank.",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে। {x} ঘণ্টা অকলে চলাৰ পিছত আৰু B নল (অকলে {b} ঘণ্টা লয়) খোলা হয়। টেংকি ভৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("pipe_remaining", [a, b, x]),
        f"Work in {x} h = {x}/{a}; remaining = 1 - {x}/{a}; combined rate = 1/{a} + 1/{b}; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ কাম = {x}/{a}; বাকী = 1 - {x}/{a}; মুঠ হাৰ = 1/{a} + 1/{b}; মুঠ = {num_str(v)} ঘণ্টা।")

# 6. One pipe closed
for a, b, x in [(10, 15, 3), (12, 18, 4), (8, 12, 2), (15, 20, 5), (6, 9, 2), (20, 30, 6)]:
    v = Fraction(x) + (1 - Fraction(x) * (Fraction(1, a) + Fraction(1, b))) / Fraction(1, b)
    put(f"Pipes A and B fill a tank in {a} and {b} hours. Both are opened for {x} hours, then A is closed. How long in total will the tank take to fill?",
        f"A আৰু B নলে {a} আৰু {b} ঘণ্টাত টেংকি ভৰে। {x} ঘণ্টা দুয়ো খোলাৰ পিছত A বন্ধ কৰা হয়। মুঠতে কিমান সময় লাগিব?",
        v, ("pipe_leave", [a, b, x]),
        f"Work in {x} h = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; remaining is filled by B; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ কাম = {num_str(Fraction(x)*(Fraction(1,a)+Fraction(1,b)))}; বাকী B য়ে ভৰায়; মুঠ = {num_str(v)} ঘণ্টা।")

# 7. Capacity and rate
for V, R in [(120, 15), (200, 25), (360, 18), (500, 20), (750, 30), (900, 45)]:
    v = Fraction(V, R)
    put(f"A pipe fills {R} litres per minute. How long will it take to fill a tank of {V} litres?",
        f"এটা নলে মিনিটত {R} লিটাৰ ভৰায়। {V} লিটাৰৰ টেংকি ভৰিবলৈ কিমান মিনিট লাগিব?",
        v, ("pipe_capacity", [V, R]),
        f"Time = {V} / {R} = {num_str(v)} minutes.",
        f"সময় = {V} / {R} = {num_str(v)} মিনিট।")

# 8. Efficiency multiple
for k, t in [(2, 6), (3, 12), (4, 10), (5, 12), (2, 15), (5, 15)]:
    v = Fraction(t * (k + 1), k)
    put(f"Pipe A is {k} times as fast as pipe B. Together they fill a tank in {t} hours. How long would A alone take?",
        f"A নল B নলতকৈ {k} গুণ বেগী। একেলগে {t} ঘণ্টাত টেংকি ভৰে। A অকলে কিমান সময় ল'ব?",
        v, ("pipe_efficiency", [k, t]),
        f"Together = {k+1} parts in {t} h; A's {k} parts take {t} x ({k}+1)/{k} = {num_str(v)} hours.",
        f"একেলগে {t} ঘণ্টাত {k+1} অংশ; A ৰ {k} অংশই {t} x ({k}+1)/{k} = {num_str(v)} ঘণ্টা ল'ব।")

# 9. Half tank
for a in [8, 10, 12, 15, 20, 30]:
    v = Fraction(a, 2)
    put(f"A pipe fills a tank in {a} hours. How long will it take to fill half the tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। আধা টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_half", [a]),
        f"Half tank time = {a} / 2 = {num_str(v)} hours.",
        f"আধা টেংকিৰ সময় = {a} / 2 = {num_str(v)} ঘণ্টা।")

# 10. One fill, two drains
for a, b, c in [(10, 30, 60), (12, 24, 48), (8, 24, 24), (6, 12, 24), (9, 18, 36), (15, 60, 60)]:
    v = 1 / (Fraction(1, a) - Fraction(1, b) - Fraction(1, c))
    put(f"Pipe A fills a tank in {a} hours, while pipes B and C empty it in {b} and {c} hours. If all three are opened, how long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে, B আৰু C নলে {b} আৰু {c} ঘণ্টাত খালী কৰে। তিনিও খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_two_drains", [a, b, c]),
        f"Net rate = 1/{a} - 1/{b} - 1/{c}; time = {num_str(v)} hours.",
        f"নিট হাৰ = 1/{a} - 1/{b} - 1/{c}; সময় = {num_str(v)} ঘণ্টা।")

# 11. Percent filled
for a, x in [(10, 4), (12, 3), (15, 6), (20, 5), (8, 2), (30, 6)]:
    v = Fraction(x * 100, a)
    put(f"A pipe fills a tank in {a} hours. What percentage of the tank is filled in {x} hours?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। {x} ঘণ্টাত টেংকিৰ কিমান শতাংশ ভৰিব?",
        v, ("pipe_percent", [a, x]),
        f"Fraction filled = {x}/{a}; percentage = {num_str(v)}%.",
        f"ভৰা অংশ = {x}/{a}; শতাংশ = {num_str(v)}%।", pct=True)

# 12. Rate ratio
for a, b in [(12, 20), (8, 14), (6, 15), (15, 25), (20, 36), (10, 25)]:
    ans = ratio(b, a)
    rput(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. Find the ratio of their filling rates.",
         f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰায়। সিহঁতৰ ভৰণ হাৰৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a + 1), ratio(b + 1, a), ratio(a + b, b)], ("pipe_ratio", [a, b]),
         f"Rate ratio = 1/{a} : 1/{b} = {b} : {a} = {ans}.",
         f"হাৰৰ অনুপাত = 1/{a} : 1/{b} = {b} : {a} = {ans}।")

# 13. Alternate hours
for a, b in [(10, 15), (12, 24), (6, 12), (8, 24), (9, 18), (15, 30)]:
    v = Fraction(2 * a * b, a + b)
    put(f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. They are opened alternately for one hour each, starting with A. How long will the tank take to fill?",
        f"A নলে {a} ঘণ্টাত আৰু B নলে {b} ঘণ্টাত টেংকি ভৰায়। A ৰ পৰা আৰম্ভ কৰি এঘণ্টা এঘণ্টাকৈ পাল পাতি খুলিলে কিমান সময় লাগিব?",
        v, ("pipe_alternate", [a, b]),
        f"Two hours' filling = 1/{a} + 1/{b}; time = 2 / (1/{a} + 1/{b}) = {num_str(v)} hours.",
        f"দুঘণ্টাৰ ভৰণ = 1/{a} + 1/{b}; সময় = 2 / (1/{a} + 1/{b}) = {num_str(v)} ঘণ্টা।")

# 14. Leak / waste
for a, t in [(10, 15), (12, 18), (8, 12), (15, 20), (9, 12), (20, 30)]:
    v = Fraction(a * t, t - a)
    put(f"A pipe fills a tank in {a} hours, but due to a leak it takes {t} hours. How long would the leak alone take to empty the full tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়, কিন্তু লিকৰ বাবে {t} ঘণ্টা লাগে। লিকে অকলে ভৰা টেংকি কিমান সময়ত খালী কৰিব?",
        v, ("pipe_waste", [a, t]),
        f"Leak rate = 1/{a} - 1/{t}; leak alone = {num_str(v)} hours.",
        f"লিকৰ হাৰ = 1/{a} - 1/{t}; লিক অকলে = {num_str(v)} ঘণ্টা।")

# 15. Open together, then drain closed
for a, b, x in [(10, 20, 4), (12, 24, 6), (8, 16, 2), (15, 30, 5), (6, 12, 3), (20, 40, 8)]:
    v = Fraction(x) + (1 - Fraction(x) * (Fraction(1, a) - Fraction(1, b))) / Fraction(1, a)
    put(f"Pipe A fills a tank in {a} hours and pipe B empties it in {b} hours. Both are opened for {x} hours, then B is closed. Find the total time to fill the tank.",
        f"A নলে {a} ঘণ্টাত টেংকি ভৰে আৰু B নলে {b} ঘণ্টাত খালী কৰে। {x} ঘণ্টা দুয়ো খোলাৰ পিছত B বন্ধ কৰা হয়। টেংকি ভৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("pipe_open_close", [a, b, x]),
        f"Net work in {x} h = {num_str(Fraction(x)*(Fraction(1,a)-Fraction(1,b)))}; remaining is filled by A; total = {num_str(v)} hours.",
        f"{x} ঘণ্টাৰ নিট কাম = {num_str(Fraction(x)*(Fraction(1,a)-Fraction(1,b)))}; বাকী A য়ে ভৰায়; মুঠ = {num_str(v)} ঘণ্টা।")

# 16. Three pipes, half tank
for a, b, c in [(10, 15, 30), (12, 18, 36), (20, 30, 60), (12, 24, 24), (18, 36, 36), (15, 30, 30)]:
    full = Fraction(a * b * c, a * b + a * c + b * c)
    v = full / 2
    put(f"Three pipes fill a tank in {a}, {b} and {c} hours. Working together, how long will they take to fill half the tank?",
        f"তিনিটা নলে {a}, {b} আৰু {c} ঘণ্টাত টেংকি ভৰায়। একেলগে আধা টেংকি ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_three_half", [a, b, c]),
        f"Full time = {num_str(full)} hours; half = {num_str(v)} hours.",
        f"পূৰ্ণ সময় = {num_str(full)} ঘণ্টা; আধা = {num_str(v)} ঘণ্টা।")

# 17. Two tanks
for V1, V2, R1, R2 in [(100, 200, 10, 20), (150, 250, 15, 35), (200, 300, 20, 40), (120, 180, 12, 48), (240, 360, 24, 36), (300, 450, 30, 20)]:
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
for V, t in [(120, 8), (200, 10), (360, 12), (500, 20), (750, 25), (900, 30)]:
    v = Fraction(V, t)
    put(f"A pipe fills a {V}-litre tank in {t} minutes. Find its rate in litres per minute.",
        f"এটা নলে {t} মিনিটত {V} লিটাৰৰ টেংকি ভৰায়। ইয়াৰ হাৰ প্ৰতি মিনিটত কিমান লিটাৰ নিৰ্ণয় কৰা।",
        v, ("pipe_rate", [V, t]),
        f"Rate = {V} / {t} = {num_str(v)} litres per minute.",
        f"হাৰ = {V} / {t} = {num_str(v)} লিটাৰ প্ৰতি মিনিট।")

# 20. Three-quarter tank
for a in [8, 12, 16, 20, 24, 28]:
    v = Fraction(3 * a, 4)
    put(f"A pipe fills a tank in {a} hours. How long will it take to fill three-quarters of the tank?",
        f"এটা নলে {a} ঘণ্টাত টেংকি ভৰায়। টেংকিৰ তিনি-চতুৰ্থাংশ ভৰিবলৈ কিমান সময় লাগিব?",
        v, ("pipe_three_quarter", [a]),
        f"Three-quarter time = 3 x {a} / 4 = {num_str(v)} hours.",
        f"তিনি-চতুৰ্থাংশ সময় = 3 x {a} / 4 = {num_str(v)} ঘণ্টা।")

write_bank("pipes-cisterns", rows)
