#!/usr/bin/env python3
"""Read a figure-analogy drawing and work out which option follows the same rule.

The drawing holds three panels (A top left, B top right, C bottom left) and every option holds the candidate D. Each
panel is reduced to the geometry a solver can see: the vertices and line ends in panel-local coordinates, the fill the
polygon is painted with, the circle radius and the number of shapes. The change from A to B is then applied to C and
compared with each option. Six rules occur in this bank: turn, mirror, shading change, smaller copy, one more side,
double.
"""
import json
import math
import re
import sys

TOL = 0.06
STEPS = 8
D4 = [(k, m) for k in range(STEPS) for m in (False, True)]


def _mul(a, b):
    return [[a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]]


def _apply(m, t, x, y):
    return (m[0][0] * x + m[0][1] * y + t[0], m[1][0] * x + m[1][1] * y + t[1])


def _parse_transform(txt):
    m = [[1.0, 0.0], [0.0, 1.0]]
    t = [0.0, 0.0]
    for name, args in re.findall(r'(\w+)\(([^)]*)\)', txt):
        a = [float(v) for v in re.split(r'[,\s]+', args.strip()) if v]
        if name == 'translate':
            t = list(_apply(m, t, (a + [0.0])[0], (a + [0.0, 0.0])[1]))
        elif name == 'scale':
            sx = a[0]
            sy = a[1] if len(a) > 1 else a[0]
            m = _mul(m, [[sx, 0.0], [0.0, sy]])
        elif name == 'rotate':
            ang = math.radians(a[0])
            c, s = math.cos(ang), math.sin(ang)
            rot = [[c, -s], [s, c]]
            if len(a) == 3:
                cx, cy = a[1], a[2]
                t = list(_apply(m, t, cx, cy))
                m = _mul(m, rot)
                t = [t[0] - _apply(m, (0, 0), cx, cy)[0], t[1] - _apply(m, (0, 0), cx, cy)[1]]
            else:
                m = _mul(m, rot)
    return m, (t[0], t[1])


def _fill(attrs):
    m = re.search(r'fill="([^"]+)"', attrs or '')
    return m.group(1) if m else 'none'


def panels(fig):
    """Panels in reading order A, B, C; each holds local points, fills, circle radii and line count."""
    buckets = {}
    stack = [([[1.0, 0.0], [0.0, 1.0]], (0.0, 0.0), 0, (0.0, 0.0), 1.0)]
    for tok in re.finditer(r'<g transform="([^"]+)"|</g>|<polygon points="([^"]+)"([^>]*)>|'
                           r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*>|'
                           r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"([^>]*)>|'
                           r'<rect ([^>]*)>', fig):
        if tok.group(1) is not None:
            m, t = _parse_transform(tok.group(1))
            pm, pt, depth, root, tile = stack[-1]
            nd = depth + 1
            acc = _apply(pm, pt, *t)
            stack.append((_mul(pm, m), acc, nd,
                          acc if nd == 1 else root,
                          tile * math.sqrt(abs(m[0][0] * m[1][1] - m[0][1] * m[1][0])) if nd == 1 else tile))
        elif tok.group(0) == '</g>':
            if len(stack) > 1:
                stack.pop()
        elif tok.group(2) is not None:
            pts = [tuple(map(float, p.split(','))) for p in tok.group(2).split()]
            _add(buckets, stack[-1], 'poly', pts, _fill(tok.group(3)))
        elif tok.group(4) is not None:
            pts = [(float(tok.group(4)), float(tok.group(5))), (float(tok.group(6)), float(tok.group(7)))]
            _add(buckets, stack[-1], 'line', pts, 'none')
        elif tok.group(8) is not None:
            pts = [(float(tok.group(8)), float(tok.group(9)))]
            _add(buckets, stack[-1], 'circle', pts, _fill(tok.group(11)), float(tok.group(10)))
        elif tok.group(12) is not None:
            attrs = tok.group(12)
            if '#f8fafc' in attrs or '#e2e8f0' in attrs or '#ffffff' in attrs:
                continue
            x = float(re.search(r'x="([\d.]+)"', attrs).group(1))
            y = float(re.search(r'y="([\d.]+)"', attrs).group(1))
            w = float(re.search(r'width="([\d.]+)"', attrs).group(1))
            h = float(re.search(r'height="([\d.]+)"', attrs).group(1))
            _add(buckets, stack[-1], 'poly', [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], _fill(attrs))
    return [buckets[k] for k in sorted(buckets)]


