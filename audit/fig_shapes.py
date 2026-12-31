"""Traceable shapes in an SVG figure, for the embedded-figures bank.

A row is sound only when exactly one of its four option shapes can be traced in
the figure. This module answers that question from the drawing itself: it parses
the segments, merges the vertices, splits segments at their crossings, walks every
simple cycle of three to six edges and classifies each one by side lengths and
interior angles.

    python3 audit/fig_shapes.py <file.json>     # per-row report
"""
import json
import math
import re
import sys

TOL = 1.2
RIGHT = 7.0
EQUAL = 0.06
PARALLEL = 0.08

# A square is also a rectangle, a rhombus and a parallelogram; a rectangle is also
# a parallelogram. A row that offers two of these on one figure has two answers.
CLOSURE = {
    'square': {'rectangle', 'rhombus', 'parallelogram'},
    'rectangle': {'parallelogram'},
    'rhombus': {'parallelogram'},
}


def segments(svg):
    out = []
    for m in re.finditer(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"', svg or ''):
        x1, y1, x2, y2 = map(float, m.groups())
        out.append(((x1, y1), (x2, y2)))
    for m in re.finditer(r'<polygon points="([^"]+)"', svg or ''):
        pts = [tuple(map(float, p.split(','))) for p in m.group(1).split()]
        for i in range(len(pts)):
            out.append((pts[i], pts[(i + 1) % len(pts)]))
    return out


def _crossing(a, b, c, d):
    (x1, y1), (x2, y2) = a, b
    (x3, y3), (x4, y4) = c, d
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / den
    if 0.02 < t < 0.98 and 0.02 < u < 0.98:
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    return None


def graph(svg):
    segs = segments(svg)
    pts = [p for s in segs for p in s]
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            x = _crossing(segs[i][0], segs[i][1], segs[j][0], segs[j][1])
            if x:
                pts.append(x)
    verts = []
    for p in pts:
        if not any(math.dist(p, q) < TOL for q in verts):
            verts.append(p)

    def vid(p):
        best = min(range(len(verts)), key=lambda k: math.dist(p, verts[k]))
        return best if math.dist(p, verts[best]) < TOL * 1.5 else None

    edges = set()
    for a, b in segs:
        (ax, ay), (bx, by) = a, b
        dx, dy = bx - ax, by - ay
        l2 = dx * dx + dy * dy
        hits = []
        for p in pts:
            t = ((p[0] - ax) * dx + (p[1] - ay) * dy) / l2 if l2 else 0
            if -0.01 <= t <= 1.01 and math.dist(p, (ax + t * dx, ay + t * dy)) < TOL:
                hits.append((round(t, 3), vid(p)))
        hits = sorted(set(hits))
        for (_, i1), (_, i2) in zip(hits, hits[1:]):
            if i1 is not None and i2 is not None and i1 != i2:
                edges.add((min(i1, i2), max(i1, i2)))
    adj = {}
    for i, j in edges:
        adj.setdefault(i, set()).add(j)
        adj.setdefault(j, set()).add(i)
    return verts, adj


def _cycles(adj, maxlen=6):
    found = set()

    def canon(c):
        n = len(c)
        best = min(tuple(c[k:] + c[:k]) for k in range(n))
        rev = list(reversed(c))
        return min(best, min(tuple(rev[k:] + rev[:k]) for k in range(n)))

    for start in adj:
        stack = [(start, [start])]
        while stack:
            cur, path = stack.pop()
            for nxt in adj[cur]:
                if nxt == start and len(path) >= 3:
                    found.add(canon(path))
                elif nxt not in path and len(path) < maxlen and nxt > start:
                    stack.append((nxt, path + [nxt]))
    return [list(c) for c in found]


def _convex(pts):
    n = len(pts)
    signs = []
    for i in range(n):
        a, b, c = pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        if abs(cr) < 1e-6:
            return False
        signs.append(cr > 0)
    return all(signs) or not any(signs)


def classify(pts):
    n = len(pts)
    if n < 3 or not _convex(pts):
        return None
    sides = [math.dist(pts[i], pts[(i + 1) % n]) for i in range(n)]
    angs = []
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1 = (a[0] - b[0], a[1] - b[1])
        v2 = (c[0] - b[0], c[1] - b[1])
        cos = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
        angs.append(math.degrees(math.acos(max(-1, min(1, cos)))))
    eq = lambda x, y: abs(x - y) <= EQUAL * max(x, y, 1)
    if n == 3:
        return 'triangle'
    if n == 5:
        return 'pentagon'
    if n == 6:
        return 'hexagon'
    if n == 4:
        if all(abs(a - 90) < RIGHT for a in angs):
            return 'square' if eq(sides[0], sides[1]) else 'rectangle'
        if all(eq(sides[0], s) for s in sides[1:]):
            return 'rhombus'

        def para(i, j):
            u = (pts[(i + 1) % 4][0] - pts[i][0], pts[(i + 1) % 4][1] - pts[i][1])
            v = (pts[(j + 1) % 4][0] - pts[j][0], pts[(j + 1) % 4][1] - pts[j][1])
            return abs(u[0] * v[1] - u[1] * v[0]) / (math.hypot(*u) * math.hypot(*v) + 1e-9) < PARALLEL

        p02, p13 = para(0, 2), para(1, 3)
        if p02 and p13:
            return 'parallelogram'
        if p02 ^ p13:
            return 'trapezium'
    return None


def shapes(svg, closed=True):
    """Set of shape names a candidate can trace in the figure."""
    verts, adj = graph(svg)
    found = set()
    for cyc in _cycles(adj):
        name = classify([verts[i] for i in cyc])
        if name:
            found.add(name)
    if closed:
        for name in list(found):
            found |= CLOSURE.get(name, set())
    return found


def cycles_of(svg, shape):
    """Vertex lists of every cycle classified as `shape`."""
    verts, adj = graph(svg)
    out = []
    for cyc in _cycles(adj):
        if classify([verts[i] for i in cyc]) == shape:
            out.append([verts[i] for i in cyc])
    return out


def main(path):
    qs = json.load(open(path, encoding='utf8'))
    for i, q in enumerate(qs):
        names = [o['en'] for o in q['options']]
        if not q.get('fig'):
            print(i, 'no figure', names)
            continue
        got = shapes(q['fig'])
        hit = sorted(set(names) & got)
        key = names[q['correct']]
        flag = 'ok' if hit == [key] else ('AMBIGUOUS' if key in hit else 'KEY ABSENT')
        print('%3d %-9s key=%-12s traceable=%-40s %s' % (i, flag, key, ','.join(hit) or '-', ''))
    print('rows', len(qs))


if __name__ == '__main__':
    main(sys.argv[1])
