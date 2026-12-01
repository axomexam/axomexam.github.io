#!/usr/bin/env python3
"""Time, Speed & Distance bank: 20 families, six each, 119 generated + sample."""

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


# 1. Speed from distance and time (sample family)
for D, t in [(450, 3), (560, 4), (675, 2.5), (840, 5), (990, 6), (1120, 7)]:
    v = Fraction(str(D)) / Fraction(str(t))
    put(f"A car covers {D} km in {t} hours. Find its speed.",
        f"এখন গাড়ীয়ে {t} ঘণ্টাত {D} কিলোমিটাৰ অতিক্ৰম কৰে। ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("tsd_speed", [D, t]),
        f"Speed = distance / time = {D} / {t} = {num_str(v)} km/h.",
        f"গতি = দূৰত্ব / সময় = {D} / {t} = {num_str(v)} কিলোমিটাৰ/ঘণ্টা।")

# 2. Time from distance and speed
for D, S in [(540, 60), (700, 80), (840, 105), (960, 120), (1080, 135), (1250, 150)]:
    v = Fraction(D, S)
    put(f"A train covers {D} km at {S} km/h. How long does it take?",
        f"এখন ৰেলগাড়ীয়ে {S} কিলোমিটাৰ/ঘণ্টা গতিত {D} কিলোমিটাৰ যায়। কিমান সময় লাগিব?",
        v, ("tsd_time", [D, S]),
        f"Time = {D} / {S} = {num_str(v)} hours.",
        f"সময় = {D} / {S} = {num_str(v)} ঘণ্টা।")

# 3. Distance from speed and time
for S, t in [(65, 4), (72, 5), (85, 3.5), (90, 4), (105, 2.5), (120, 3)]:
    v = Fraction(str(S)) * Fraction(str(t))
    put(f"A bus runs at {S} km/h for {t} hours. Find the distance covered.",
        f"এখন বাছে {t} ঘণ্টাত {S} কিলোমিটাৰ/ঘণ্টা গতিত চলে। অতিক্ৰম কৰা দূৰত্ব নিৰ্ণয় কৰা।",
        v, ("tsd_distance", [S, t]),
        f"Distance = {S} x {t} = {num_str(v)} km.",
        f"দূৰত্ব = {S} x {t} = {num_str(v)} কিলোমিটাৰ।")

# 4. km/h to m/s
for S in [58, 76, 94, 112, 130, 148]:
    v = Fraction(S * 5, 18)
    put(f"Convert {S} km/h into metres per second.", f"{S} কিলোমিটাৰ/ঘণ্টাক মিটাৰ/ছেকেণ্ডত প্ৰকাশ কৰা।",
        v, ("tsd_unit", [S]),
        f"{S} x 5/18 = {num_str(v)} m/s.", f"{S} x 5/18 = {num_str(v)} মিটাৰ/ছেকেণ্ড।")

# 5. m/s to km/h
for S in [16, 22, 26, 31, 37, 43]:
    v = Fraction(S * 18, 5)
    put(f"Convert {S} m/s into km/h.", f"{S} মিটাৰ/ছেকেণ্ডক কিলোমিটাৰ/ঘণ্টাত প্ৰকাশ কৰা।",
        v, ("tsd_mps_kmh", [S]),
        f"{S} x 18/5 = {num_str(v)} km/h.", f"{S} x 18/5 = {num_str(v)} কিলোমিটাৰ/ঘণ্টা।")

# 6. Average speed, equal distances
for a, b in [(42, 63), (48, 72), (54, 81), (33, 99), (65, 91), (57, 76)]:
    v = Fraction(2 * a * b, a + b)
    put(f"A car travels the first half of a journey at {a} km/h and the second half at {b} km/h. Find its average speed.",
        f"এখন গাড়ীয়ে যাত্ৰাৰ প্ৰথম আধা {a} কিলোমিটাৰ/ঘণ্টা আৰু দ্বিতীয় আধা {b} কিলোমিটাৰ/ঘণ্টা গতিত যায়। গড় গতি নিৰ্ণয় কৰা।",
        v, ("tsd_avg_dist", [a, b]),
        f"Average speed = 2 x {a} x {b} / ({a} + {b}) = {num_str(v)} km/h.",
        f"গড় গতি = 2 x {a} x {b} / ({a} + {b}) = {num_str(v)} কিলোমিটাৰ/ঘণ্টা।")

