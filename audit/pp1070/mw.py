"""Batch 1070: reflect the given figure and see which option carries that reflection."""
import re

TRANS = re.compile(r'<g transform="translate\(([\d.-]+),([\d.-]+)\) scale\((-?[\d.-]+),(-?[\d.-]+)\)">')
TAG = re.compile(r'<(rect|polygon|circle|line)\b([^>]*)>')
NUM = re.compile(r'-?[\d.]+')
INK = '#334155'


def _pts_of(tag, attrs):
    a = dict(re.findall(r'([a-zA-Z-]+)="([^"]*)"', attrs))
    if tag == 'line' and not {'x1', 'y1', 'x2', 'y2'} <= set(a):
        return []
    if tag == 'rect':
        x, y, w, h = (float(a.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if tag == 'polygon':
        return [tuple(float(v) for v in t.split(',')) for t in a['points'].split()]
    if tag == 'circle':
        return [(float(a['cx']), float(a['cy']))]
    return [(float(a['x1']), float(a['y1'])), (float(a['x2']), float(a['y2']))]


def points(svg, apply_transform=True):
    tx, ty, sx, sy = 0.0, 0.0, 1.0, 1.0
    if apply_transform:
        m = TRANS.search(svg)
        if m:
            tx, ty, sx, sy = (float(v) for v in m.groups())
    out = []
    for m in TAG.finditer(svg):
        tag, attrs = m.group(1), m.group(2)
        if INK not in attrs:
            continue
        out += [(x * sx + tx, y * sy + ty) for x, y in _pts_of(tag, attrs)]
    return out


def canon(pts):
    if not pts:
        return []
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    span = max(max(xs) - x0, max(ys) - y0) or 1.0
    return sorted((round((x - x0) / span, 3), round((y - y0) / span, 3)) for x, y in pts)


def same(a, b, tol=0.06):
    if len(a) != len(b) or not a:
        return False
    return all(abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol for p, q in zip(a, b))


def kind(q):
    s = q['q']['en'].lower()
    if 'water' in s:
        return 'water'
    if 'mirror' in s:
        return 'mirror'
    return None


def expected(q):
    """The reflection the stem asks for, as a canonical point set."""
    base = canon(points(q['fig']))
    k = kind(q)
    if k == 'mirror':
        return [(round(1 - x, 3), y) for x, y in base], k
    if k == 'water':
        return [(round(x, 3), round(1 - y, 3)) for x, y in base], k
    return None, None


def solve(q):
    want, k = expected(q)
    if want is None:
        return None, None
    want = sorted(want)
    hits = []
    for j, o in enumerate(q['options']):
        for apply_transform in (True, False):
            if same(want, canon(points(o.get('fig', ''), apply_transform))):
                hits.append(j)
                break
    return k, hits
