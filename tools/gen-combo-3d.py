#!/usr/bin/env python3
"""Surface Area & Volume of 3D Shapes bank: 20 families, six each."""

from fractions import Fraction
from math import isqrt
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, unit=""):
    add(rows, en, as_, f"{num_str(v)}{unit}", dists(v, suffix=unit), exp_en, exp_as, verify)


# 1. Volume of a cube (sample family)
for a in [12, 15, 18, 21, 24, 27]:
    v = a ** 3
    put(f"Find the volume of a cube whose side is {a} cm.",
        f"যি ঘনকৰ বাহু {a} ছে.মি., তাৰ আয়তন নিৰ্ণয় কৰা।",
        v, ("cube_volume", [a]),
        f"Volume = {a} x {a} x {a} = {v} cm3.",
        f"আয়তন = {a} x {a} x {a} = {v} ঘন ছে.মি.।", unit=" cm3")

# 2. Surface area of a cube
for a in [12, 15, 18, 21, 24, 27]:
    v = 6 * a * a
    put(f"Find the surface area of a cube whose side is {a} cm.",
        f"যি ঘনকৰ বাহু {a} ছে.মি., তাৰ পৃষ্ঠকালি নিৰ্ণয় কৰা।",
        v, ("cube_surface", [a]),
        f"Surface area = 6 x {a}² = {v} cm2.", f"পৃষ্ঠকালি = 6 x {a}² = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 3. Volume of a cuboid
for l, b, h in [(12, 9, 7), (15, 11, 8), (18, 13, 10), (21, 15, 12), (24, 17, 14), (27, 19, 16)]:
    v = l * b * h
    put(f"Find the volume of a cuboid of length {l} cm, breadth {b} cm and height {h} cm.",
        f"{l} ছে.মি. দীঘ, {b} ছে.মি. প্ৰস্থ আৰু {h} ছে.মি. উচ্চতাৰ ঘনকৰ আয়তন নিৰ্ণয় কৰা।",
        v, ("cuboid_volume", [l, b, h]),
        f"Volume = {l} x {b} x {h} = {v} cm3.", f"আয়তন = {l} x {b} x {h} = {v} ঘন ছে.মি.।", unit=" cm3")

# 4. Surface area of a cuboid
for l, b, h in [(12, 9, 7), (15, 11, 8), (18, 13, 10), (21, 15, 12), (24, 17, 14), (27, 19, 16)]:
    v = 2 * (l * b + b * h + h * l)
    put(f"Find the total surface area of a cuboid of length {l} cm, breadth {b} cm and height {h} cm.",
        f"{l} ছে.মি. দীঘ, {b} ছে.মি. প্ৰস্থ আৰু {h} ছে.মি. উচ্চতাৰ ঘনকৰ মুঠ পৃষ্ঠকালি নিৰ্ণয় কৰা।",
        v, ("cuboid_surface", [l, b, h]),
        f"Surface area = 2({l}x{b} + {b}x{h} + {h}x{l}) = {v} cm2.",
        f"পৃষ্ঠকালি = 2({l}x{b} + {b}x{h} + {h}x{l}) = {v} বৰ্গ ছে.মি.।", unit=" cm2")

# 5. Volume of a cylinder
for r, h in [(28, 15), (35, 12), (42, 10), (49, 8), (56, 6), (63, 5)]:
    v = Fraction(22 * r * r * h, 7)
    put(f"Find the volume of a cylinder of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ চুঙাৰ আয়তন নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cylinder_volume", [r, h]),
        f"Volume = 22/7 x {r}² x {h} = {num_str(v)} cm3.",
        f"আয়তন = 22/7 x {r}² x {h} = {num_str(v)} ঘন ছে.মি.।", unit=" cm3")

# 6. Total surface area of a cylinder
for r, h in [(14, 20), (21, 15), (28, 10), (35, 8), (42, 6), (49, 4)]:
    v = Fraction(44 * r * (r + h), 7)
    put(f"Find the total surface area of a cylinder of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ চুঙাৰ মুঠ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cylinder_surface", [r, h]),
        f"Surface area = 2 x 22/7 x {r} x ({r}+{h}) = {num_str(v)} cm2.",
        f"পৃষ্ঠকালি = 2 x 22/7 x {r} x ({r}+{h}) = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 7. Curved surface area of a cylinder
for r, h in [(14, 25), (21, 18), (28, 15), (35, 12), (42, 9), (49, 6)]:
    v = Fraction(44 * r * h, 7)
    put(f"Find the curved surface area of a cylinder of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ চুঙাৰ বক্ৰ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cylinder_curved", [r, h]),
        f"Curved area = 2 x 22/7 x {r} x {h} = {num_str(v)} cm2.",
        f"বক্ৰ পৃষ্ঠকালি = 2 x 22/7 x {r} x {h} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 8. Surface area of a sphere
