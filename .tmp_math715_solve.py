# -*- coding: utf-8 -*-
"""Independent recomputation of the 150 RRB NTPC mathematics items."""
import json, re, math
from fractions import Fraction as F

P = 'data/exam-mock-sets/extra/rrb-ntpc/mathematics/question-001.json'
d = json.load(open(P, encoding='utf8'))


def num(s):
    s = s.replace(',', '').replace('₹', '').replace('Rs', '')
    m = re.search(r'-?\d+(?:\.\d+)?', s)
    return float(m.group()) if m else None


def derive(q):
    """Return (value, tolerance, unit-note) computed from the stem alone."""
    s = q['q']['en']
    # 1. successive percentage
    m = re.match(r'A number is increased by (\d+)%, then decreased by (\d+)%, and finally increased by (\d+)%', s)
    if m:
        a, b, c = (int(x) for x in m.groups())
        net = (1 + a / 100) * (1 - b / 100) * (1 + c / 100) - 1
        return net * 100, 'pct'
    # 2. two articles, same SP, +x% and -x%
    m = re.match(r'A trader sells two articles, each for ₹(\d+)\. On one he gains (\d+)% and on the other he loses (\d+)%', s)
    if m:
        x = int(m.group(2))
        return -(x * x) / 100, 'loss-pct'
    # 3. CI - SI for 2 years given P, r
    m = re.match(r'The difference between compound interest and simple interest on ₹(\d+) at (\d+)% per annum for (\d) years', s)
    if m:
        Pv, r, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
        ci = Pv * (1 + r / 100) ** n - Pv
        si = Pv * r * n / 100
        return ci - si, 'abs'
    # 4. given the difference, find the sum (2 years)
    m = re.match(r'The difference between compound interest and simple interest on a sum at (\d+)% per annum for 2 years is ₹(\d+)', s)
    if m:
        r, diff = int(m.group(1)), int(m.group(2))
        return diff / (r / 100) ** 2, 'abs'
    # 5. A+B, B+C, C+A -> A alone
    m = re.match(r'A and B can finish a work in (\d+) days, B and C in (\d+) days, and C and A in (\d+) days', s)
    if m:
        ab, bc, ca = (int(x) for x in m.groups())
        a = (F(1, ab) + F(1, ca) - F(1, bc)) / 2
        return float(1 / a), 'days'
    # 6. two inlets and a waste pipe
    m = re.match(r'Two inlet pipes fill a tank in (\d+) and (\d+) minutes, while a waste pipe empties the full tank in (\d+) minutes', s)
    if m:
        p1, p2, w = (int(x) for x in m.groups())
        rate = F(1, p1) + F(1, p2) - F(1, w)
        return float(1 / rate), 'min'
    # 7. average speed, two equal halves
    m = re.match(r'A car covers the first half of a journey at (\d+) km/h and the second half at (\d+) km/h', s)
    if m:
        v1, v2 = (int(x) for x in m.groups())
        return 2 * v1 * v2 / (v1 + v2), 'kmh'
    # 8. train crossing a platform
    m = re.match(r'A train (\d+) m long is running at (\d+) km/h\. How many seconds will it take to cross a platform (\d+) m long', s)
    if m:
        L, v, plat = (int(x) for x in m.groups())
        return (L + plat) / (v * 5 / 18), 'sec'
    # 9. largest figure as a percentage of the total
    m = re.match(r'[^.]+ are: ([\d, ]+)\. The largest figure is what percentage of the total', s)
    if m:
        vals = [int(x) for x in re.findall(r'\d+', m.group(1))]
        return max(vals) / sum(vals) * 100, 'pct'
    # 10. boat: distance each way, total time, stream speed -> still-water speed
    m = re.match(r'A boat covers (\d+) km downstream and returns to the starting point in ([\d.]+) hours\. If the speed of the stream is (\d+) km/h', s)
    if m:
        dist, t, st = float(m.group(1)), float(m.group(2)), float(m.group(3))
        # dist/(b+st) + dist/(b-st) = t  ->  t b^2 - 2 dist b + t st^2 = 0
        A, B, C = t, -2 * dist, -t * st * st
        disc = B * B - 4 * A * C
        return (-B + math.sqrt(disc)) / (2 * A), 'kmh'
    # 11. boat round trip average speed
    m = re.match(r"A boat travels (\d+) km downstream and returns the same distance upstream\. If the boat's speed in still water is ([\d.]+) km/h and the stream is ([\d.]+) km/h", s)
    if m:
        b, st = float(m.group(2)), float(m.group(3))
        return (b * b - st * st) / b, 'kmh'
    # 12. milk replacement
    m = re.match(r'A vessel holds (\d+) litres of (?:pure )?milk\. (\d+) litres (?:are drawn out and replaced by water|are removed and replaced by water)(?:, and this is repeated|, and the process is repeated) (\d) times', s)
    if m:
        V, k, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
        milk = V * (1 - k / V) ** n
        return (milk, V), ('milk' if 'How much milk is left' in s else 'ratio')
    # 13. sphere recast
    m = re.match(r'A solid sphere of radius ([\d.]+) cm is melted and recast into small spheres of radius ([\d.]+) cm', s)
    if m:
        R, r = float(m.group(1)), float(m.group(2))
        return (R / r) ** 3, 'count'
    # 14. cylinder into cuboid
    m = re.match(r'A cylindrical vessel of radius ([\d.]+) cm and height ([\d.]+) cm is full of water\. The water is poured into a cuboidal tank of base ([\d.]+) cm × ([\d.]+) cm', s)
    if m:
        r, h, a, b = (float(x) for x in m.groups())
        return (22 / 7) * r * r * h / (a * b), 'cm'
    # 15. painted cube, two faces
    m = re.match(r'A cube is painted on all faces and then cut into (\d)³', s)
    if m:
        n = int(m.group(1))
        return 12 * (n - 2), 'count'
    # 16. x + 1/x -> x^2 + 1/x^2 or x^3 + 1/x^3
    m = re.match(r'Given x \+ 1/x = (\d+), what is the value of x² \+ 1/x²', s)
    if m:
        k = int(m.group(1))
        return k * k - 2, 'abs'
    m = re.match(r'When x \+ 1/x = (\d+), find the value of x³ \+ 1/x³', s)
    if m:
        k = int(m.group(1))
        return k ** 3 - 3 * k, 'abs'
    # 17. rationalise 1/(sqrt a + sqrt b)
    m = re.match(r'The value of 1/\(√(\d+) \+ √(\d+)\)', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return (a, b, a - b), 'radical'
    # 18. tan -> (sin+cos)/(sin-cos)
    m = re.match(r'If tan θ = (\d+)/(\d+), then the value of \(sin θ \+ cos θ\)/\(sin θ − cos θ\)', s)
    if m:
        p, q = int(m.group(1)), int(m.group(2))
        return (p + q) / (p - q), 'abs'
    # 19. sin + cos -> sin cos
    m = re.match(r'If sin θ \+ cos θ = ([\d.]+), then the value of sin θ cos θ', s)
    if m:
        sv = float(m.group(1))
        return (sv * sv - 1) / 2, 'abs'
    return None, 'UNPARSED'


def check(i, q):
    val, kind = derive(q)
    key = q['options'][q['correct']]['en']
    if kind == 'UNPARSED':
        return ('UNPARSED', None, key)
    if kind == 'radical':
        a, b, diff = val
        want = '(√%g − √%g)/%g' % (a, b, diff)
        return ('OK' if key.replace(' ', '') == want.replace(' ', '') else 'DIFF', want, key)
    if kind == 'milk':
        milk = val[0]
        kv = num(key)
        return ('OK' if kv is not None and abs(kv - milk) < 0.006 else 'DIFF', '%.2f' % milk, key)
    if kind == 'ratio':
        V = val[1]
        milk = F(int(round(val[0] * 1000)), 1000)
        water = F(V) - milk
        red = '%d : %d' % ((milk / milk.numerator * milk.numerator / milk.denominator).numerator if False else (milk / water).numerator,
                           (milk / water).denominator)
        m = re.search(r'(\d+) : (\d+)', key)
        if not m:
            return ('DIFF', red, key)
        return ('OK' if red.replace(' ', '') == key.replace(' ', '') else 'DIFF', red, key)
    if kind in ('pct', 'loss-pct'):
        v = abs(val)
        kv = num(key)
        ok = kv is not None and abs(kv - v) < 0.006
        if kind == 'pct' and ('increase' in key or 'decrease' in key):
            ok = ok and (('increase' in key) == (val > 0))
        if kind == 'loss-pct':
            ok = ok and 'loss' in key
        return ('OK' if ok else 'DIFF', '%.4f' % val, key)
    kv = num(key)
    if kv is None:
        return ('DIFF', val, key)
    return ('OK' if abs(kv - val) < 0.006 else 'DIFF', val, key)


res = {}
for i, q in enumerate(d):
    st, want, key = check(i, q)
    res[i] = (st, want, key)
    if st != 'OK':
        print(i, st, '| derived:', want, '| keyed:', key)
print('OK', sum(1 for v in res.values() if v[0] == 'OK'), 'of', len(d))
