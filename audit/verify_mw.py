#!/usr/bin/env python3
"""Recompute the mirror / water image keys from the transforms each option applies to the given drawing."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'
qs = json.load(open(P, encoding='utf8'))

R_X = (-1, 0, 100, 0, 1, 0)      # mirror image: x -> 100 - x
R_Y = (1, 0, 0, 0, -1, 100)      # water image: y -> 100 - y


def mul(a, b):
    return (a[0] * b[0] + a[1] * b[3], a[0] * b[1] + a[1] * b[4], a[0] * b[2] + a[1] * b[5] + a[2],
            a[3] * b[0] + a[4] * b[3], a[3] * b[1] + a[4] * b[4], a[3] * b[2] + a[4] * b[5] + a[5])


def op(t):
    t = t.strip()
    m = re.fullmatch(r'translate\(([-\d.]+)[ ,]+([-\d.]+)\)', t)
    if m:
        return (1, 0, float(m.group(1)), 0, 1, float(m.group(2)))
    m = re.fullmatch(r'scale\(([-\d.]+)(?:[ ,]+([-\d.]+))?\)', t)
    if m:
        sx = float(m.group(1))
        sy = float(m.group(2)) if m.group(2) else sx
        return (sx, 0, 0, 0, sy, 0)
    m = re.fullmatch(r'rotate\(([-\d.]+)(?:[ ,]+([-\d.]+)[ ,]+([-\d.]+))?\)', t)
    if m:
        a = math.radians(float(m.group(1)))
        c, s = round(math.cos(a), 9), round(math.sin(a), 9)
        r = (c, -s, 0, s, c, 0)
        if m.group(2):
            cx, cy = float(m.group(2)), float(m.group(3))
            r = mul(mul((1, 0, cx, 0, 1, cy), r), (1, 0, -cx, 0, 1, -cy))
        return r
    raise SystemExit('unknown transform ' + t)


def net(fig):
    m = (1, 0, 0, 0, 1, 0)
    for t in re.findall(r'transform="([^"]+)"', fig):
        for piece in re.findall(r'\w+\([^)]*\)', t):
            m = mul(m, op(piece))
    return tuple(round(v, 6) for v in m)


def same(a, b, tol=1e-6):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def body(fig):
    """the drawing itself, with the wrapping transform groups removed"""
    return re.sub(r'<g transform="[^"]*">|</g>', '', fig)


stats = {'figure': 0, 'text': 0}
bad = []
for i, q in enumerate(qs):
    if 'fig' not in q:
        stats['text'] += 1
        continue
    stats['figure'] += 1
    given = net(q['fig'])
    want = mul(R_X if 'mirror image' in q['q']['en'] else R_Y, given)
    bodies = {body(o['fig']) for o in q['options']}
    if len(bodies) != 1:
        bad.append((i, 'options do not share one drawing', len(bodies)))
        continue
    hits = [j for j, o in enumerate(q['options']) if same(net(o['fig']), want)]
    if hits != [q['correct']]:
        bad.append((i, f'options matching the expected reflection: {hits}', q['correct']))

print('figure rows', stats['figure'], 'text rows', stats['text'], 'mismatch', len(bad))
for b in bad[:12]:
    print('  ', b)