for r in [56, 63, 70, 77, 84, 91]:
    v = Fraction(88 * r * r, 7)
    put(f"Find the surface area of a sphere of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ গোলকৰ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("sphere_surface", [r]),
        f"Surface area = 4 x 22/7 x {r}² = {num_str(v)} cm2.",
        f"পৃষ্ঠকালি = 4 x 22/7 x {r}² = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 9. Volume of a sphere
for r in [63, 84, 105, 126, 147, 168]:
    v = Fraction(88 * r ** 3, 21)
    put(f"Find the volume of a sphere of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ গোলকৰ আয়তন নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("sphere_volume", [r]),
        f"Volume = 4/3 x 22/7 x {r}³ = {num_str(v)} cm3.",
        f"আয়তন = 4/3 x 22/7 x {r}³ = {num_str(v)} ঘন ছে.মি.।", unit=" cm3")

# 10. Volume of a cone
for r, h in [(21, 12), (28, 9), (35, 15), (42, 8), (49, 6), (56, 3)]:
    v = Fraction(22 * r * r * h, 21)
    put(f"Find the volume of a cone of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ শংকুৰ আয়তন নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cone_volume", [r, h]),
        f"Volume = 1/3 x 22/7 x {r}² x {h} = {num_str(v)} cm3.",
        f"আয়তন = 1/3 x 22/7 x {r}² x {h} = {num_str(v)} ঘন ছে.মি.।", unit=" cm3")

# 11. Curved surface area of a cone
for r, h in [(28, 45), (35, 12), (42, 56), (56, 33), (63, 16), (70, 24)]:
    l = isqrt(r * r + h * h)
    v = Fraction(22 * r * l, 7)
    put(f"Find the curved surface area of a cone of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ শংকুৰ বক্ৰ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cone_curved", [r, h]),
        f"Slant height = {l} cm; curved area = 22/7 x {r} x {l} = {num_str(v)} cm2.",
        f"তির্যক উচ্চতা = {l} ছে.মি.; বক্ৰ পৃষ্ঠকালি = 22/7 x {r} x {l} = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 12. Total surface area of a cone
