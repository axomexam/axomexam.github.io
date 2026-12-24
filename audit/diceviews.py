#!/usr/bin/env python3
"""Read the faces of the dice views drawn in a figure.

Each view is three parallelograms (top, left, right face) with either pips drawn on them or a letter/colour written
in the middle. The polygons are clustered into separate cubes by their horizontal position, every pip or label is
assigned to the face it falls inside, and each face becomes either its pip count or its label.
"""
import re

PIP = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"[^>]*/>')
TEXT = re.compile(r'<text([^>]*)>([^<>]+)</text>')
POLY = re.compile(r'<polygon\s+([^>]*)>')
COLOUR = {'#dc2626': 'Red', '#facc15': 'Yellow', '#16a34a': 'Green', '#f97316': 'Orange',
          '#7c3aed': 'Purple', '#2563eb': 'Blue'}


def _pts(s):
    return [tuple(float(v) for v in p.split(',')) for p in s.split()]


def _inside(pt, poly):
    x, y = pt
    n, j = len(poly), len(poly) - 1
    inside = False
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi):
            inside = not inside
        j = i
    return inside


def _blocks(svg):
    """Some figures nest one <svg> per cube; each such block is its own cube."""
    parts = svg.split('<svg')
    out = []
    for part in parts[1:]:
        body = part.split('</svg>')[0]
        if '<polygon' in body:
            out.append(body)
    return out


def views(svg):
    """One entry per drawn cube: the labels or pip counts on its three faces."""
    blocks = _blocks(svg)
    if len(blocks) > 1:
        out = []
        for body in blocks:
            out.extend(_faces(body))
        return out
    return _faces(svg)


def _faces(svg):
    polys, fills = [], []
    for m in POLY.finditer(svg):
        attrs = m.group(1)
        pts = re.search(r'points="([^"]+)"', attrs)
        if not pts:
            continue
        p = _pts(pts.group(1))
        if len(p) == 4:
            polys.append(p)
            fill = re.search(r'fill="(#[0-9a-fA-F]{6})"', attrs)
            fills.append(fill.group(1).lower() if fill else '#f8fafc')
    if not polys:
        return []
    boxes = []
    for p, fill in zip(polys, fills):
        xs = [q[0] for q in p]
        boxes.append((min(xs), max(xs), p, fill))
    boxes.sort()
    groups, cur = [], [boxes[0]]
    for b in boxes[1:]:
        if b[0] - cur[-1][1] > 12:
            groups.append(cur)
            cur = [b]
        else:
            cur.append(b)
    groups.append(cur)
    pips = [(float(m.group(1)), float(m.group(2))) for m in PIP.finditer(svg)
            if float(m.group(3)) < 6]
    labels = []
    for m in TEXT.finditer(svg):
        attrs, body = m.group(1), m.group(2).strip()
        x = re.search(r'x="([\d.]+)"', attrs)
        y = re.search(r'y="([\d.]+)"', attrs)
        if x and y and body:
            labels.append((float(x.group(1)), float(y.group(1)), body))
    out = []
    for g in groups:
        faces = []
        for _x0, _x1, poly, fill in g:
            n = sum(1 for p in pips if _inside(p, poly))
            lab = [t for t in labels if _inside((t[0], t[1]), poly)]
            faces.append({'pips': n, 'label': lab[0][2] if lab else None,
                          'colour': COLOUR.get(fill.lower())})
        out.append(faces)
    return out


def numbers(svg):
    """The pip count on every face of every view (views with labels come back empty)."""
    return [[f['pips'] for f in v] for v in views(svg)]


def labels(svg):
    return [[f['label'] for f in v] for v in views(svg)]
