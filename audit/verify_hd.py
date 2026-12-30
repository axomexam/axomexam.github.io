#!/usr/bin/env python3
"""Height and distance: recompute every row."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/algebra-geometry/height-distance/question-001.json'
qs = json.load(open(P, encoding='utf8'))
TAN = {30: 1 / math.sqrt(3), 45: 1.0, 60: math.sqrt(3)}
SQ = {1: '', 2: '√2', 3: '√3'}


def val_of(t):
    """'20√3 m' -> 34.64, '15(√3+1) m' -> 40.98, '30 m' -> 30."""
    e = t.replace('m', '').replace(' ', '')
    e = e.replace('√3', 's3').replace('√2', 's2')
    e = re.sub(r'(\d|\))(?=[s(])', r'\1*', e)
    try:
        return float(eval(e, {'__builtins__': {}}, {'s3': math.sqrt(3), 's2': math.sqrt(2)}))
    except Exception:
        return None


ROWS = {}
for i, q in enumerate(qs):
    s = re.sub(r'\bmetres\b', 'm', q['q']['en'])
    if (m := re.search(r'[Ff]rom a point (\d+) m (?:away )?from (?:its foot|the foot of a tower).*?is (\d+)°', s)):
        d, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('height', d * TAN[th], (d, th))
    elif (m := re.search(r'angle of elevation of the top of a tower from a point (\d+) m away', s)):
        d, th = int(m.group(1)), int(re.search(r'is (\d+)°', s).group(1))
        ROWS[i] = ('height', d * TAN[th], (d, th))
    elif (m := re.search(r'angle of depression of a boat (\d+) m away from the base is (\d+)°', s)):
        d, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('height', d * TAN[th], (d, th))
    elif (m := re.search(r'tower (\d+) m high casts a shadow when the angle of elevation of the sun is (\d+)°', s)):
        h, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('shadow', h / TAN[th], (h, th))
    elif (m := re.search(r'ladder (\d+) m long makes an angle of (\d+)° with the ground', s)):
        L, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('ladder', L * math.sin(math.radians(th)), (L, th))
    elif (m := re.search(r'is (\d+)°\. On moving (\d+) m towards the tower, it becomes (\d+)°', s)):
        a, x, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        ROWS[i] = ('closer', x / (1 / TAN[a] - 1 / TAN[b]), (a, x, b))
    elif (m := re.search(r'tower (\d+) m high, the angle of depression of the top of another tower (\d+) m high is (\d+)°', s)):
        H, h, th = int(m.group(1)), int(m.group(2)), int(m.group(3))
        ROWS[i] = ('twotowers', (H - h) / TAN[th], (H, h, th))
    elif (m := re.search(r'tree (\d+) m tall breaks.*distance of (\d+(?:√\d)?) m from the foot, making an angle of (\d+)°', s)):
        H, dist, th = int(m.group(1)), m.group(2), int(m.group(3))
        L = val_of(dist) / math.cos(math.radians(th))
        ROWS[i] = ('tree', H - L, (H, dist, th, L))
    elif (m := re.search(r'tower (\d+) m high from a point on the ground is (\d+)°', s)):
        h, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('distance', h / TAN[th], (h, th))
    elif (m := re.search(r'aeroplane is flying at a height of (\d+) m.*is (\d+)°', s)):
        h, th = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('distance', h / TAN[th], (h, th))
    elif (m := re.search(r'tower (\d+) m high, the angles of depression of two objects on opposite sides are (\d+)° and (\d+)°', s)):
        h, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        ROWS[i] = ('opposite', h * (1 / TAN[a] + 1 / TAN[b]), (h, a, b))
    elif (m := re.search(r'tower (\d+) m high, the angle of depression of its top is (\d+)°|tower from a point (\d+) m away from its foot is (\d+)°', s)):
        raise SystemExit(f'shape not handled {i}: {s}')
    else:
        raise SystemExit(f'unparsed {i}: {s}')

if __name__ == '__main__':
    bad = []
    for i, q in enumerate(qs):
        kind, val, extra = ROWS[i]
        key = q['options'][q['correct']]['en']
        got = val_of(key)
        if got is None or abs(got - val) > 0.05:
            bad.append((i, round(val, 2), key, round(got, 2) if got else None))
    print('rows', len(ROWS), 'wrong', len(bad))
    for b in bad:
        print('  ', b)
