#!/usr/bin/env python3
"""Count the triangles, squares and rectangles that the lines of a figure actually form.

The counting-figure banks ask "how many triangles are there in the given figure" and store the figure as SVG line
elements, so the key can be checked instead of trusted: parse the lines, take every endpoint and every crossing as
a point, and count the shapes whose sides are fully drawn.

    python3 audit/figcount.py <bank.json>        # compare every key with the count

Counting rules used, which are the ones these puzzles follow:
  * a shape counts when all of its sides lie on drawn line work, even if a side is made of several pieces;
  * the decorative rounded frame (stroke #e2e8f0) is not part of the figure;
  * a point where lines cross is a vertex, because a triangle or rectangle can start there.
"""
import collections
import itertools
import json
import math
import re
import sys

EPS = 1e-6
TOL = 0.05  # drawn coordinates are rounded to two decimals; a point meant to sit on a line can be off by 0.005
FRAME = '#e2e8f0'


def circles_of(svg):
    """Every drawn circle, as (cx, cy, r), so a "how many circles" key can be checked too."""
    out = []
    for m in re.finditer(r'<circle\b([^>]*)/?>', svg):
        a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        if a.get('stroke', '').lower() == FRAME:
            continue
        out.append((round(float(a['cx']), 2), round(float(a['cy']), 2), round(float(a['r']), 2)))
    return out