# 7. Average speed, equal times
for a, b in [(50, 70), (45, 85), (40, 90), (55, 75), (35, 85), (60, 80)]:
    v = Fraction(a + b, 2)
    put(f"A car travels at {a} km/h for the first half of the time and at {b} km/h for the second half. Find its average speed.",
        f"এখন গাড়ীয়ে আধা সময় {a} কিলোমিটাৰ/ঘণ্টা আৰু বাকী আধা সময় {b} কিলোমিটাৰ/ঘণ্টা গতিত যায়। গড় গতি নিৰ্ণয় কৰা।",
        v, ("tsd_avg_time", [a, b]),
        f"Average speed = ({a} + {b}) / 2 = {num_str(v)} km/h.",
        f"গড় গতি = ({a} + {b}) / 2 = {num_str(v)} কিলোমিটাৰ/ঘণ্টা।")

# 8. Trains opposite directions
for L1, L2, S1, S2 in [(240, 360, 20, 15), (300, 450, 25, 20), (360, 540, 30, 25), (420, 630, 35, 25), (480, 720, 40, 30), (540, 810, 45, 35)]:
    v = Fraction(L1 + L2, S1 + S2)
    put(f"Two trains of lengths {L1} m and {L2} m run in opposite directions at {S1} m/s and {S2} m/s. How long will they take to cross each other?",
        f"{L1} মিটাৰ আৰু {L2} মিটাৰ দীঘৰ দুখন ৰেলগাড়ী বিপৰীত দিশত {S1} মিটাৰ/ছেকেণ্ড আৰু {S2} মিটাৰ/ছেকেণ্ড গতিত যায়। এখনে আনখনক অতিক্ৰম কৰিবলৈ কিমান সময় লাগিব?",
        v, ("tsd_opposite", [L1, L2, S1, S2]),
        f"Relative speed = {S1+S2} m/s; time = ({L1}+{L2}) / {S1+S2} = {num_str(v)} s.",
        f"আপেক্ষিক গতি = {S1+S2} মিটাৰ/ছেকেণ্ড; সময় = ({L1}+{L2}) / {S1+S2} = {num_str(v)} ছেকেণ্ড।")

# 9. Trains same direction
for L1, L2, S1, S2 in [(240, 360, 35, 20), (300, 450, 40, 25), (360, 540, 45, 25), (420, 630, 50, 30), (480, 720, 55, 35), (540, 810, 60, 30)]:
    v = Fraction(L1 + L2, S1 - S2)
    put(f"Two trains of lengths {L1} m and {L2} m run in the same direction at {S1} m/s and {S2} m/s. How long will the faster train take to overtake the slower one?",
        f"{L1} মিটাৰ আৰু {L2} মিটাৰ দীঘৰ দুখন ৰেলগাড়ী একে দিশত {S1} মিটাৰ/ছেকেণ্ড আৰু {S2} মিটাৰ/ছেকেণ্ড গতিত যায়। বেগীখনে লেহেমীয়াখনক অতিক্ৰম কৰিবলৈ কিমান সময় লাগিব?",
        v, ("tsd_same", [L1, L2, S1, S2]),
        f"Relative speed = {S1-S2} m/s; time = ({L1}+{L2}) / {S1-S2} = {num_str(v)} s.",
        f"আপেক্ষিক গতি = {S1-S2} মিটাৰ/ছেকেণ্ড; সময় = ({L1}+{L2}) / {S1-S2} = {num_str(v)} ছেকেণ্ড।")

# 10. Train crossing a pole
for L, S in [(240, 20), (300, 24), (360, 30), (450, 25), (540, 36), (630, 35)]:
    v = Fraction(L, S)
    put(f"A train of length {L} m runs at {S} m/s. How long will it take to cross a pole?",
        f"{L} মিটাৰ দীঘৰ ৰেলগাড়ীয়ে {S} মিটাৰ/ছেকেণ্ড গতিত যায়। এটা খুঁটাক অতিক্ৰম কৰিবলৈ কিমান সময় লাগিব?",
        v, ("tsd_pole", [L, S]),
        f"Time = length / speed = {L} / {S} = {num_str(v)} s.",
        f"সময় = দীঘ / গতি = {L} / {S} = {num_str(v)} ছেকেণ্ড।")

# 11. Train crossing a platform
for L, P, S in [(240, 360, 25), (300, 450, 25), (360, 540, 30), (420, 630, 35), (480, 720, 40), (540, 810, 45)]:
    v = Fraction(L + P, S)
    put(f"A train of length {L} m runs at {S} m/s. How long will it take to cross a platform of length {P} m?",
        f"{L} মিটাৰ দীঘৰ ৰেলগাড়ীয়ে {S} মিটাৰ/ছেকেণ্ড গতিত যায়। {P} মিটাৰ দীঘৰ প্লেটফৰ্ম অতিক্ৰম কৰিবলৈ কিমান সময় লাগিব?",
        v, ("tsd_platform", [L, P, S]),
        f"Distance = {L} + {P} = {L+P} m; time = {L+P} / {S} = {num_str(v)} s.",
        f"দূৰত্ব = {L} + {P} = {L+P} মিটাৰ; সময় = {L+P} / {S} = {num_str(v)} ছেকেণ্ড।")

