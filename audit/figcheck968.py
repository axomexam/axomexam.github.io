#!/usr/bin/env python3
"""Batch 968: check every embedded figure key from the geometry, not by eye.

Each figure is strokes in an SVG. A candidate is embedded when the big figure contains, as a subset
of its strokes, an exact similar copy of the candidate: one rotation from the four right angles, one
uniform scale and one translation must send every candidate vertex onto a big figure vertex and every
candidate stroke onto a big figure stroke. Options that fail the test cannot be inside the figure.
"""
import json
import math
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/embedded-figures/'
     'question-001.json')
SEG = re.compile(r'x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"')
EPS = 0.6


def radii(svg):
    return [float(m) for m in re.findall(r'r="([\d.]+)"', svg)]


def shape(svg):
    verts, edges = [], []
    for pm in re.finditer(r'points="([^"]+)"', svg):
        pts = [tuple(float(v) for v in pair.split(','))
               for pair in pm.group(1).split()]
        for a, b in zip(pts, pts[1:] + pts[:1]):
            if a == b:
                continue
            for pt in (a, b):
                if pt not in verts:
                    verts.append(pt)
            edges.append((verts.index(a), verts.index(b)))
    for m in SEG.finditer(svg):
        a = (float(m.group(1)), float(m.group(2)))
        b = (float(m.group(3)), float(m.group(4)))
        if a == b:
            continue
        for p in (a, b):
            if p not in verts:
                verts.append(p)
        edges.append((verts.index(a), verts.index(b)))
    return verts, edges


def rot(p, k):
    x, y = p
    for _ in range(k):
        x, y = -y, x
    return (x, y)


def fits(cv, ce, bv, be, cand_r=(), big_r=()):
    """True when the candidate is a similar copy of part of the big figure.

    A circle is similar to every circle, so one drawn circle is inside any drawing that has a circle.
    A shape with straight strokes never fits a drawing that has no straight strokes.
    """
    if not ce:
        return bool(cand_r) and bool(big_r)
    if not big_r and not be:
        return False
    for k in range(4):
        rc = [rot(p, k) for p in cv]
        for i, j in ce:
            for bi, bj in be:
                d_c = (rc[j][0] - rc[i][0], rc[j][1] - rc[i][1])
                d_b = (bv[bj][0] - bv[bi][0], bv[bj][1] - bv[bi][1])
                norm_c = math.hypot(*d_c)
                norm_b = math.hypot(*d_b)
                if norm_c < 1e-9:
                    continue
                s = norm_b / norm_c
                ox = bv[bi][0] - s * rc[i][0]
                oy = bv[bi][1] - s * rc[i][1]
                moved = [(s * p[0] + ox, s * p[1] + oy) for p in rc]
                def near(pt):
                    return any(abs(pt[0] - q[0]) <= EPS and abs(pt[1] - q[1]) <= EPS for q in bv)
                if not all(near(p) for p in moved):
                    continue
                used = set()
                ok = True
                for u, v in ce:
                    a, b = moved[u], moved[v]
                    hit = None
                    for e, (p, q) in enumerate(be):
                        if e in used:
                            continue
                        bp, bq = bv[p], bv[q]
                        if ((abs(a[0] - bp[0]) <= EPS and abs(a[1] - bp[1]) <= EPS and
                             abs(b[0] - bq[0]) <= EPS and abs(b[1] - bq[1]) <= EPS) or
                            (abs(a[0] - bq[0]) <= EPS and abs(a[1] - bq[1]) <= EPS and
                             abs(b[0] - bp[0]) <= EPS and abs(b[1] - bp[1]) <= EPS)):
                            hit = e
                            break
                    if hit is None:
                        ok = False
                        break
                    used.add(hit)
                if ok:
                    return True
                break
    return False


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi = [], []
    for i, q in enumerate(qs):
        bv, be = shape(q['fig'])
        br = radii(q['fig'])
        hits = []
        for j, o in enumerate(q['options']):
            cv, ce = shape(o['fig'])
            if fits(cv, ce, bv, be, radii(o['fig']), br):
                hits.append(j)
        if q['correct'] not in hits:
            bad.append((i, q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, q['correct'], hits))
    print('questions       :', len(qs))
    print('key not embedded:', len(bad), bad[:12])
    print('more than one   :', len(multi), multi[:12])
    print('RESULT:', 'PASS' if not bad and not multi else 'FAIL')


if __name__ == '__main__':
    main()
