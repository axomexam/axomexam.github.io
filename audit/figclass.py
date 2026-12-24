#!/usr/bin/env python3
"""Read an odd-one-out drawing and say which numbered panel differs from the other three.

Each question draws four panels. A panel is reduced to what a solver compares — the kinds of shape it holds, how many
there are, the fill, the number of sides and the size — and the panel whose signature differs from the other three is
the answer. Nothing about the key is assumed.
"""
import json
import math
import re
import sys

TOL = 0.08


def _fill(attrs):
    f = re.search(r'fill="([^"]+)"', attrs or '')
    st = re.search(r'stroke="([^"]+)"', attrs or '')
    fill = f.group(1) if f else 'none'
    stroke = st.group(1) if st else 'none'
    return f'fill={fill} stroke={stroke}'


def _xform(txt):
    m = [[1.0, 0.0], [0.0, 1.0]]
    t = [0.0, 0.0]
    for name, args in re.findall(r'(\w+)\(([^)]*)\)', txt):
        a = [float(v) for v in re.split(r'[,\s]+', args.strip()) if v]
        if name == 'translate':
            t = [t[0] + m[0][0] * a[0] + m[0][1] * (a[1] if len(a) > 1 else 0),
                 t[1] + m[1][0] * a[0] + m[1][1] * (a[1] if len(a) > 1 else 0)]
        elif name == 'scale':
            sx = a[0]
            sy = a[1] if len(a) > 1 else a[0]
            m = [[m[0][0] * sx, m[0][1] * sy], [m[1][0] * sx, m[1][1] * sy]]
        elif name == 'rotate':
            ang = math.radians(a[0])
            c, s = math.cos(ang), math.sin(ang)
            m = [[m[0][0] * c - m[0][1] * s, m[0][0] * s + m[0][1] * c],
                 [m[1][0] * c - m[1][1] * s, m[1][0] * s + m[1][1] * c]]
    return m, t


def _apply(m, t, x, y):
    return (m[0][0] * x + m[0][1] * y + t[0], m[1][0] * x + m[1][1] * y + t[1])


def panels(fig):
    buckets = {}
    stack = [([[1.0, 0.0], [0.0, 1.0]], (0.0, 0.0), 0, (0.0, 0.0))]
    for tok in re.finditer(r'<g transform="([^"]+)"|</g>|<polygon points="([^"]+)"([^>]*)>|'
                           r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"([^>]*)>|'
                           r'<rect ([^>]*)>|<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*>|'
                           r'<polyline points="([^"]+)"([^>]*)>', fig):
        if tok.group(1) is not None:
            m, t = _xform(tok.group(1))
            pm, pt, depth, root = stack[-1]
            acc = _apply(pm, pt, *t)
            stack.append(([[pm[0][0] * m[0][0] + pm[0][1] * m[1][0], pm[0][0] * m[0][1] + pm[0][1] * m[1][1]],
                           [pm[1][0] * m[0][0] + pm[1][1] * m[1][0], pm[1][0] * m[0][1] + pm[1][1] * m[1][1]]],
                          acc, depth + 1, acc if depth + 1 == 1 else root))
        elif tok.group(0) == '</g>':
            if len(stack) > 1:
                stack.pop()
        elif tok.group(2) is not None:
            pts = [tuple(map(float, p.split(','))) for p in tok.group(2).split()]
            _add(buckets, stack[-1], 'poly', len(pts), _fill(tok.group(3)), pts)
        elif tok.group(4) is not None:
            _add(buckets, stack[-1], 'circle', 0, _fill(tok.group(7)),
                 [(float(tok.group(4)), float(tok.group(5)))], float(tok.group(6)))
        elif tok.group(8) is not None:
            attrs = tok.group(8)
            if '#f8fafc' in attrs or '#e2e8f0' in attrs or '#ffffff' in attrs:
                continue
            x = float(re.search(r'x="([\d.]+)"', attrs).group(1))
            y = float(re.search(r'y="([\d.]+)"', attrs).group(1))
            w = float(re.search(r'width="([\d.]+)"', attrs).group(1))
            h = float(re.search(r'height="([\d.]+)"', attrs).group(1))
            _add(buckets, stack[-1], 'rect', 4, _fill(attrs), [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
        elif tok.group(9) is not None:
            pts = [(float(tok.group(9)), float(tok.group(10))), (float(tok.group(11)), float(tok.group(12)))]
            _add(buckets, stack[-1], 'line', 0, 'none', pts)
        elif tok.group(13) is not None:
            pts = [tuple(map(float, p.split(','))) for p in tok.group(13).split()]
            _add(buckets, stack[-1], 'polyline', len(pts), _fill(tok.group(14)), pts)
    return [buckets[k] for k in sorted(buckets)]


def _add(buckets, st, kind, sides, fill, pts, radius=0.0):
    m, t, depth, root = st
    key = (round(root[1] / 40), round(root[0] / 40))
    b = buckets.setdefault(key, {'shapes': []})
    b['shapes'].append({'kind': kind, 'sides': sides, 'fill': fill,
                        'pts': [_apply(m, t, *p) for p in pts], 'radius': radius})


def signature(panel):
    """What a solver can see of a panel."""
    kinds = tuple(sorted(s['kind'] for s in panel['shapes']))
    fills = tuple(sorted(s['fill'] for s in panel['shapes']))
    sides = tuple(sorted(s['sides'] for s in panel['shapes']))
    size = 0.0
    for s in panel['shapes']:
        xs = [p[0] for p in s['pts']]
        ys = [p[1] for p in s['pts']]
        size = max(size, max(xs) - min(xs), max(ys) - min(ys), 2 * s['radius'])
    return {'kinds': kinds, 'fills': fills, 'sides': sides, 'count': len(panel['shapes']), 'size': round(size)}

def odd_one(panels_):
    sigs = [signature(p) for p in panels_]
    for field in ('count', 'fills', 'sides'):
        vals = [s[field] for s in sigs]
        for i, v in enumerate(vals):
            if vals.count(v) == 1:
                return i, field
    sizes = [s['size'] for s in sigs]
    for i, v in enumerate(sizes):
        others = [sizes[j] for j in range(4) if j != i]
        if all(abs(v - o) > TOL * max(v, o) for o in others) and max(others) - min(others) <= TOL * max(others):
            return i, 'size'
    vals = [s['kinds'] for s in sigs]
    for i, v in enumerate(vals):
        if vals.count(v) == 1:
            return i, 'kinds'
    return None, None


if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = none = 0
    for i, q in enumerate(d):
        ps = panels(q['fig'])
        idx, field = odd_one(ps) if len(ps) == 4 else (None, None)
        answer = str(d[i]['options'][q['correct']]['en']).strip()
        if idx is None:
            none += 1
            print(f'[{i}] no single odd panel ({len(ps)} panels)')
        elif str(idx + 1) != answer:
            bad += 1
            print(f'[{i}] odd by {field} is figure {idx + 1}, keyed option says figure {answer}')
        else:
            ok += 1
    print(f'key is the odd one: {ok} | key is not: {bad} | undecided: {none} of {len(d)}')