# 12. Late and early
for a, b, x, y in [(50, 75, 15, 10), (45, 60, 20, 10), (40, 80, 15, 5), (60, 90, 20, 10), (35, 70, 12, 8), (30, 45, 10, 5)]:
    v = Fraction(a * b * (x + y), 60 * (b - a))
    put(f"A man travelling at {a} km/h reaches {x} minutes late, and at {b} km/h reaches {y} minutes early. Find the distance.",
        f"এজন মানুহে {a} কিলোমিটাৰ/ঘণ্টা গতিত গলে {x} মিনিট দেৰি হয়, আৰু {b} কিলোমিটাৰ/ঘণ্টা গতিত গলে {y} মিনিট আগতীয়াকৈ পায়। দূৰত্ব নিৰ্ণয় কৰা।",
        v, ("tsd_late_early", [a, b, x, y]),
        f"Distance = {a} x {b} x ({x}+{y}) / (60 x ({b}-{a})) = {num_str(v)} km.",
        f"দূৰত্ব = {a} x {b} x ({x}+{y}) / (60 x ({b}-{a})) = {num_str(v)} কিলোমিটাৰ।")

# 13. Speed ratio and time ratio
for a, b in [(5, 7), (7, 9), (9, 11), (11, 13), (13, 17), (17, 19)]:
    ans = ratio(b, a)
    rput(f"Two vehicles cover the same distance at speeds in the ratio {a} : {b}. Find the ratio of their travel times.",
         f"দুয়োখন যানবাহনে একে দূৰত্ব {a} : {b} গতি অনুপাতত অতিক্ৰম কৰে। সিহঁতৰ যাত্ৰা সময়ৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(b, a + 1), ratio(b + 1, a), ratio(a + b, b)], ("tsd_speed_ratio", [a, b]),
         f"Time is inversely proportional to speed: {b} : {a} = {ans}.",
         f"সময় গতিৰ ব্যস্তানুপাতিক: {b} : {a} = {ans}।")

# 14. One-third at one speed, two-thirds at another
for a, b in [(40, 60), (50, 75), (60, 90), (45, 90), (30, 80), (55, 85)]:
    v = Fraction(3 * a * b, 2 * a + b)
    put(f"A car covers one-third of a journey at {a} km/h and the remaining two-thirds at {b} km/h. Find its average speed.",
        f"এখন গাড়ীয়ে যাত্ৰাৰ এক-তৃতীয়াংশ {a} কিলোমিটাৰ/ঘণ্টা আৰু বাকী দুই-তৃতীয়াংশ {b} কিলোমিটাৰ/ঘণ্টা গতিত যায়। গড় গতি নিৰ্ণয় কৰা।",
        v, ("tsd_three_parts", [a, b]),
        f"Average speed = 3 x {a} x {b} / (2 x {a} + {b}) = {num_str(v)} km/h.",
        f"গড় গতি = 3 x {a} x {b} / (2 x {a} + {b}) = {num_str(v)} কিলোমিটাৰ/ঘণ্টা।")

# 15. Overtaking after a late start
for a, b, x in [(40, 60, 3), (45, 75, 4), (50, 90, 5), (60, 100, 4), (55, 80, 6), (65, 95, 5)]:
    v = Fraction(b * x, a - b) if a < b else Fraction(a * x, b - a)
    # a is the slower first speed, b the faster chaser
    v = Fraction(b * x, b - a)
    put(f"A car starts at {a} km/h. A second car starts {x} hours later at {b} km/h. How long after the second car starts will it catch the first?",
        f"এখন গাড়ীয়ে {a} কিলোমিটাৰ/ঘণ্টা গতিত আৰম্ভ কৰে। {x} ঘণ্টাৰ পিছত দ্বিতীয় এখন গাড়ীয়ে {b} কিলোমিটাৰ/ঘণ্টা গতিত আৰম্ভ কৰে। দ্বিতীয়খন আৰম্ভ কৰাৰ কিমান সময়ৰ পিছত প্ৰথমখনক ধৰিব?",
        v, ("tsd_overtake", [a, b, x]),
        f"Catch time = {b} x {x} / ({b} - {a}) = {num_str(v)} hours.",
        f"ধৰাৰ সময় = {b} x {x} / ({b} - {a}) = {num_str(v)} ঘণ্টা।")

