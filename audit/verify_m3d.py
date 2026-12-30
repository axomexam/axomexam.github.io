#!/usr/bin/env python3
"""Mensuration 3D: recompute every row, name the trap behind each wrong option, write both languages."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/algebra-geometry/mensuration-3d/question-001.json'
PI = 22 / 7
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'


def show(x):
    if abs(x - round(x)) < 5e-3:
        return str(int(round(x)))
    return f'{x:.2f}'.rstrip('0').rstrip('.')


def near(a, b):
    # the file rounds some answers to whole numbers, so half a unit is the tolerance
    return abs(a - b) < 0.5


# every row: (answer, {value: what that value is}, formula text en, formula text as)
rows = {}


def put(i, ans, cands, fen, fas):
    rows[i] = (ans, cands, fen, fas)


for i, q in enumerate(qs):
    s = q['q']['en']
    m = re.search(r'diagonal of a cube of side (\d+) cm', s)
    if m:
        a = int(m.group(1))
        put(i, f'{a}√3', {f'{a}√2': 'the diagonal of one face', f'{3 * a}': 'three times the side',
                          f'{a * a}√3': 'the square of the side times √3'},
            f'side × √3 = {a}√3', f'বাহু × √3 = {a}√3')
        continue
    m = re.search(r'diagonal of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if m:
        l, b, h = map(int, m.groups())
        put(i, show(math.sqrt(l * l + b * b + h * h)),
            {str(l + b + h): 'the sum of the three dimensions',
             show(math.sqrt(l * l + b * b)): 'the diagonal of the base only',
             show(2 * (l + b + h)): 'twice the sum of the three dimensions'},
            f'√(l² + b² + h²) = √({l * l} + {b * b} + {h * h})',
            f'√(l² + b² + h²) = √({l * l} + {b * b} + {h * h})')
        continue
    m = re.search(r'sphere of radius (\d+) cm is melted and recast into small spheres of radius (\d+) cm', s)
    if m:
        R, r = map(int, m.groups())
        put(i, (R / r) ** 3, {(R / r) ** 2: 'the square of the ratio, which is the surface rule',
                              R / r: 'the ratio of the radii themselves', (R / r) ** 3 * 2: 'twice the right number'},
            f'(R/r)³ = ({R}/{r})³', f'(R/r)³ = ({R}/{r})³')
        continue
    m = re.search(r'cube of side (\d+) cm', s)
    if m:
        a = int(m.group(1))
        if 'volume' in s:
            put(i, a ** 3, {6 * a * a: 'the total surface area', a * a: 'the area of one face',
                            12 * a: 'the total length of the twelve edges', 4 * a: 'the perimeter of one face'},
                f'side³ = {a}³', f'বাহু³ = {a}³')
        else:
            put(i, 6 * a * a, {a ** 3: 'the volume', a * a: 'the area of one face',
                               4 * a * a: 'four faces only', 12 * a: 'the total length of the twelve edges'},
                f'6 × side² = 6 × {a}²', f'6 × বাহু² = 6 × {a}²')
        continue
    m = re.search(r'cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if m:
        l, b, h = map(int, m.groups())
        v = l * b * h
        tsa = 2 * (l * b + b * h + h * l)
        if 'volume' in s:
            put(i, v, {tsa: 'the total surface area', l + b + h: 'the sum of the three dimensions',
                       l * b: 'the area of one face', 2 * (l + b + h): 'twice the sum of the three dimensions'},
                f'l × b × h = {l} × {b} × {h}', f'l × b × h = {l} × {b} × {h}')
        else:
            put(i, tsa, {v: 'the volume', l * b + b * h + h * l: 'only half of the surface area',
                         2 * (l + b + h): 'twice the sum of the three dimensions',
                         l * b: 'the area of one face'},
                f'2(lb + bh + hl) = 2({l}×{b} + {b}×{h} + {h}×{l})',
                f'2(lb + bh + hl) = 2({l}×{b} + {b}×{h} + {h}×{l})')
        continue
    m = re.search(r'cylinder of radius (\d+) cm and height (\d+) cm', s)
    if m:
        r, h = map(int, m.groups())
        if 'curved surface' in s:
            put(i, 2 * PI * r * h, {PI * r * r * h: 'the volume', PI * r * r: 'the area of one circular end',
                                    2 * PI * r * (h + r): 'the total surface area', 2 * PI * r: 'the circumference'},
                f'2πrh = 2 × 22/7 × {r} × {h}', f'2πrh = 2 × 22/7 × {r} × {h}')
        else:
            put(i, PI * r * r * h, {2 * PI * r * h: 'the curved surface area', PI * r * r: 'the area of one end',
                                    2 * PI * r * (h + r): 'the total surface area',
                                    2 * PI * r: 'the circumference of the base'},
                f'πr²h = 22/7 × {r}² × {h}', f'πr²h = 22/7 × {r}² × {h}')
        continue
    m = re.search(r'cone of radius (\d+) cm and (height|slant height) (\d+) cm', s)
    if m:
        r, kind, x = int(m.group(1)), m.group(2), int(m.group(3))
        if kind == 'height':
            v = PI * r * r * x / 3
            l = math.hypot(r, x)
            put(i, v, {PI * r * r * x: 'the volume of a cylinder of the same radius and height',
                       PI * r * l: 'the curved surface area', PI * r * r: 'the area of the base',
                       PI * r * r * x / 2: 'half of the cylinder volume'},
                f'(1/3)πr²h = 22/7 × {r}² × {x} ÷ 3', f'(1/3)πr²h = 22/7 × {r}² × {x} ÷ 3')
        else:
            put(i, PI * r * x, {2 * PI * r * x: 'twice the curved surface area',
                                PI * r * r: 'the area of the base', PI * r * r * x / 3: 'a volume, not an area',
                                2 * PI * r: 'the circumference of the base'},
                f'πrl = 22/7 × {r} × {x}', f'πrl = 22/7 × {r} × {x}')
        continue
    m = re.search(r'hemisphere of radius (\d+) cm', s)
    if m:
        r = int(m.group(1))
        if 'volume' in s:
            put(i, 2 * PI * r ** 3 / 3, {4 * PI * r ** 3 / 3: 'the volume of the whole sphere',
                                         3 * PI * r * r: 'the total surface area', 2 * PI * r * r: 'the curved surface only'},
                f'(2/3)πr³ = 2 × 22/7 × {r}³ ÷ 3', f'(2/3)πr³ = 2 × 22/7 × {r}³ ÷ 3')
        else:
            put(i, 3 * PI * r * r, {2 * PI * r * r: 'the curved surface only, without the flat circular face',
                                    4 * PI * r * r: 'the surface of the whole sphere', PI * r * r: 'one circle only',
                                    2 * PI * r ** 3 / 3: 'a volume, not an area'},
                f'3πr² = 3 × 22/7 × {r}²', f'3πr² = 3 × 22/7 × {r}²')
        continue
    m = re.search(r'sphere of radius (\d+) cm', s)
    if m:
        r = int(m.group(1))
        if 'volume' in s:
            put(i, 4 * PI * r ** 3 / 3, {4 * PI * r * r: 'the surface area', 2 * PI * r ** 3 / 3: 'the volume of a hemisphere',
                                         PI * r ** 3 * 4 / 3 / 2: 'half the sphere volume'},
                f'(4/3)πr³ = 4 × 22/7 × {r}³ ÷ 3', f'(4/3)πr³ = 4 × 22/7 × {r}³ ÷ 3')
        else:
            put(i, 4 * PI * r * r, {PI * r * r: 'the area of one great circle', 2 * PI * r * r: 'a hemisphere surface',
                                    4 * PI * r ** 3 / 3: 'the volume', 2 * PI * r: 'the circumference'},
                f'4πr² = 4 × 22/7 × {r}²', f'4πr² = 4 × 22/7 × {r}²')
        continue
    m = re.search(r'triangular prism whose triangular base has base (\d+) cm and height (\d+) cm, and whose length is (\d+) cm', s)
    if m:
        b, h, ln = map(int, m.groups())
        put(i, b * h * ln / 2, {b * h * ln: 'the base times the length, forgetting the half',
                                b * h: 'the area of the triangular base only',
                                b * h * ln / 4: 'a quarter instead of a half',
                                (b + h) * ln: 'the sum of base and height times the length'},
            f'(1/2 × base × height) × length = (1/2 × {b} × {h}) × {ln}',
            f'(1/2 × ভূমি × উচ্চতা) × দীঘ = (1/2 × {b} × {h}) × {ln}')
        continue
    m = re.search(r'square pyramid with base side (\d+) cm and height (\d+) cm', s)
    if m:
        a, h = map(int, m.groups())
        put(i, a * a * h / 3, {a * a * h: 'the base area times the height, forgetting the third',
                               a * a * h / 2: 'a half instead of a third', a * a: 'the base area only'},
            f'(1/3) × base² × height = (1/3) × {a}² × {h}', f'(1/3) × ভূমি² × উচ্চতা = (1/3) × {a}² × {h}')
        continue
    m = re.search(r'radius of a sphere is multiplied by (\d+), by what factor does its volume', s)
    if m:
        k = int(m.group(1))
        put(i, k ** 3, {k: 'the factor for the radius itself', k * k: 'the factor for the surface area',
                        k ** 3 + k: 'the cube plus the factor'},
            f'the volume grows with the cube of the radius, so {k}³', f'আয়তন ব্যাসাৰ্ধৰ ঘনৰ লগে বাঢ়ে, গতিকে {k}³')
        continue
    raise SystemExit(f'unparsed row {i}: {s}')

bad = []
for i, q in enumerate(qs):
    ans, cands, fen, fas = rows[i]
    key = q['options'][q['correct']]['en']
    got = key.split()[0].replace('cm³', '').replace('cm²', '').replace('cm', '').strip()
    if isinstance(ans, str):
        if got.replace(' ', '') != ans.replace(' ', ''):
            bad.append((i, ans, key))
    else:
        try:
            g = float(got)
        except ValueError:
            bad.append((i, 'unparsed option ' + key, key))
            continue
        if not near(g, ans):
            bad.append((i, show(ans), key))
print('rows', len(rows), 'wrong', len(bad), bad[:6])
json.dump({str(k): [v[0] if isinstance(v[0], str) else show(v[0]), v[1], v[2], v[3]] for k, v in rows.items()},
          open('/tmp/m3d-rows.json', 'w', encoding='utf8'), ensure_ascii=False)
