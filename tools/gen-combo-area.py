#!/usr/bin/env python3
"""Area & Perimeter of 2D Shapes bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import isqrt
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, unit=""):
    add(rows, en, as_, f"{num_str(v)}{unit}", dists(v, suffix=unit), exp_en, exp_as, verify)


# 1. Area of a triangle (sample family)
for b, h in [(48, 35), (56, 42), (65, 48), (72, 55), (84, 63), (96, 75)]:
    v = Fraction(b * h, 2)
    put(f"Find the area of a triangle whose base is {b} cm and height is {h} cm.",
        f"যি ত্ৰিভুজৰ ভূমি {b} ছে.মি. আৰু উচ্চতা {h} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_triangle", [b, h]),
        f"Area = 1/2 x {b} x {h} = {num_str(v)} cm2.",
        f"কালি = ১/২ x {b} x {h} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 2. Area of a rectangle
for l, b in [(48, 35), (56, 42), (65, 48), (72, 55), (84, 63), (96, 75)]:
    v = l * b
    put(f"Find the area of a rectangle of length {l} cm and breadth {b} cm.",
        f"{l} ছে.মি. দীঘ আৰু {b} ছে.মি. প্ৰস্থৰ আয়তৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_rectangle", [l, b]),
        f"Area = {l} x {b} = {v} cm2.", f"কালি = {l} x {b} = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 3. Perimeter of a rectangle
for l, b in [(48, 35), (56, 42), (65, 48), (72, 55), (84, 63), (96, 75)]:
    v = 2 * (l + b)
    put(f"Find the perimeter of a rectangle of length {l} cm and breadth {b} cm.",
        f"{l} ছে.মি. দীঘ আৰু {b} ছে.মি. প্ৰস্থৰ আয়তৰ পৰিসীমা নিৰ্ণয় কৰা।",
        v, ("perimeter_rectangle", [l, b]),
        f"Perimeter = 2 x ({l} + {b}) = {v} cm.", f"পৰিসীমা = ২ x ({l} + {b}) = {v} ছে.মি.।", unit=" cm")

# 4. Area of a square
for a in [37, 43, 56, 68, 79, 94]:
    v = a * a
    put(f"Find the area of a square of side {a} cm.", f"{a} ছে.মি. বাহুৰ বৰ্গৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_square", [a]),
        f"Area = {a} x {a} = {v} cm2.", f"কালি = {a} x {a} = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 5. Perimeter of a square
for a in [37, 43, 56, 68, 79, 94]:
    v = 4 * a
    put(f"Find the perimeter of a square of side {a} cm.", f"{a} ছে.মি. বাহুৰ বৰ্গৰ পৰিসীমা নিৰ্ণয় কৰা।",
        v, ("perimeter_square", [a]),
        f"Perimeter = 4 x {a} = {v} cm.", f"পৰিসীমা = ৪ x {a} = {v} ছে.মি.।", unit=" cm")

# 6. Area of a circle
for r in [63, 70, 77, 84, 91, 98]:
    v = Fraction(22 * r * r, 7)
    put(f"Find the area of a circle of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ বৃত্তৰ কালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("area_circle", [r]),
        f"Area = 22/7 x {r} x {r} = {num_str(v)} cm2.",
        f"কালি = ২২/৭ x {r} x {r} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 7. Circumference of a circle
for r in [63, 70, 77, 84, 91, 98]:
    v = Fraction(44 * r, 7)
    put(f"Find the circumference of a circle of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ বৃত্তৰ পৰিধি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("circumference_circle", [r]),
        f"Circumference = 2 x 22/7 x {r} = {num_str(v)} cm.",
        f"পৰিধি = ২ x ২২/৭ x {r} = {num_str(v)} ছে.মি.।", unit=" cm")

# 8. Area of a parallelogram
for b, h in [(42, 28), (56, 35), (64, 45), (75, 52), (84, 63), (96, 72)]:
    v = b * h
    put(f"Find the area of a parallelogram of base {b} cm and height {h} cm.",
        f"{b} ছে.মি. ভূমি আৰু {h} ছে.মি. উচ্চতাৰ সামান্তৰিকৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_parallelogram", [b, h]),
        f"Area = {b} x {h} = {v} cm2.", f"কালি = {b} x {h} = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 9. Area of a trapezium
for a, b, h in [(48, 36, 25), (56, 42, 30), (65, 45, 38), (72, 54, 45), (84, 63, 52), (96, 72, 60)]:
    v = Fraction((a + b) * h, 2)
    put(f"Find the area of a trapezium whose parallel sides are {a} cm and {b} cm and height is {h} cm.",
        f"যি ট্ৰেপিজিয়ামৰ সমান্তৰাল বাহু {a} ছে.মি. আৰু {b} ছে.মি. আৰু উচ্চতা {h} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_trapezium", [a, b, h]),
        f"Area = 1/2 x ({a} + {b}) x {h} = {num_str(v)} cm2.",
        f"কালি = ১/২ x ({a} + {b}) x {h} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 10. Area of a rhombus
for d1, d2 in [(42, 30), (56, 38), (64, 45), (72, 54), (84, 63), (96, 72)]:
    v = Fraction(d1 * d2, 2)
    put(f"Find the area of a rhombus whose diagonals are {d1} cm and {d2} cm.",
        f"যি ৰম্বাছৰ কৰ্ণ {d1} ছে.মি. আৰু {d2} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_rhombus", [d1, d2]),
        f"Area = 1/2 x {d1} x {d2} = {num_str(v)} cm2.",
        f"কালি = ১/২ x {d1} x {d2} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 11. Perimeter of a rhombus
for a in [37, 43, 56, 68, 79, 94]:
    v = 4 * a
    put(f"Find the perimeter of a rhombus of side {a} cm.", f"{a} ছে.মি. বাহুৰ ৰম্বাছৰ পৰিসীমা নিৰ্ণয় কৰা।",
        v, ("perimeter_rhombus", [a]),
        f"Perimeter = 4 x {a} = {v} cm.", f"পৰিসীমা = ৪ x {a} = {v} ছে.মি.।", unit=" cm")

# 12. Area of a semicircle
for r in [63, 70, 77, 84, 91, 98]:
    v = Fraction(11 * r * r, 7)
    put(f"Find the area of a semicircle of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ অৰ্ধবৃত্তৰ কালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("area_semicircle", [r]),
        f"Area = 1/2 x 22/7 x {r} x {r} = {num_str(v)} cm2.",
        f"কালি = ১/২ x ২২/৭ x {r} x {r} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 13. Perimeter of a semicircle
for r in [63, 70, 77, 84, 91, 98]:
    v = Fraction(36 * r, 7)
    put(f"Find the perimeter of a semicircle of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ অৰ্ধবৃত্তৰ পৰিসীমা নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("perimeter_semicircle", [r]),
        f"Perimeter = 22/7 x {r} + 2 x {r} = {num_str(v)} cm.",
        f"পৰিসীমা = ২২/৭ x {r} + ২ x {r} = {num_str(v)} ছে.মি.।", unit=" cm")

# 14. Area of a ring
for R, r in [(35, 21), (42, 28), (49, 35), (56, 42), (63, 49), (70, 56)]:
    v = Fraction(22 * (R * R - r * r), 7)
    put(f"Find the area of a ring whose outer radius is {R} cm and inner radius is {r} cm. (Use pi = 22/7)",
        f"যি বৃত্তীয় আঙঠিৰ বাহ্য ব্যাসাৰ্ধ {R} ছে.মি. আৰু অন্ত ব্যাসাৰ্ধ {r} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("area_ring", [R, r]),
        f"Area = 22/7 x ({R}² - {r}²) = {num_str(v)} cm2.",
        f"কালি = ২২/৭ x ({R}² - {r}²) = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 15. Path around a rectangle
for l, b, w in [(48, 35, 3), (56, 42, 4), (65, 48, 5), (72, 55, 6), (84, 63, 7), (96, 75, 8)]:
    v = (l + 2 * w) * (b + 2 * w) - l * b
    put(f"A path of width {w} cm runs around a rectangle of length {l} cm and breadth {b} cm. Find the area of the path.",
        f"{l} ছে.মি. দীঘ আৰু {b} ছে.মি. প্ৰস্থৰ আয়তৰ চাৰিওফালে {w} ছে.মি. প্ৰস্থৰ পথ আছে। পথৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_rectangle_path", [l, b, w]),
        f"Outer area = ({l}+2x{w}) x ({b}+2x{w}) = {(l+2*w)*(b+2*w)}; inner = {l*b}; path = {v} cm2.",
        f"বাহ্য কালি = ({l}+2x{w}) x ({b}+2x{w}) = {(l+2*w)*(b+2*w)}; অন্ত = {l*b}; পথ = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 16. Perimeter of an equilateral triangle
for a in [37, 43, 56, 68, 79, 94]:
    v = 3 * a
    put(f"Find the perimeter of an equilateral triangle of side {a} cm.",
        f"{a} ছে.মি. বাহুৰ সমবাহু ত্ৰিভুজৰ পৰিসীমা নিৰ্ণয় কৰা।",
        v, ("perimeter_equilateral", [a]),
        f"Perimeter = 3 x {a} = {v} cm.", f"পৰিসীমা = ৩ x {a} = {v} ছে.মি.।", unit=" cm")

# 17. Area of a square from its diagonal
for d in [24, 28, 32, 36, 40, 44]:
    v = Fraction(d * d, 2)
    put(f"Find the area of a square whose diagonal is {d} cm.",
        f"যি বৰ্গৰ কৰ্ণ {d} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_square_diagonal", [d]),
        f"Area = {d}² / 2 = {num_str(v)} cm2.", f"কালি = {d}² / ২ = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 18. Diagonal of a rectangle
for l, b in [(9, 40), (12, 35), (20, 21), (28, 45), (33, 56), (39, 80)]:
    v = isqrt(l * l + b * b)
    assert v * v == l * l + b * b
    put(f"Find the diagonal of a rectangle of length {l} cm and breadth {b} cm.",
        f"{l} ছে.মি. দীঘ আৰু {b} ছে.মি. প্ৰস্থৰ আয়তৰ কৰ্ণ নিৰ্ণয় কৰা।",
        v, ("rectangle_diagonal", [l, b]),
        f"Diagonal = sqrt({l}² + {b}²) = {v} cm.", f"কৰ্ণ = sqrt({l}² + {b}²) = {v} ছে.মি.।", unit=" cm")

# 19. Area of a circle from its diameter
for d in [42, 56, 70, 84, 98, 112]:
    r = d // 2
    v = Fraction(22 * r * r, 7)
    put(f"Find the area of a circle whose diameter is {d} cm. (Use pi = 22/7)",
        f"যি বৃত্তৰ ব্যাস {d} ছে.মি., তাৰ কালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("area_circle_diameter", [d]),
        f"Radius = {r} cm; area = 22/7 x {r} x {r} = {num_str(v)} cm2.",
        f"ব্যাসাৰ্ধ = {r} ছে.মি.; কালি = ২২/৭ x {r} x {r} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 20. Area of a square from its perimeter
for P in [148, 172, 224, 272, 316, 376]:
    v = Fraction(P * P, 16)
    put(f"The perimeter of a square is {P} cm. Find its area.",
        f"এটা বৰ্গৰ পৰিসীমা {P} ছে.মি.। ইয়াৰ কালি নিৰ্ণয় কৰা।",
        v, ("area_square_perimeter", [P]),
        f"Side = {P}/4 = {P//4} cm; area = {P//4} x {P//4} = {num_str(v)} cm2.",
        f"বাহু = {P}/৪ = {P//4} ছে.মি.; কালি = {P//4} x {P//4} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

write_bank("area-perimeter-2d", rows)

import json as _json
import re as _re
_p = "data/exams/assam-police-combo/elementary-mathematics/area-perimeter-2d/question-001.json"
_d = _json.load(open(_p, encoding="utf-8"))
for _q in _d:
    for _o in _q["options"]:
        _o["as"] = _o["as"].replace("cm2", "বৰ্গ ছে.মি.").replace("cm২", "বৰ্গ ছে.মি.").replace("ছে.মি.২", "বৰ্গ ছে.মি.").replace("ছে.মি.2", "বৰ্গ ছে.মি.").replace("cm", "ছে.মি.")
    for _lang in ("as",):
        _q["explanation"][_lang] = _q["explanation"][_lang].replace("cm2", "বৰ্গ ছে.মি.").replace("cm", "ছে.মি.")
_json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
