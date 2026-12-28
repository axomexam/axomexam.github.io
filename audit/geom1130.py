"""Batch 1130: check which option shape is really embedded in each drawing.

Reads the SVG of the question and of each option, turns them into segments, and looks for a
similarity transform (scale, rotation, shift) that lays every option edge on a drawn line.
"""
import json
import math
import re
import sys

TOL = 1.5


def segments(svg):
    out = []
    for m in re.finditer(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"', svg or ''):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        out.append(((x1, y1), (x2, y2)))
    for m in re.finditer(r'<polygon points="([^"]+)"', svg or ''):
        pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
        for i in range(len(pts)):
            out.append((pts[i], pts[(i + 1) % len(pts)]))
    return out


def poly_edges(svg):
    m = re.search(r'<polygon points="([^"]+)"', svg or '')
    if not m:
        return []
    pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
    return [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]


def on_segment(p, q, r):
    """is q on the segment pr, within tolerance"""
    (ax, ay), (bx, by), (cx, cy) = p, q, r
    dx, dy = cx - ax, cy - ay
    ln = math.hypot(dx, dy)
    if ln < 1e-9:
        return False
    cross = abs((bx - ax) * dy - (by - ay) * dx) / ln
    if cross > TOL:
        return False
    t = ((bx - ax) * dx + (by - ay) * dy) / (ln * ln)
    return -TOL / ln <= t <= 1 + TOL / ln


def embedded(option_svg, segs):
    edges = poly_edges(option_svg)
    if not edges:
        return False
    (p0, p1) = edges[0]
    for (a, b) in segs:
        for src, dst in ((a, b), (b, a)):
            ol = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
            ml = math.hypot(dst[0] - src[0], dst[1] - src[1])
            if ol < 1e-9 or ml < ol - TOL:
                continue
            s = ml / ol
            ang = math.atan2(dst[1] - src[1], dst[0] - src[0]) - math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            ca, sa = math.cos(ang), math.sin(ang)

            def T(p):
                x, y = p[0] - p0[0], p[1] - p0[1]
                return (src[0] + s * (x * ca - y * sa), src[1] + s * (x * sa + y * ca))

            if all(any(on_segment(seg[0], T(e[0]), seg[1]) and on_segment(seg[0], T(e[1]), seg[1])
                       for seg in segs) for e in edges):
                return True
    return False


def main():
    path = sys.argv[1]
    qs = json.load(open(path, encoding='utf8'))
    segs = [segments(q['fig']) for q in qs]
    bad = []
    for i, q in enumerate(qs):
        hits = [j for j, o in enumerate(q['options']) if embedded(o.get('fig', ''), segs[i])]
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        if hits != [key]:
            bad.append((i, key, hits))
    print('rows', len(qs), 'not a single hit on the key:', len(bad))
    for b in bad:
        print('  row', b[0], 'key', b[1], 'embedded in', b[2])


if __name__ == '__main__':
    main()