def _add(buckets, mt, kind, pts, fill, radius=0.0):
    root = mt[3]
    key = (round(root[1] / 40), round(root[0] / 40))
    b = buckets.setdefault(key, {'origin': root, 'pts': [], 'fills': [], 'kinds': [], 'radius': [],
                                 'tile': mt[4]})
    for p in pts:
        b['pts'].append(_apply(mt[0], mt[1], *p))
    b['kinds'].append(kind)
    b['fills'].append(fill)
    if kind == 'circle':
        b['radius'].append(radius)


def norm_points(panel, k=0, mirror=False):
    """Panel points about their centroid, rotated k eighth turns (45 degrees each) and optionally mirrored."""
    pts = list(panel['pts'])
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    out = []
    for x, y in pts:
        x, y = x - cx, y - cy
        if mirror:
            x = -x
        for _ in range(k):
            x, y = (x - y) / math.sqrt(2), (x + y) / math.sqrt(2)
        out.append((x, y))
    size = max(math.hypot(x, y) for x, y in out) or 1.0
    return sorted((round(x / size, 2), round(y / size, 2)) for x, y in out), size / (panel.get('tile') or 1.0)


def matches(pa, pb):
    """The D4 element that turns panel a into panel b, or None."""
    na, _ = norm_points(pa)
    for k, mirror in D4:
        nb, _ = norm_points(pb, k, mirror)
        if all(abs(a[0] - b[0]) < TOL and abs(a[1] - b[1]) < TOL for a, b in zip(na, nb)):
            return (k, mirror)
    return None


def shape_count(panel):
    return sum(1 for k in panel['kinds'] if k != 'line')


def rule_of(A, B):
    if shape_count(A) != shape_count(B):
        return ('double', shape_count(B) / max(1, shape_count(A)))
    if sorted(A['kinds']) != sorted(B['kinds']):
        return None
    if sorted(A['fills']) != sorted(B['fills']):
        return ('shade', (A['fills'][0] if A['fills'] else 'none', B['fills'][0] if B['fills'] else 'none'))
    if len(A['pts']) != len(B['pts']):
        return ('sides', len(B['pts']) - len(A['pts']))
    d4 = matches(A, B)
    if d4 is None:
        return None
    _, sa = norm_points(A)
    _, sb = norm_points(B)
    if abs(sb / sa - 1.0) > 0.05:
        return ('scale', sb / sa)
    return ('rigid', d4)


def follows(rule, C, O):
    kind = rule[0]
    if kind == 'double':
        return (abs(shape_count(O) - shape_count(C) * rule[1]) < 0.01
                and set(C['kinds']) == set(O['kinds']))
    if kind == 'shade':
        frm, to = rule[1]
        want = [to if f == frm else f for f in C['fills']]
        return sorted(O['fills']) == sorted(want)
    d4 = matches(C, O)
    if kind == 'rigid':
        return d4 == rule[1]
    if kind == 'sides':
        return len(O['pts']) == len(C['pts']) + rule[1]
    if kind == 'scale':
        _, sc = norm_points(C)
        _, so = norm_points(O)
        return abs(so / sc - rule[1]) < 0.06
    return False


def solve(fig, opts):
    ps = panels(fig)
    if len(ps) < 3:
        return None
    A, B, C = ps[0], ps[1], ps[2]
    rule = rule_of(A, B)
    if rule is None:
        return None
    hits = [j for j, o in enumerate(opts) if (lambda p: p and follows(rule, C, p[0]))(panels(o['fig']))]
    return hits, rule[0]


if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = unread = 0
    for i, q in enumerate(d):
        res = solve(q['fig'], q['options'])
        if res is None:
            unread += 1
            print(f'[{i}] could not read the panels')
            continue
        hits, fam = res
        if q['correct'] not in hits:
            bad += 1
            print(f'[{i}] {fam}: key {q["correct"]} does not follow the rule; matching {hits}')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {fam}: {len(hits)} options follow the rule {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | key does not follow: {bad} | several match: {amb} | unreadable: {unread} of {len(d)}')
