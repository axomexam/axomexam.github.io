#!/usr/bin/env python3
# Superseded by audit/embedded.py for batch 892: this reader treats any cycle through a subset of vertices as
# closed, so it reports shapes whose edges are not drawn (a triangle among three corners of an octagon).
# embedded.py walks the drawn segments only.
"""Read an embedded-figure drawing and report which shapes are actually closed inside it.

The drawing is turned into a planar graph: every polygon edge and every <line> becomes a segment, segments are split
at their intersections, and all simple cycles are enumerated. A cycle whose corners merge to n distinct sides is an
n-gon the figure really contains; a <circle> is its own kind. The question "which option is embedded" is then decided
by set membership instead of by trusting the key.
"""
import json
import math
import re

TOL = 0.6


def _round(p):
    return (round(p[0], 1), round(p[1], 1))


def prims(fig):
    """Polygons, circles and free lines of a figure, ignoring the pale frame rect."""
    polys, circles, lines = [], [], []
    for m in re.finditer(r'<polygon points="([^"]+)"', fig):
        pts = [tuple(map(float, t.split(','))) for t in m.group(1).split()]
        polys.append(pts)
    for m in re.finditer(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"', fig):
        circles.append((float(m.group(1)), float(m.group(2)), float(m.group(3))))
    for m in re.finditer(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', fig):
        a = (float(m.group(1)), float(m.group(2)))
        b = (float(m.group(3)), float(m.group(4)))
        lines.append((a, b))
    rects = []
    for m in re.finditer(r'<rect ([^>]*)>', fig):
        attrs = m.group(1)
        if '#e2e8f0' in attrs:
            continue
        x = float(re.search(r'x="([\d.]+)"', attrs).group(1))
        y = float(re.search(r'y="([\d.]+)"', attrs).group(1))
        w = float(re.search(r'width="([\d.]+)"', attrs).group(1))
        h = float(re.search(r'height="([\d.]+)"', attrs).group(1))
        rects.append([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
    return polys + rects, circles, lines


def segments(fig):
    polys, _, lines = prims(fig)
    segs = list(lines)
    for pts in polys:
        for i in range(len(pts)):
            segs.append((pts[i], pts[(i + 1) % len(pts)]))
    return segs


def _inter(a, b, c, d):
    ax, ay = a
    bx, by = b
    cx, cy = c
    dx, dy = d
    den = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
    if abs(den) < 1e-9:
        return None
    t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / den
    u = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / den
    if -1e-9 <= t <= 1 + 1e-9 and -1e-9 <= u <= 1 + 1e-9:
        return (ax + t * (bx - ax), ay + t * (by - ay))
    return None


def graph(fig):
    segs = segments(fig)
    cuts = [[s[0], s[1]] for s in segs]
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            p = _inter(segs[i][0], segs[i][1], segs[j][0], segs[j][1])
            if p:
                cuts[i].append(p)
                cuts[j].append(p)
    adj = {}
    for i, (a, b) in enumerate(segs):
        chain = [a, b] + [p for p in cuts[i] if p != a and p != b]
        chain = _order_on_segment(chain, a, b)
        for u, v in zip(chain, chain[1:]):
            u2, v2 = _round(u), _round(v)
            if u2 == v2:
                continue
            adj.setdefault(u2, set()).add(v2)
            adj.setdefault(v2, set()).add(u2)
    return adj


def _order_on_segment(chain, a, b):
    def t(p):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = dx * dx + dy * dy or 1
        return ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L
    uniq = []
    for p in chain:
        if all(abs(p[0] - q[0]) > 0.5 or abs(p[1] - q[1]) > 0.5 for q in uniq):
            uniq.append(p)
    return sorted(uniq, key=t)


def shape_kind(pts):
    """Convex n-gon or a k-point star; stars are drawn as 2k alternating vertices, not as pentagrams."""
    n = len(pts)
    if n < 3:
        return None
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    cross = []
    for i in range(n):
        ax, ay = pts[i]
        bx, by = pts[(i + 1) % n]
        dx, dy = pts[(i + 2) % n]
        cross.append((bx - ax) * (dy - by) - (by - ay) * (dx - bx))
    if all(c >= -1e-6 for c in cross) or all(c <= 1e-6 for c in cross):
        return ('ngon', n)
    rad = [math.dist(p, (cx, cy)) for p in pts]
    tips = sum(1 for i in range(n) if rad[i] > rad[i - 1] and rad[i] > rad[(i + 1) % n])
    if tips and 2 * tips == n:
        return ('star', tips)
    return ('ngon', n)


def _area(pts):
    s = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def _collinear(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-6 * max(
        1.0, math.dist(p, q) * math.dist(q, r))


def cycles(adj, max_len=14):
    out = set()
    nodes = sorted(adj)
    for start in nodes:
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            if len(path) > max_len:
                continue
            for nb in adj[node]:
                if nb == start and len(path) >= 3:
                    out.add(_canon(path))
                elif nb not in path and nb > start:
                    stack.append((nb, path + [nb]))
    return out


def _canon(path):
    i = path.index(min(path))
    fwd = tuple(path[i:] + path[:i])
    rev = tuple(reversed(path))
    j = rev.index(min(rev))
    rev = rev[j:] + rev[:j]
    return min(fwd, rev)


def sides(cyc):
    pts = list(cyc)
    changed = True
    while changed and len(pts) > 3:
        changed = False
        for i in range(len(pts)):
            if _collinear(pts[i - 1], pts[i], pts[(i + 1) % len(pts)]):
                del pts[i]
                changed = True
                break
    return len(pts)


def kinds(fig):
    """Kinds really drawn or closed inside the figure.

    A drawn polygon or circle counts as itself (a 10-vertex concave polygon is a 5-point star, a pentagram drawn as
    five crossing lines is a star too). Cycles that need at least one free <line> are shapes formed by the chords, so
    the triangle inside a square counts, while the incidental tips of a pentagram do not.
    """
    polys, circles, lines = prims(fig)
    out = set()
    for pts in polys:
        k = _prim_kind(pts)
        if k:
            out.add(k)
    if circles:
        out.add(('circle', 0))
    if not lines:
        return out
    adj = graph(fig)
    free = {(round(a[0], 1), round(a[1], 1)) for a, b in lines} | {(round(b[0], 1), round(b[1], 1)) for a, b in lines}
    for cyc in cycles(adj):
        if not any(p in free for p in cyc):
            continue
        pts = [tuple(p) for p in cyc]
        if _area(pts) < 25:
            continue
        k = shape_kind(pts)
        if k:
            out.add(k)
    return out


def _prim_kind(pts):
    if _self_intersects(pts):
        return ('star', len(pts))
    return shape_kind(pts)


def _self_intersects(pts):
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        for j in range(i + 1, n):
            if j == i or (j + 1) % n == i or (i + 1) % n == j:
                continue
            c, d = pts[j], pts[(j + 1) % n]
            p = _inter(a, b, c, d)
            if p and all(math.dist(p, q) > 0.5 for q in (a, b, c, d)):
                return True
    return False


def option_kind(fig):
    polys, circles, lines = prims(fig)
    if circles:
        return ('circle', 0)
    if polys:
        return _prim_kind(polys[0])
    if lines:
        return ('line', 2)
    return None


if __name__ == '__main__':
    import sys
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = amb = ok = 0
    for i, q in enumerate(d):
        k = kinds(q['fig'])
        opts = [option_kind(o['fig']) for o in q['options']]
        key = opts[q['correct']]
        inside = [j for j, o in enumerate(opts) if o in k]
        if key not in k:
            bad += 1
            print(f'[{i}] key {key} not closed in the drawing; closed: {sorted(k)} opts {opts}')
        elif len(inside) > 1:
            amb += 1
            print(f'[{i}] {len(inside)} options embedded: {inside} kinds {opts} closed {sorted(k)}')
        else:
            ok += 1
    print(f'unique key embedded: {ok} | key not embedded: {bad} | several embedded: {amb} of {len(d)}')
