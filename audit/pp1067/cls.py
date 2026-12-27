"""Batch 1067: read the four option figures of an odd-one-out row and describe each by its attributes."""
import re

NAMES = {'3': 'triangle', '4': 'quadrilateral', '5': 'pentagon', '6': 'hexagon', '10': 'star'}


def _clean(svg):
    return re.sub(r'<rect[^>]*(?:rx="[89]"|fill="#ffffff")[^>]*/>', '', svg)


def shaded(svg):
    return bool(re.search(r'<polygon[^>]*fill="#334155"|<circle[^>]*fill="#334155"', _clean(svg)))


def shapes(svg):
    """(kind, vertices, shaded) for every shape in the figure, plus the number of dots."""
    s = _clean(svg)
    out = []
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"[^>]*?(?:fill="([^"]*)")?', s):
        pts = [tuple(float(v) for v in t.split(',')) for t in m.group(1).split()]
        out.append((NAMES.get(str(len(pts)), '%d-gon' % len(pts)), pts))
    for m in re.finditer(r'<circle[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*r="([\d.]+)"', s):
        out.append(('circle', [(float(m.group(1)), float(m.group(2))), float(m.group(3))]))
    return out


def apex(pts):
    """Which way a triangle points: up, down, left or right (the vertex furthest from the opposite side)."""
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    up = xs[ys.index(min(ys))]
    down = xs[ys.index(max(ys))]
    left = ys[xs.index(min(xs))]
    right = ys[xs.index(max(xs))]
    spans = {'up': down - up, 'down': up - down, 'left': right - left, 'right': left - right}
    return max(spans, key=spans.get)


def describe(svg):
    """A dict of the attributes an odd-one-out question can rest on."""
    s = _clean(svg)
    sh = shapes(svg)
    dots = [x for x in sh if x[0] == 'circle' and x[1][1] < 8]
    figs = [x for x in sh if x not in dots]
    d = {'count': str(len(sh))}
    d['filled'] = 'shaded' if shaded(svg) else 'empty'
    if dots:
        d['shape'] = 'dots'
        xs = {round(p[0][0], -1) for p in dots}
        ys = {round(p[0][1], -1) for p in dots}
        d['arrangement'] = 'vertical' if len(xs) == 1 and len(ys) > 1 else (
            'horizontal' if len(ys) == 1 and len(xs) > 1 else 'scattered')
        d['count'] = str(len(dots))
        return d
    if not figs:
        d['shape'] = 'blank'
        return d
    kinds = sorted({f[0] for f in figs})
    d['shape'] = '+'.join(kinds)
    tri = [f for f in figs if f[0] == 'triangle']
    if tri:
        d['apex'] = apex(tri[0][1])
    return d


ATTRS = ['shape', 'filled', 'apex', 'count', 'arrangement']


def odd(q):
    """Every (option index, attribute) where that option alone differs while the other three agree."""
    ds = [describe(o.get('fig', '')) for o in q['options']]
    out = []
    for a in ATTRS:
        vals = [d.get(a) for d in ds]
        if any(v is None for v in vals):
            continue
        for n, v in enumerate(vals):
            others = [vals[m] for m in range(4) if m != n]
            if len(set(others)) == 1 and others[0] != v:
                out.append((n, a, v, others[0]))
    return out, ds
