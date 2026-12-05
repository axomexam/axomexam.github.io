#!/usr/bin/env python3
"""Boats & Streams bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, unit=""):
    add(rows, en, as_, f"{num_str(v)}{unit}", dists(v, suffix=unit), exp_en, exp_as, verify)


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


# 1. Downstream speed (sample family)
for b, s in [(26, 7), (32, 9), (34, 11), (39, 13), (44, 15), (50, 17)]:
    v = b + s
    put(f"The speed of a boat in still water is {b} km/h and the speed of the stream is {s} km/h. Find its downstream speed.",
        f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। সোঁতৰ দিশত ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_down", [b, s]),
        f"Downstream speed = {b} + {s} = {v} km/h.",
        f"সোঁতৰ দিশত গতি = {b} + {s} = {v} কিমি/ঘণ্টা।", unit=" km/h")

# 2. Upstream speed
for b, s in [(26, 7), (32, 9), (34, 11), (39, 13), (44, 15), (50, 17)]:
    v = b - s
    put(f"The speed of a boat in still water is {b} km/h and the speed of the stream is {s} km/h. Find its upstream speed.",
        f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। সোঁতৰ বিপৰীত দিশত ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_up", [b, s]),
        f"Upstream speed = {b} - {s} = {v} km/h.",
        f"সোঁতৰ বিপৰীত গতি = {b} - {s} = {v} কিমি/ঘণ্টা।", unit=" km/h")

# 3. Boat speed from downstream and upstream
for d, u in [(23, 13), (30, 18), (38, 22), (45, 27), (54, 30), (63, 33)]:
    v = Fraction(d + u, 2)
    put(f"A boat's downstream speed is {d} km/h and its upstream speed is {u} km/h. Find its speed in still water.",
        f"নাওৰ সোঁতৰ দিশত গতি {d} কিমি/ঘণ্টা আৰু বিপৰীত দিশত {u} কিমি/ঘণ্টা। শান্ত পানীত ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_still", [d, u]),
        f"Still-water speed = ({d} + {u}) / 2 = {num_str(v)} km/h.",
        f"শান্ত পানীত গতি = ({d} + {u}) / 2 = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 4. Stream speed from downstream and upstream
for d, u in [(23, 13), (30, 18), (38, 22), (45, 27), (54, 30), (63, 33)]:
    v = Fraction(d - u, 2)
    put(f"A boat's downstream speed is {d} km/h and its upstream speed is {u} km/h. Find the speed of the stream.",
        f"নাওৰ সোঁতৰ দিশত গতি {d} কিমি/ঘণ্টা আৰু বিপৰীত দিশত {u} কিমি/ঘণ্টা। সোঁতৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_stream", [d, u]),
        f"Stream speed = ({d} - {u}) / 2 = {num_str(v)} km/h.",
        f"সোঁতৰ গতি = ({d} - {u}) / 2 = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 5. Time downstream
for D, d in [(115, 23), (180, 30), (266, 38), (360, 45), (486, 54), (630, 63)]:
    v = Fraction(D, d)
    put(f"A boat covers {D} km downstream at {d} km/h. How long does it take?",
        f"এখন নাও {d} কিমি/ঘণ্টা গতিত {D} কিমি সোঁতৰ দিশত যায়। কিমান সময় লাগিব?",
        v, ("boat_time_down", [D, d]),
        f"Time = {D} / {d} = {num_str(v)} hours.", f"সময় = {D} / {d} = {num_str(v)} ঘণ্টা।", unit=" hours")

# 6. Time upstream
for D, u in [(65, 13), (108, 18), (154, 22), (216, 27), (270, 30), (330, 33)]:
    v = Fraction(D, u)
    put(f"A boat covers {D} km upstream at {u} km/h. How long does it take?",
        f"এখন নাও {u} কিমি/ঘণ্টা গতিত {D} কিমি সোঁতৰ বিপৰীত দিশত যায়। কিমান সময় লাগিব?",
        v, ("boat_time_up", [D, u]),
        f"Time = {D} / {u} = {num_str(v)} hours.", f"সময় = {D} / {u} = {num_str(v)} ঘণ্টা।", unit=" hours")

# 7. Round trip time
for D, d, u in [(115, 23, 13), (180, 30, 18), (266, 38, 22), (360, 45, 27), (486, 54, 30), (630, 63, 33)]:
    v = Fraction(D, d) + Fraction(D, u)
    put(f"A boat covers {D} km downstream at {d} km/h and returns upstream at {u} km/h. Find the total time.",
        f"এখন নাও {d} কিমি/ঘণ্টা গতিত {D} কিমি সোঁতৰ দিশত যায় আৰু {u} কিমি/ঘণ্টা গতিত ঘূৰি আহে। মুঠ সময় নিৰ্ণয় কৰা।",
        v, ("boat_round", [D, d, u]),
        f"Total time = {D}/{d} + {D}/{u} = {num_str(v)} hours.",
        f"মুঠ সময় = {D}/{d} + {D}/{u} = {num_str(v)} ঘণ্টা।", unit=" hours")

# 8. Distance from round-trip time
for T, d, u in [(10, 30, 20), (12, 45, 30), (15, 60, 40), (18, 54, 36), (20, 45, 30), (24, 72, 48)]:
    v = Fraction(str(T)) / (Fraction(1, d) + Fraction(1, u))
    put(f"A boat takes {T} hours in all to go downstream at {d} km/h and return upstream at {u} km/h. Find the one-way distance.",
        f"এখন নাও {d} কিমি/ঘণ্টা গতিত সোঁতৰ দিশত গৈ {u} কিমি/ঘণ্টা গতিত ঘূৰি আহিবলৈ মুঠ {T} ঘণ্টা লয়। একমুখী দূৰত্ব নিৰ্ণয় কৰা।",
        v, ("boat_distance_round", [T, d, u]),
        f"Distance = {T} / (1/{d} + 1/{u}) = {num_str(v)} km.",
        f"দূৰত্ব = {T} / (1/{d} + 1/{u}) = {num_str(v)} কিমি।", unit=" km")

# 9. Speed ratio from downstream:upstream and stream
for a, b, s in [(4, 3, 3), (5, 3, 6), (7, 5, 9), (8, 5, 6), (9, 7, 10), (11, 9, 15)]:
    v = Fraction(s * (a + b), a - b)
    put(f"The downstream and upstream speeds of a boat are in the ratio {a} : {b}. If the stream speed is {s} km/h, find the boat's speed in still water.",
        f"নাওৰ সোঁতৰ দিশত আৰু বিপৰীত দিশত গতিৰ অনুপাত {a} : {b}। সোঁতৰ গতি {s} কিমি/ঘণ্টা হ'লে শান্ত পানীত নাওৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_ratio", [a, b, s]),
        f"Boat = {s} x ({a}+{b}) / ({a}-{b}) = {num_str(v)} km/h.",
        f"নাও = {s} x ({a}+{b}) / ({a}-{b}) = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 10. Same distance, different times
for t1, t2, s in [(3, 4, 3), (4, 6, 5), (5, 8, 6), (3, 5, 4), (6, 9, 5), (4, 5, 6)]:
    v = Fraction(s * (t1 + t2), t2 - t1)
    put(f"A boat takes {t1} hours downstream and {t2} hours upstream for the same distance. If the stream speed is {s} km/h, find the boat's speed in still water.",
        f"এখন নাও একে দূৰত্বৰ বাবে সোঁতৰ দিশত {t1} ঘণ্টা আৰু বিপৰীত দিশত {t2} ঘণ্টা লয়। সোঁতৰ গতি {s} কিমি/ঘণ্টা হ'লে শান্ত পানীত নাওৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_same_dist", [t1, t2, s]),
        f"Boat = {s} x ({t1}+{t2}) / ({t2}-{t1}) = {num_str(v)} km/h.",
        f"নাও = {s} x ({t1}+{t2}) / ({t2}-{t1}) = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 11. Stream speed from times
for D, t1, t2 in [(120, 4, 6), (200, 5, 10), (252, 6, 9), (288, 4, 8), (360, 5, 9), (540, 6, 10)]:
    v = Fraction(D, 2) * (Fraction(1, t1) - Fraction(1, t2))
    put(f"A boat covers {D} km downstream in {t1} hours and the same distance upstream in {t2} hours. Find the speed of the stream.",
        f"এখন নাও {D} কিমি সোঁতৰ দিশত {t1} ঘণ্টাত আৰু একে দূৰত্ব বিপৰীত দিশত {t2} ঘণ্টাত যায়। সোঁতৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_stream_times", [D, t1, t2]),
        f"Stream = {D}/2 x (1/{t1} - 1/{t2}) = {num_str(v)} km/h.",
        f"সোঁত = {D}/2 x (1/{t1} - 1/{t2}) = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 12. Boat speed from times
for D, t1, t2 in [(120, 4, 6), (200, 5, 10), (252, 6, 9), (288, 4, 8), (360, 5, 9), (540, 6, 10)]:
    v = Fraction(D, 2) * (Fraction(1, t1) + Fraction(1, t2))
    put(f"A boat covers {D} km downstream in {t1} hours and the same distance upstream in {t2} hours. Find its speed in still water.",
        f"এখন নাও {D} কিমি সোঁতৰ দিশত {t1} ঘণ্টাত আৰু একে দূৰত্ব বিপৰীত দিশত {t2} ঘণ্টাত যায়। শান্ত পানীত ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_from_times", [D, t1, t2]),
        f"Boat = {D}/2 x (1/{t1} + 1/{t2}) = {num_str(v)} km/h.",
        f"নাও = {D}/2 x (1/{t1} + 1/{t2}) = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 13. Difference in times for equal distances
for b, s, D in [(15, 3, 72), (18, 6, 96), (20, 4, 96), (24, 8, 128), (30, 10, 200), (36, 12, 288)]:
    v = Fraction(2 * D * s, b * b - s * s)
    put(f"A boat's speed in still water is {b} km/h and the stream speed is {s} km/h. How much longer does it take to cover {D} km upstream than downstream?",
        f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। {D} কিমি সোঁতৰ বিপৰীত দিশত যোৱাত সোঁতৰ দিশতকৈ কিমান সময় বেছি লাগিব?",
        v, ("boat_time_diff", [b, s, D]),
        f"Time difference = 2 x {D} x {s} / ({b}² - {s}²) = {num_str(v)} hours.",
        f"সময়ৰ পাৰ্থক্য = 2 x {D} x {s} / ({b}² - {s}²) = {num_str(v)} ঘণ্টা।", unit=" hours")

# 14. Upstream:downstream time ratio
for b, s in [(18, 5), (24, 6), (30, 8), (36, 9), (42, 12), (48, 15)]:
    ans = ratio(b + s, b - s)
    rput(f"A boat's speed in still water is {b} km/h and the stream speed is {s} km/h. Find the ratio of the time taken upstream to the time taken downstream for the same distance.",
         f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। একে দূৰত্বৰ বাবে সোঁতৰ বিপৰীত আৰু সোঁতৰ দিশত লগা সময়ৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(b - s, b + s), ratio(b, s), ratio(s, b), ratio(b + s, s)], ("boat_time_ratio", [b, s]),
         f"Time ratio = (b+s) : (b-s) = {b+s} : {b-s} = {ans}.",
         f"সময়ৰ অনুপাত = (b+s) : (b-s) = {b+s} : {b-s} = {ans}।")

# 15. Distance ratio in equal time
for D1, D2 in [(23, 13), (30, 18), (38, 22), (45, 27), (54, 30), (63, 33)]:
    ans = ratio(D1 + D2, D1 - D2)
    rput(f"In the same time, a boat covers {D1} km downstream and {D2} km upstream. Find the ratio of its still-water speed to the stream speed.",
         f"একে সময়ত এখন নাও সোঁতৰ দিশত {D1} কিমি আৰু বিপৰীত দিশত {D2} কিমি যায়। শান্ত পানীত নাওৰ গতি আৰু সোঁতৰ গতিৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(D1 - D2, D1 + D2), ratio(D1, D2), ratio(D2, D1), ratio(D1 + D2, D2)], ("boat_distance_ratio", [D1, D2]),
         f"Boat : stream = ({D1}+{D2}) : ({D1}-{D2}) = {ans}.",
         f"নাও : সোঁত = ({D1}+{D2}) : ({D1}-{D2}) = {ans}।")

# 16. Average speed for round trip
for d, u in [(23, 13), (30, 18), (38, 22), (45, 27), (54, 30), (63, 33)]:
    v = Fraction(2 * d * u, d + u)
    put(f"A boat goes downstream at {d} km/h and returns upstream at {u} km/h over the same distance. Find its average speed for the whole journey.",
        f"এখন নাও {d} কিমি/ঘণ্টা গতিত সোঁতৰ দিশত যায় আৰু একে দূৰত্ব {u} কিমি/ঘণ্টা গতিত ঘূৰি আহে। সমগ্ৰ যাত্ৰাৰ গড় গতি নিৰ্ণয় কৰা।",
        v, ("boat_avg", [d, u]),
        f"Average speed = 2 x {d} x {u} / ({d}+{u}) = {num_str(v)} km/h.",
        f"গড় গতি = 2 x {d} x {u} / ({d}+{u}) = {num_str(v)} কিমি/ঘণ্টা।", unit=" km/h")

# 17. Boat speed from downstream
for d, s in [(23, 5), (30, 6), (38, 8), (45, 9), (54, 12), (63, 15)]:
    v = d - s
    put(f"A boat's downstream speed is {d} km/h and the stream speed is {s} km/h. Find its speed in still water.",
        f"নাওৰ সোঁতৰ দিশত গতি {d} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। শান্ত পানীত ইয়াৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_from_down", [d, s]),
        f"Boat speed = {d} - {s} = {v} km/h.", f"নাওৰ গতি = {d} - {s} = {v} কিমি/ঘণ্টা।", unit=" km/h")

# 18. Stream speed from upstream
for b, u in [(18, 13), (24, 18), (30, 22), (36, 27), (42, 30), (48, 33)]:
    v = b - u
    put(f"A boat's speed in still water is {b} km/h and its upstream speed is {u} km/h. Find the speed of the stream.",
        f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু বিপৰীত দিশত গতি {u} কিমি/ঘণ্টা। সোঁতৰ গতি নিৰ্ণয় কৰা।",
        v, ("boat_stream_from_up", [b, u]),
        f"Stream speed = {b} - {u} = {v} km/h.", f"সোঁতৰ গতি = {b} - {u} = {v} কিমি/ঘণ্টা।", unit=" km/h")

# 19. Downstream distance
for b, s, t in [(23, 8, 8), (30, 6, 6), (38, 7, 7), (45, 8, 8), (54, 9, 9), (63, 10, 10)]:
    v = (b + s) * t
    put(f"A boat's speed in still water is {b} km/h and the stream speed is {s} km/h. How far does it go downstream in {t} hours?",
        f"শান্ত পানীত নাওৰ গতি {b} কিমি/ঘণ্টা আৰু সোঁতৰ গতি {s} কিমি/ঘণ্টা। {t} ঘণ্টাত ই সোঁতৰ দিশত কিমান দূৰ যাব?",
        v, ("boat_down_distance", [b, s, t]),
        f"Downstream speed = {b+s} km/h; distance = {b+s} x {t} = {v} km.",
        f"সোঁতৰ দিশত গতি = {b+s} কিমি/ঘণ্টা; দূৰত্ব = {b+s} x {t} = {v} কিমি।", unit=" km")

# 20. Two boats meeting
for D, b1, b2 in [(230, 25, 21), (360, 32, 28), (532, 40, 36), (720, 48, 42), (972, 54, 54), (1260, 70, 56)]:
    v = Fraction(D, b1 + b2)
    put(f"Two boats start from opposite ends of a {D} km river and row towards each other at {b1} km/h and {b2} km/h in still water. In how many hours will they meet?",
        f"{D} কিমি দীঘৰ নদীৰ বিপৰীত প্ৰান্তৰ পৰা দুখন নাও শান্ত পানীত {b1} কিমি/ঘণ্টা আৰু {b2} কিমি/ঘণ্টা গতিত ইখনলৈ সিখন আগবাঢ়ে। কিমান ঘণ্টাত লগ পাব?",
        v, ("boat_meet", [D, b1, b2]),
        f"Stream cancels; time = {D} / ({b1}+{b2}) = {num_str(v)} hours.",
        f"সোঁত বাতিল হয়; সময় = {D} / ({b1}+{b2}) = {num_str(v)} ঘণ্টা।", unit=" hours")

write_bank("boats-streams", rows)

import json as _json
_p = "data/exams/assam-police-combo/elementary-mathematics/boats-streams/question-001.json"
_d = _json.load(open(_p, encoding="utf-8"))
for _q in _d:
    for _o in _q["options"]:
        _o["as"] = _o["as"].replace("km/h", "কিমি/ঘণ্টা").replace("hours", "ঘণ্টা").replace("km", "কিমি")
    _q["explanation"]["as"] = _q["explanation"]["as"].replace("km/h", "কিমি/ঘণ্টা").replace("hours", "ঘণ্টা").replace("km", "কিমি")
_json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