def regions(segs):
    """How many pieces the lines cut the figure into: Euler's count of bounded faces, E - V + C."""
    pts = points_of(segs)
    edges = set()
    for a, b in segs:
        on = [p for p in pts if off_line(p, a, b) < TOL
              and min(a[0], b[0]) - TOL <= p[0] <= max(a[0], b[0]) + TOL
              and min(a[1], b[1]) - TOL <= p[1] <= max(a[1], b[1]) + TOL]
        on.sort(key=lambda p: (p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2)
        edges.update((min(p, q), max(p, q)) for p, q in zip(on, on[1:]))
    verts = {p for e in edges for p in e}
    parent = {p: p for p in verts}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for p, q in edges:
        ra, rb = find(p), find(q)
        if ra != rb:
            parent[ra] = rb
    return len(edges) - len(verts) + len({find(p) for p in verts})


def lines_of(svg):
    segs = []
    for m in re.finditer(r'<line\b([^>]*)/?>', svg):
        a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        if a.get('stroke', '').lower() == FRAME:
            continue
        segs.append(((float(a['x1']), float(a['y1'])), (float(a['x2']), float(a['y2']))))
    return segs


def key_number(q):
    """The keyed count, whether the options are plain numbers or small figures with a number drawn in them."""
    o = q['options'][q['correct']]
    if o.get('en'):
        m = re.search(r'\d+', o['en'])
        return int(m.group()) if m else None
    text = re.findall(r'>([0-9]+)<', o.get('fig', ''))
    return int(text[-1]) if text else None


def kind_of(stem):
    s = stem.lower()
    for k in ('triangle', 'square', 'rectangle', 'cube', 'straight line', 'line segment', 'circle'):
        if k in s:
            return k + 's' if k != 'straight line' and k != 'line segment' else k
    return 'unknown'


def parse(path):
    d = json.load(open(path, encoding='utf8'))
    out = []
    for q in d:
        out.append((q, lines_of(q.get('fig', ''))))
    return out


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def collinear(a, b, c):
    """True when the three points lie on one line. The area test is divided by the longest side, because a raw
    cross product grows with the size of the triangle and would call long thin triangles non-degenerate."""
    longest = max(math.hypot(b[0] - a[0], b[1] - a[1]), math.hypot(c[0] - b[0], c[1] - b[1]),
                  math.hypot(a[0] - c[0], a[1] - c[1]))
    return abs(cross(a, b, c)) / max(longest, EPS) < TOL


def off_line(p, a, b):
    """Perpendicular distance from p to the line through a and b. The raw cross product grows with the length of
    the segment, so it cannot be compared against a fixed tolerance."""
    return abs(cross(a, b, p)) / max(math.hypot(b[0] - a[0], b[1] - a[1]), EPS)


def on_seg(p, a, b):
    return abs(cross(a, b, p)) < TOL and min(a[0], b[0]) - TOL <= p[0] <= max(a[0], b[0]) + TOL \
        and min(a[1], b[1]) - TOL <= p[1] <= max(a[1], b[1]) + TOL


def intersect(s, t):
    (p1, p2), (p3, p4) = s, t
    d1, d2 = cross(p3, p4, p1), cross(p3, p4, p2)
    d3, d4 = cross(p1, p2, p3), cross(p1, p2, p4)
    if ((d1 > TOL and d2 < -TOL) or (d1 < -TOL and d2 > TOL)) and \
       ((d3 > TOL and d4 < -TOL) or (d3 < -TOL and d4 > TOL)):
        t_ = d1 / (d1 - d2)
        return (p1[0] + t_ * (p2[0] - p1[0]), p1[1] + t_ * (p2[1] - p1[1]))
    return None


def points_of(segs):
    pts = []
    for a, b in segs:
        pts.extend([a, b])
    for s, t in itertools.combinations(segs, 2):
        x = intersect(s, t)
        if x:
            pts.append(x)
    uniq = []
    for p in pts:
        if not any(abs(p[0] - q[0]) < TOL and abs(p[1] - q[1]) < TOL for q in uniq):
            uniq.append(p)
    return uniq


def covered(a, b, segs):
    """True when the straight run from a to b lies on drawn line work, in however many pieces."""
    if abs(a[0] - b[0]) < EPS and abs(a[1] - b[1]) < EPS:
        return False
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    ivs = []
    for p, q in segs:
        if off_line(p, a, b) > TOL or off_line(q, a, b) > TOL:
            continue
        t1 = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (L * L)
        t2 = ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / (L * L)
        lo, hi = max(0.0, min(t1, t2)), min(1.0, max(t1, t2))
        if hi - lo > 1e-9:
            ivs.append((lo, hi))
    ivs.sort()
    reach = 0.0
    for lo, hi in ivs:
        if lo > reach + 1e-6:
            return False
        reach = max(reach, hi)
    return reach >= 1 - 1e-6


def count(segs):
    pts = points_of(segs)
    tri = sq = rect = 0
    for a, b, c in itertools.combinations(pts, 3):
        if collinear(a, b, c):
            continue
        if covered(a, b, segs) and covered(b, c, segs) and covered(c, a, segs):
            tri += 1
    # A rectangle is fixed by its two diagonals: equal length and the same midpoint. Group the
    # candidate diagonals on that key, then check that all four sides are drawn.
    groups = {}
    for a, c in itertools.combinations(pts, 2):
        mid = (round((a[0] + c[0]) / 2, 2), round((a[1] + c[1]) / 2, 2))
        length = math.hypot(a[0] - c[0], a[1] - c[1])
        groups.setdefault(mid, []).append((length, a, c))
    for diags in groups.values():
        for (l1, a, c), (l2, b, d) in itertools.combinations(diags, 2):
            # Equal diagonals sharing a midpoint make a rectangle; the lengths are compared
            # with a tolerance because the drawn coordinates carry rounding of their own.
            if abs(l1 - l2) > 0.02:
                continue
            quad = [a, b, c, d]
            if any(collinear(quad[i], quad[(i + 1) % 4], quad[(i + 2) % 4]) for i in range(4)):
                continue
            if all(covered(quad[i], quad[(i + 1) % 4], segs) for i in range(4)):
                rect += 1
                side1 = math.hypot(a[0] - b[0], a[1] - b[1])
                side2 = math.hypot(b[0] - c[0], b[1] - c[1])
                if abs(side1 - side2) < max(0.02, 0.002 * side1):
                    sq += 1
    return {'triangles': tri, 'squares': sq, 'rectangles': rect}


def main():
    path = sys.argv[1]
    rows = parse(path)
    bad = skip = 0
    tally = collections.Counter()
    for i, (q, segs) in enumerate(rows):
        kind = kind_of(q['q']['en'])
        want = key_number(q)
        circles = circles_of(q.get('fig', ''))
        if circles:
            kind = 'circles'
            tally[f'circles: {"ok" if len(circles) == want else "mismatch"}'] += 1
            if len(circles) != want:
                bad += 1
                print(f'{i:3d} circles    key {want:>4}  figure {len(circles):>4}  MISMATCH')
            continue
        if kind not in ('triangles', 'squares', 'rectangles') or not segs or want is None:
            skip += 1
            tally[f'skipped: {kind}' + ('' if segs else ' (no figure)')] += 1
            continue
        if ' and ' in q['q']['en']:
            c = count(segs)
            got = c['triangles'] + c['squares']
            kind = 'triangles+squares'
        else:
            got = count(segs)[kind]
        ok = got == want
        tally[f'{kind}: {"ok" if ok else "mismatch"}'] += 1
        bad += 0 if ok else 1
        print(f'{i:3d} {kind:<10} key {want:>4}  figure {got:>4}  {"ok" if ok else "MISMATCH"}')
    for k in sorted(tally):
        print(f'  {k:<40} {tally[k]}')
    print(f'\n{len(rows)} questions, {bad} mismatches, {skip} not counted by this tool')


if __name__ == '__main__':
    main()
