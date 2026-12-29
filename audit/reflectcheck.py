#!/usr/bin/env python3
"""Check mirror and water image keys by reflecting the figure and matching the options.

The given figure carries a decorative frame and a dashed guide line (grey for the mirror, blue for the
water line); both are skipped. The drawn content is scaled into a 100 by 100 frame, reflected left to right
for a mirror row or top to bottom for a water row, and then compared with every option as an unordered set
of segments, dots and rings. A sound row has exactly one matching option and it is the key.

Usage: reflectcheck.py <data file>
"""
import json
import math
import re
import sys

NUM = r'(-?\d+(?:\.\d+)?)'


def content(svg):
    """segments, dots and rings of the drawn figure, frame and dashed guides skipped"""
    segs, dots, rings = [], [], []
    for m in re.finditer(rf'<line[^>]*x1="{NUM}"[^>]*y1="{NUM}"[^>]*x2="{NUM}"[^>]*y2="{NUM}"([^>]*)', svg):
        x1, y1, x2, y2 = (float(v) for v in m.groups()[:4])
        rest = m.group(5)
        if 'stroke-dasharray' in rest:
            continue
        segs.append(((x1, y1), (x2, y2)))
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', svg):
        pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
        segs.extend(list(zip(pts, pts[1:] + [pts[0]])))
    for m in re.finditer(rf'<circle[^>]*cx="{NUM}"[^>]*cy="{NUM}"[^>]*r="{NUM}"', svg):
        cx, cy, r = (float(v) for v in m.groups())
        dots.append((cx, cy))
    return segs, dots, rings


def normalise(svg):
    segs, dots, rings = content(svg)
    xs = [p[0] for s in segs for p in s] + [d[0] for d in dots]
    ys = [p[1] for s in segs for p in s] + [d[1] for d in dots]
    if not xs:
        return segs, dots, rings
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    sx = 100.0 / (x1 - x0) if x1 > x0 else 1.0
    sy = 100.0 / (y1 - y0) if y1 > y0 else 1.0
    f = lambda p: (round((p[0] - x0) * sx, 1), round((p[1] - y0) * sy, 1))
    segs = [(f(a), f(b)) for a, b in segs]
    dots = [f(d) for d in dots]
    return segs, dots, []


def reflect(svg, kind):
    segs, dots, rings = normalise(svg)
    if kind == 'mirror':
        g = lambda p: (round(100 - p[0], 1), p[1])
    else:
        g = lambda p: (p[0], round(100 - p[1], 1))
    return [(g(a), g(b)) for a, b in segs], [g(d) for d in dots], []


def same_set(a, b, tol=3.0):
    if len(a) != len(b):
        return False
    left = list(b)
    for item in a:
        hit = None
        for k, cand in enumerate(left):
            if isinstance(item, tuple) and len(item) == 2 and isinstance(item[0], tuple):
                if (math.dist(item[0], cand[0]) <= tol and math.dist(item[1], cand[1]) <= tol) or \
                   (math.dist(item[0], cand[1]) <= tol and math.dist(item[1], cand[0]) <= tol):
                    hit = k
                    break
            elif len(item) == 3 and len(cand) == 3:
                if math.dist(item[:2], cand[:2]) <= tol and abs(item[2] - cand[2]) <= tol:
                    hit = k
                    break
            else:
                if math.dist(item[:2], cand[:2]) <= tol:
                    hit = k
                    break
        if hit is None:
            return False
        left.pop(hit)
    return True


def main():
    path = sys.argv[1]
    rows = json.load(open(path, encoding='utf8'))
    good, bad = 0, []
    for i, row in enumerate(rows):
        kind = 'water' if 'water' in row['q']['en'].lower() else 'mirror'
        want = reflect(row['fig'], kind)
        cand = []
        for j, o in enumerate(row['options']):
            got = normalise(o['fig'])
            if all(same_set(w, g) for w, g in zip(want, got)):
                cand.append(j)
        if cand == [row['correct']]:
            good += 1
        else:
            bad.append((i, kind, row['correct'], cand))
    print(f'{path}\n  rows {len(rows)}  reflection picks exactly the key: {good}')
    for i, kind, key, cand in bad:
        print(f'  row {i} ({kind}): key {key}, matching options {cand}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
