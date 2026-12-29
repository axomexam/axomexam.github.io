#!/usr/bin/env python3
"""Check figure embedding keys by geometry.

For every row of a non-verbal file, read the drawn segments of the given figure and the outline of each
option, then test whether every option edge lies on a drawn segment. A sound row has exactly one such
option and it is the key. Usage: geomcheck.py <data file>
"""
import json
import math
import re
import sys

NUM = r'(-?\d+(?:\.\d+)?)'


def segments(svg):
    out = []
    for m in re.finditer(rf'<line[^>]*x1="{NUM}"[^>]*y1="{NUM}"[^>]*x2="{NUM}"[^>]*y2="{NUM}"', svg):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        out.append(((x1, y1), (x2, y2)))
    for m in re.finditer(r'<(polygon|polyline)[^>]*points="([^"]+)"', svg):
        pts = [tuple(float(v) for v in p.split(',')) for p in m.group(2).split()]
        pairs = list(zip(pts, pts[1:]))
        if m.group(1) == 'polygon':
            pairs.append((pts[-1], pts[0]))
        out.extend(pairs)
    return out


def on_segment(p, q, seg, tol=1.5):
    (x1, y1), (x2, y2) = seg
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    if length == 0:
        return False
    def offset(pt):
        t = ((pt[0] - x1) * dx + (pt[1] - y1) * dy) / (length * length)
        if t < -0.02 or t > 1.02:
            return None
        return math.hypot(pt[0] - (x1 + t * dx), pt[1] - (y1 + t * dy))
    a, b = offset(p), offset(q)
    return a is not None and b is not None and a <= tol and b <= tol


def check(path):
    rows = json.load(open(path, encoding='utf8'))
    clean, bad = 0, []
    for i, row in enumerate(rows):
        drawn = segments(row['fig'])
        hit = []
        for opt in row['options']:
            edges = segments(opt['fig'])
            hit.append(bool(edges) and all(any(on_segment(a, b, s) for s in drawn) for a, b in edges))
        if hit[row['correct']] and sum(hit) == 1:
            clean += 1
        else:
            bad.append((i, row['correct'], hit))
    print(f'{path}\n  rows {len(rows)}  unique embeddable option matches the key: {clean}')
    for b in bad:
        print('  MISMATCH', b)
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(check(sys.argv[1]))
