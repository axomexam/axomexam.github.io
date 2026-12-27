"""Batch 1066: read the panels of a figure-analogy row, find the transform A -> B, apply it to C."""
import re

C = (50.0, 50.0)
NAMES = ['rotation by 90 degrees clockwise', 'rotation by 180 degrees', 'rotation by 90 degrees anticlockwise',
         'mirror image across the vertical axis', 'mirror image across the horizontal axis',
         'mirror image across the diagonal']


def _t(kind, p):
    x, y = p
    cx, cy = C
    dx, dy = x - cx, y - cy
    return [(cx + dy, cy - dx), (cx - dx, cy - dy), (cx - dy, cy + dx),
            (cx - dx, cy + dy), (cx + dx, cy - dy), (cx + dy, cy + dx)][kind]


def _rotate(inner):
    """Transform index of a rotate() attribute, or None when the panel has no rotation."""
    r = re.search(r'rotate\((-?\d+)', inner)
    if not r:
        return None
    ang = int(r.group(1)) % 360
    return {90: 0, 180: 1, 270: 2}.get(ang)


def segs(inner, apply_rotate=True):
    """Segments of the figure in panel coordinates: <line> and <polygon> edges, rotate() applied."""
    out = []
    for m in re.finditer(r'<line[^>]*x1="([\d.-]+)"[^>]*y1="([\d.-]+)"[^>]*x2="([\d.-]+)"[^>]*y2="([\d.-]+)"', inner):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        out.append(((x1, y1), (x2, y2)))
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', inner):
        p = [tuple(float(v) for v in t.split(',')) for t in m.group(1).split()]
        out += [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
    k = _rotate(inner) if apply_rotate else None
    if k is not None:
        out = [(_t(k, a), _t(k, b)) for a, b in out]
    return out


def blocks(svg):
    """Every translate() group of the question drawing, in reading order (top row first, then left to right)."""
    out = []
    for m in re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\)">', svg):
        x, y = float(m.group(1)), float(m.group(2))
        tail = svg[m.end():]
        depth, end = 1, len(tail)
        for g in re.finditer(r'</?g\b', tail):
            depth += -1 if g.group(0).startswith('</') else 1
            if depth == 0:
                end = g.start()
                break
        out.append((y, x, tail[:end]))
    out.sort()
    return [(x, y, inner) for y, x, inner in out]


def rects(svg):
    """The empty answer boxes: their top-left corners and size."""
    return [(float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)))
            for m in re.finditer(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]


def by_bounds(svg):
    """Every figure of the drawing, assigned to the box it sits in, in panel-local coordinates."""
    allsegs = segs(svg, apply_rotate=False)
    out = []
    for (x, y, w, h) in rects(svg):
        inside = [(a, b) for a, b in allsegs
                  if x <= (a[0] + b[0]) / 2 <= x + w and y <= (a[1] + b[1]) / 2 <= y + h]
        if inside:
            out.append((x, y, [((a[0] - x, a[1] - y), (b[0] - x, b[1] - y)) for a, b in inside]))
    out.sort()
    return [i for _, _, i in out]


def figures(q):
    """The drawn figures of one analogy row, A then B then C."""
    bs = blocks(q['fig'])
    if len(bs) >= 3:
        return [segs(b[2]) for b in bs]
    return by_bounds(q['fig'])


def norm(s):
    if not s:
        return []
    pts = [p for a, b in s for p in (a, b)]
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return sorted((round((a[0] + b[0]) / 2 - cx, 1), round((a[1] + b[1]) / 2 - cy, 1),
                   round(abs(a[0] - b[0]) + abs(a[1] - b[1]), 1)) for a, b in s)


def same(a, b, tol=1.5):
    na, nb = norm(a), norm(b)
    if not na or len(na) != len(nb):
        return False
    return all(abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol and abs(p[2] - q[2]) <= tol
               for p, q in zip(na, nb))


def rule(a, b):
    for k in range(6):
        if same([(_t(k, p), _t(k, q)) for p, q in a], b):
            return k
    return None


def solve(q):
    ps = figures(q)
    if len(ps) < 3:
        return None, None, None
    pA, pB, pC = ps[:3]
    k = rule(pA, pB)
    if k is None:
        return None, None, None
    want = [(_t(k, p), _t(k, q2)) for p, q2 in pC]
    hits = [j for j, o in enumerate(q['options']) if same(want, segs(o.get('fig', '')))]
    return k, want, hits
