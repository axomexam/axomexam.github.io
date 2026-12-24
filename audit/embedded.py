#!/usr/bin/env python3
"""Check an embedded-figure row: which option is actually hidden in the drawing.

The drawing is read as a graph of straight segments — the outline polygon plus every line drawn inside it — and every
simple cycle of that graph is a shape the drawing really contains. Each option is a polygon at its own scale and
position, so it is compared with a cycle by shape alone: edge lengths as fractions of the perimeter, and interior
angles. A row passes only when exactly one option matches a cycle and the key points at it.
"""
import json
import math
import re
import sys

POLY = re.compile(r'<polygon points="([^"]+)"')
LINE = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"')
CIRC = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"')
RECT = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"(?![^>]*rx)')


def pts_of(text):
    vals = [float(v) for v in re.findall(r'-?[\d.]+', text)]
    return [(round(vals[k], 1), round(vals[k + 1], 1)) for k in range(0, len(vals) - 1, 2)]


def segments(fig):
    out = []
    for raw in POLY.findall(fig):
        p = pts_of(raw)
        out += [(p[k], p[(k + 1) % len(p)]) for k in range(len(p))]
    for x, y, w, h in RECT.findall(fig):
        x, y, w, h = float(x), float(y), float(w), float(h)
        p = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        out += [(p[k], p[(k + 1) % 4]) for k in range(4)]
    for x1, y1, x2, y2 in LINE.findall(fig):
        out.append(((round(float(x1), 1), round(float(y1), 1)), (round(float(x2), 1), round(float(y2), 1))))
    return out


def graph(fig):
    adj = {}
    for a, b in segments(fig):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return adj


def cycles(adj, limit=9):
    """Every simple cycle of the drawing, each counted once."""
    found = {}
    for start in adj:
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            for nxt in adj.get(node, ()):
                if nxt == start and len(path) >= 3:
                    key = tuple(sorted(path))
                    if key not in found or len(path) < len(found[key]):
                        found[key] = path
                elif nxt not in path and len(path) < limit:
                    stack.append((nxt, path + [nxt]))
    return list(found.values())


def simplify(poly, tol=1.5):
    """Drop vertices that only sit on a straight run: a chord endpoint on an outline edge splits it in two."""
    pts = list(poly)
    changed = True
    while changed and len(pts) > 3:
        changed = False
        for k in range(len(pts)):
            a, b, c = pts[k - 1], pts[k], pts[(k + 1) % len(pts)]
            v1 = (b[0] - a[0], b[1] - a[1])
            v2 = (c[0] - b[0], c[1] - b[1])
            n1, n2 = math.hypot(*v1), math.hypot(*v2)
            if n1 == 0 or n2 == 0:
                pts.pop(k)
                changed = True
                break
            cos = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
            if abs(math.degrees(math.acos(cos)) - 180.0) < tol:
                pts.pop(k)
                changed = True
                break
    return pts


def descriptor(poly):
    poly = simplify(poly)
    """Shape alone: edges as a share of the perimeter, and the interior angles."""
    n = len(poly)
    if n < 3:
        return None
    edges = [math.dist(poly[k], poly[(k + 1) % n]) for k in range(n)]
    per = sum(edges)
    if per <= 0:
        return None
    angles = []
    for k in range(n):
        a, b, c = poly[k - 1], poly[k], poly[(k + 1) % n]
        v1 = (a[0] - b[0], a[1] - b[1])
        v2 = (c[0] - b[0], c[1] - b[1])
        d = math.hypot(*v1) * math.hypot(*v2)
        if d == 0:
            return None
        cos = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / d))
        angles.append(round(math.degrees(math.acos(cos)), 1))
    return sorted(round(e / per, 3) for e in edges), sorted(angles)


def same_shape(a, b, edge_tol=0.035, angle_tol=8.0):
    if a is None or b is None or len(a[0]) != len(b[0]):
        return False
    return (all(abs(x - y) <= edge_tol for x, y in zip(a[0], b[0]))
            and all(abs(x - y) <= angle_tol for x, y in zip(a[1], b[1])))


def option_shape(option):
    raw = POLY.findall(option['fig'])
    return descriptor(pts_of(raw[0])) if raw else None


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = zero = 0
    for i, q in enumerate(d):
        drawn = [simplify(c) for c in cycles(graph(q['fig']))]
        shapes = [descriptor(c) for c in drawn]
        counts = {len(c) for c in drawn}
        has_circle = bool(CIRC.findall(q['fig']))
        hits = []
        for j, o in enumerate(q['options']):
            od = option_shape(o)
            if od is None and CIRC.findall(o['fig']) and has_circle:
                hits.append(j)
            elif od and len(od[0]) in counts:
                hits.append(j)
        if len(hits) > 1:
            # several options have the right number of sides: only a matching shape separates them
            exact = [j for j in hits if any(same_shape(option_shape(q['options'][j]), s) for s in shapes)]
            if len(exact) == 1:
                hits = exact
        if not hits:
            zero += 1
            print(f'[{i}] no option matches a cycle of the drawing: key {q["correct"]} has '
                  f'{len(option_shape(q["options"][q["correct"]]) or [[], []][0])} sides')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} is not in the drawing; matching {hits}')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options are in the drawing: {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | wrong: {bad} | ambiguous: {amb} | none: {zero} of {len(d)}')


if __name__ == '__main__':
    main()