for r, h in [(28, 45), (35, 12), (42, 56), (56, 33), (63, 16), (70, 24)]:
    l = isqrt(r * r + h * h)
    v = Fraction(22 * r * (l + r), 7)
    put(f"Find the total surface area of a cone of radius {r} cm and height {h} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধ আৰু {h} ছে.মি. উচ্চতাৰ শংকুৰ মুঠ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("cone_total", [r, h]),
        f"Slant height = {l} cm; total area = 22/7 x {r} x ({l}+{r}) = {num_str(v)} cm2.",
        f"তির্যক উচ্চতা = {l} ছে.মি.; মুঠ পৃষ্ঠকালি = 22/7 x {r} x ({l}+{r}) = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 13. Volume of a hemisphere
for r in [63, 84, 105, 126, 147, 168]:
    v = Fraction(44 * r ** 3, 21)
    put(f"Find the volume of a hemisphere of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ অৰ্ধগোলকৰ আয়তন নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("hemisphere_volume", [r]),
        f"Volume = 2/3 x 22/7 x {r}³ = {num_str(v)} cm3.",
        f"আয়তন = 2/3 x 22/7 x {r}³ = {num_str(v)} ঘন ছে.মি.।", unit=" cm3")

# 14. Surface area of a hemisphere
for r in [56, 63, 70, 77, 84, 91]:
    v = Fraction(66 * r * r, 7)
    put(f"Find the total surface area of a hemisphere of radius {r} cm. (Use pi = 22/7)",
        f"{r} ছে.মি. ব্যাসাৰ্ধৰ অৰ্ধগোলকৰ মুঠ পৃষ্ঠকালি নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        v, ("hemisphere_surface", [r]),
        f"Surface area = 3 x 22/7 x {r}² = {num_str(v)} cm2.",
        f"পৃষ্ঠকালি = 3 x 22/7 x {r}² = {num_str(v)} বৰ্গ ছে.মি.।", unit=" cm2")

# 15. Diagonal of a cuboid
for l, b, h in [(12, 16, 21), (24, 32, 42), (36, 48, 63), (48, 64, 84), (60, 80, 105), (72, 96, 126)]:
    v = isqrt(l * l + b * b + h * h)
    assert v * v == l * l + b * b + h * h
    put(f"Find the diagonal of a cuboid of length {l} cm, breadth {b} cm and height {h} cm.",
        f"{l} ছে.মি. দীঘ, {b} ছে.মি. প্ৰস্থ আৰু {h} ছে.মি. উচ্চতাৰ ঘনকৰ কৰ্ণ নিৰ্ণয় কৰা।",
        v, ("cuboid_diagonal", [l, b, h]),
        f"Diagonal = sqrt({l}² + {b}² + {h}²) = {v} cm.",
        f"কৰ্ণ = sqrt({l}² + {b}² + {h}²) = {v} ছে.মি.।", unit=" cm")

# 16. Cube side from volume
for V in [1728, 3375, 5832, 9261, 13824, 19683]:
    a = round(V ** (1 / 3))
    assert a ** 3 == V
    put(f"The volume of a cube is {V} cm3. Find its side.",
        f"এটা ঘনকৰ আয়তন {V} ঘন ছে.মি.। ইয়াৰ বাহু নিৰ্ণয় কৰা।",
        a, ("cube_edge_from_volume", [V]),
        f"Side = cube root of {V} = {a} cm.", f"বাহু = {V} ৰ ঘনমূল = {a} ছে.মি.।", unit=" cm")

# 17. Cube side from surface area
for S in [864, 1350, 1944, 2646, 3456, 4374]:
    a = isqrt(S // 6)
    assert 6 * a * a == S
    put(f"The total surface area of a cube is {S} cm2. Find its side.",
        f"এটা ঘনকৰ মুঠ পৃষ্ঠকালি {S} বৰ্গ ছে.মি.। ইয়াৰ বাহু নিৰ্ণয় কৰা।",
        a, ("cube_edge_from_surface", [S]),
        f"6a² = {S}, so a = {a} cm.", f"6a² = {S}, সেয়ে a = {a} ছে.মি.।", unit=" cm")

# 18. Cylinder radius from volume
for V, h in [(9240, 15), (11088, 8), (12320, 5), (15400, 4), (16632, 3), (15092, 2)]:
    r = isqrt(7 * V // (22 * h))
    assert 22 * r * r * h == 7 * V
    put(f"The volume of a cylinder is {V} cm3 and its height is {h} cm. Find its radius. (Use pi = 22/7)",
        f"এটা চুঙাৰ আয়তন {V} ঘন ছে.মি. আৰু উচ্চতা {h} ছে.মি.। ইয়াৰ ব্যাসাৰ্ধ নিৰ্ণয় কৰা। (pi = 22/7 লোৱা)",
        r, ("cylinder_radius_from_volume", [V, h]),
        f"22/7 x r² x {h} = {V}, so r = {r} cm.",
        f"22/7 x r² x {h} = {V}, সেয়ে r = {r} ছে.মি.।", unit=" cm")

# 19. Cuboid volume from base area
for A, h in [(84, 15), (120, 11), (165, 9), (240, 8), (315, 7), (420, 6)]:
    v = A * h
    put(f"The base area of a cuboid is {A} cm2 and its height is {h} cm. Find its volume.",
        f"এটা ঘনকৰ ভূমি কালি {A} বৰ্গ ছে.মি. আৰু উচ্চতা {h} ছে.মি.। ইয়াৰ আয়তন নিৰ্ণয় কৰা।",
        v, ("cuboid_volume_from_area", [A, h]),
        f"Volume = base area x height = {A} x {h} = {v} cm3.",
        f"আয়তন = ভূমি কালি x উচ্চতা = {A} x {h} = {v} ঘন ছে.মি.।", unit=" cm3")

# 20. Cylinder capacity in litres
for V in [9240, 11088, 12320, 15400, 16632, 15092]:
    v = Fraction(V, 1000)
    put(f"A cylindrical tank has a volume of {V} cm3. Find its capacity in litres.",
        f"এটা চুঙাকৃতি টেংকিৰ আয়তন {V} ঘন ছে.মি.। ইয়াৰ ধাৰণক্ষমতা লিটাৰত নিৰ্ণয় কৰা।",
        v, ("cylinder_capacity_litres", [V]),
        f"1 litre = 1000 cm3, so capacity = {V}/1000 = {num_str(v)} litres.",
        f"1 লিটাৰ = 1000 ঘন ছে.মি., সেয়ে ধাৰণক্ষমতা = {V}/1000 = {num_str(v)} লিটাৰ।", unit=" litres")

write_bank("surface-area-volume-3d", rows)

import json as _json
import re as _re
_p = "data/exams/assam-police-combo/elementary-mathematics/surface-area-volume-3d/question-001.json"
_d = _json.load(open(_p, encoding="utf-8"))
_pat2 = "\u099b\u09c7\\.\u09ae\u09bf\\.[\u09e8 2]"
_pat3 = "\u099b\u09c7\\.\u09ae\u09bf\\.[\u09e9 3]"
def _fix(s):
    s = _re.sub(_pat2, "\u09ac\u09f0\u09cd\u0997 \u099b\u09c7.\u09ae\u09bf.", s)
    s = _re.sub(_pat3, "\u0998\u09a8 \u099b\u09c7.\u09ae\u09bf.", s)
    s = s.replace("cm2", "\u09ac\u09f0\u09cd\u0997 \u099b\u09c7.\u09ae\u09bf.").replace("cm3", "\u0998\u09a8 \u099b\u09c7.\u09ae\u09bf.").replace("cm", "\u099b\u09c7.\u09ae\u09bf.")
    return s
for _q in _d:
    for _o in _q["options"]:
        _o["as"] = _fix(_o["as"])
    _q["explanation"]["as"] = _fix(_q["explanation"]["as"])
_json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
