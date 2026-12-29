#!/usr/bin/env python3
"""Check paper cutting and folding keys by unfolding the punch.

The figure is a square sheet with one or two dotted fold lines and a red dot where the punch goes. The
checker reads the fold lines, reflects the punch across them (and across the combination when there are two
folds), keeps the images that fall on the sheet, and compares that set of holes with the circles drawn in
each option. A sound row has exactly one matching option and it is the key.

Usage: cutcheck.py <data file>
"""
import json
import math
import re
import sys

NUM = r'(-?\d+(?:\.\d+)?)'


def folds(svg):
    out = []
    for m in re.finditer(rf'<line[^>]*x1="{NUM}"[^>]*y1="{NUM}"[^>]*x2="{NUM}"[^>]*y2="{NUM}"([^>]*)', svg):
        if 'stroke-dasharray' not in m.group(5):
            continue
        out.append(tuple(float(v) for v in m.groups()[:4]))
    return out


def punch(svg):
    m = re.search(rf'<circle[^>]*cx="{NUM}"[^>]*cy="{NUM}"[^>]*r="{NUM}"[^>]*fill="#dc2626"', svg)
    return (float(m.group(1)), float(m.group(2))) if m else None


def sheet(svg):
    m = re.search(rf'<polygon[^>]*points="([^"]+)"', svg)
    pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def holes(svg):
    return [(float(m.group(1)), float(m.group(2)))
            for m in re.finditer(rf'<circle[^>]*cx="{NUM}"[^>]*cy="{NUM}"[^>]*r="4.2"', svg)]


def reflect(p, line):
    x1, y1, x2, y2 = line
    dx, dy = x2 - x1, y2 - y1
    t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])


def unfold(svg):
    lines = folds(svg)
    p = punch(svg)
    x0, y0, x1, y1 = sheet(svg)
    pts = [p]
    for _ in range(3):
        grown = list(pts)
        for q in pts:
            for line in lines:
                r = reflect(q, line)
                if x0 - 0.5 <= r[0] <= x1 + 0.5 and y0 - 0.5 <= r[1] <= y1 + 0.5:
                    if all(math.dist(r, s) > 1.0 for s in grown):
                        grown.append(r)
        if len(grown) == len(pts):
            break
        pts = grown
    return sorted((round(a, 1), round(b, 1)) for a, b in pts)


def same(a, b, tol=1.6):
    if len(a) != len(b):
        return False
    left = list(b)
    for p in a:
        hit = None
        for k, q in enumerate(left):
            if math.dist(p, q) <= tol:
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
        want = unfold(row['fig'])
        cand = [j for j, o in enumerate(row['options'])
                if same(want, sorted((round(x, 1), round(y, 1)) for x, y in holes(o['fig'])))]
        if cand == [row['correct']]:
            good += 1
        else:
            bad.append((i, row['correct'], cand, want))
    print(f'{path}\n  rows {len(rows)}  unfolding picks exactly the key: {good}')
    for i, key, cand, want in bad:
        print(f'  row {i}: key {key}, matching options {cand}, holes {want}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