# 16. Circular track
for L, a, b in [(600, 8, 4), (720, 10, 6), (840, 12, 8), (900, 15, 10), (1000, 20, 12), (1200, 25, 15)]:
    v = Fraction(L, a + b)
    put(f"Two runners start together on a circular track of length {L} m and run in opposite directions at {a} m/s and {b} m/s. After how many seconds will they meet again?",
        f"{L} মিটাৰ দীঘৰ বৃত্তাকাৰ পথত দুজন দৌৰবিদে একেলগে আৰম্ভ কৰি বিপৰীত দিশত {a} মিটাৰ/ছেকেণ্ড আৰু {b} মিটাৰ/ছেকেণ্ড গতিত দৌৰে। কিমান ছেকেণ্ডৰ পিছত পুনৰ লগ পাব?",
        v, ("tsd_circular", [L, a, b]),
        f"Relative speed = {a+b} m/s; time = {L} / {a+b} = {num_str(v)} s.",
        f"আপেক্ষিক গতি = {a+b} মিটাৰ/ছেকেণ্ড; সময় = {L} / {a+b} = {num_str(v)} ছেকেণ্ড।")

# 17. Walk and bus
for a, x, b, y in [(5.5, 4, 55, 3), (4.5, 3, 60, 2.5), (6, 2.5, 72, 3.5), (5, 3, 48, 4), (4, 5, 65, 2), (7, 2, 80, 4)]:
    v = Fraction(str(a)) * Fraction(str(x)) + Fraction(str(b)) * Fraction(str(y))
    put(f"A man walks at {a} km/h for {x} hours and then travels by bus at {b} km/h for {y} hours. Find the total distance.",
        f"এজন মানুহে {x} ঘণ্টা {a} কিলোমিটাৰ/ঘণ্টা গতিত খোজ কাঢ়ে আৰু তাৰ পিছত {y} ঘণ্টা {b} কিলোমিটাৰ/ঘণ্টা গতিত বাছেৰে যায়। মুঠ দূৰত্ব নিৰ্ণয় কৰা।",
        v, ("tsd_walk_bus", [a, x, b, y]),
        f"Distance = {a} x {x} + {b} x {y} = {num_str(v)} km.",
        f"দূৰত্ব = {a} x {x} + {b} x {y} = {num_str(v)} কিলোমিটাৰ।")

# 18. Speed increase and time reduction
for p in [25, 50, 20, 100, 200, 10]:
    v = Fraction(p * 100, 100 + p)
    put(f"If the speed of a car is increased by {p}%, by what percentage does the time for a fixed distance decrease?",
        f"এখন গাড়ীৰ গতি {p}% বঢ়ালে নিৰ্দিষ্ট দূৰত্বৰ বাবে লগা সময় কিমান শতাংশ কমিব?",
        v, ("tsd_speed_increase", [p]),
        f"Time reduction = {p} x 100 / (100 + {p}) = {num_str(v)}%.",
        f"সময় হ্ৰাস = {p} x 100 / (100 + {p}) = {num_str(v)}%।", pct=True)

# 19. Stoppage time
for a, b in [(45, 60), (50, 75), (54, 72), (60, 80), (40, 60), (48, 64)]:
    v = Fraction((b - a) * 60, b)
    put(f"A bus covers a distance at {a} km/h including stoppages and at {b} km/h excluding stoppages. How many minutes does it stop per hour?",
        f"এখন বাছে থমকি থমকি {a} কিলোমিটাৰ/ঘণ্টা আৰু থমকি নাথমাকি {b} কিলোমিটাৰ/ঘণ্টা গতিত চলে। প্ৰতি ঘণ্টাত কিমান মিনিট থমকি থাকে?",
        v, ("tsd_stoppage", [a, b]),
        f"Stoppage per hour = ({b} - {a}) / {b} x 60 = {num_str(v)} minutes.",
        f"প্ৰতি ঘণ্টাত থমক = ({b} - {a}) / {b} x 60 = {num_str(v)} মিনিট।")

# 20. Two halves at different speeds, total time
for D, a, b in [(240, 30, 60), (300, 40, 60), (360, 45, 60), (480, 60, 40), (500, 50, 75), (600, 40, 60)]:
    v = Fraction(D, 2 * a) + Fraction(D, 2 * b)
    put(f"A car covers {D} km, half at {a} km/h and half at {b} km/h. Find the total time.",
        f"এখন গাড়ীয়ে {D} কিলোমিটাৰ যায়, আধা {a} কিলোমিটাৰ/ঘণ্টা আৰু আধা {b} কিলোমিটাৰ/ঘণ্টা গতিত। মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("tsd_two_parts", [D, a, b]),
        f"Time = {D}/(2x{a}) + {D}/(2x{b}) = {num_str(v)} hours.",
        f"সময় = {D}/(2x{a}) + {D}/(2x{b}) = {num_str(v)} ঘণ্টা।")

write_bank("time-speed-distance", rows)
