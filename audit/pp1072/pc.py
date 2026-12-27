"""Batch 1072: read the 3x3 pattern grid and say which figure the empty cell must carry.

A cell can hold an arrow (a line with a head), dots, or one drawn shape that may be shaded or
outline, so the descriptor has to carry the direction, the count and the fill as well as the outline.
"""
import math
import re

CELL = re.compile(r'<g transform="translate\(([\d.]+),([\d.]+)\)">(.*?)</g>', re.S)
Q = re.compile(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>\?</text>')
NAMES = {3: 'triangle', 4: 'diamond', 5: 'pentagon', 6: 'hexagon', 8: 'octagon', 10: 'star'}
DIRS = {0: 'right', 45: 'down-right', 90: 'down', 135: 'down-left', 180: 'left', 225: 'up-left',
        270: 'up', 315: 'up-right'}


def _fill(inner):
    return 'shaded' if 'fill="#334155"' in inner else 'outline'


def desc(inner):
    """One drawn cell as a comparable string."""
    if '<line' in inner and '<polygon' in inner:
        line = re.search(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', inner)
        poly = re.search(r'<polygon[^>]*points="([^"]+)"', inner)
        x1, y1 = float(line.group(1)), float(line.group(2))
        pts = [tuple(float(v) for v in t.split(',')) for t in poly.group(1).split()]
        hx = sum(p[0] for p in pts) / len(pts)
        hy = sum(p[1] for p in pts) / len(pts)
        ang = int(round(math.degrees(math.atan2(hy - y1, hx - x1)) / 45.0)) * 45 % 360
        return 'arrow ' + DIRS[ang]
    dots = re.findall(r'<circle[^>]*r="([\d.]+)"', inner)
    if dots and all(float(r) <= 8 for r in dots) and len(dots) >= 1 and '<ellipse' not in inner:
        return '%d dots' % len(dots)
    if '<ellipse' in inner:
        return 'ellipse ' + _fill(inner)
    if '<circle' in inner:
        return 'circle ' + _fill(inner)
    polys = re.findall(r'<polygon[^>]*points="([^"]+)"', inner)
    if polys:
        n = len(polys[0].split())
        if n == 3:
            pts = [tuple(float(v) for v in t.split(',')) for t in polys[0].split()]
            cx = sum(p[0] for p in pts) / 3
            cy = sum(p[1] for p in pts) / 3
            ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
            ang = int(round(math.degrees(math.atan2(ay - cy, ax - cx)) / 45.0)) * 45 % 360
            return 'triangle ' + DIRS[ang] + ' ' + _fill(inner)
        return NAMES.get(n, '%d-gon' % n) + ' ' + _fill(inner)
    if '<rect' in inner:
        return 'square ' + _fill(inner)
    return '?'


def ink(inner):
    """Drop the frame and the cell borders so only the figure is described."""
    return re.sub(r'<rect[^>]*(?:stroke="#e2e8f0"|fill="none" stroke="#e2e8f0")[^>]*/>', '', inner)


def cell_xy(x, y):
    return int(round((y - 12) / 79)), int(round((x - 12) / 79))


def grid(fig):
    g = [[None] * 3 for _ in range(3)]
    for m in CELL.finditer(fig):
        r, c = cell_xy(float(m.group(1)), float(m.group(2)))
        if 0 <= r < 3 and 0 <= c < 3:
            g[r][c] = desc(ink(m.group(3)))
    for m in Q.finditer(fig):
        r, c = cell_xy(float(m.group(1)) - 37, float(m.group(2)) - 54)
        if 0 <= r < 3 and 0 <= c < 3:
            g[r][c] = '?'
    return g


def solve(q):
    g = grid(q['fig'])
    holes = [(r, c) for r in range(3) for c in range(3) if g[r][c] in (None, '?')]
    if len(holes) != 1:
        return None, None, g
    hr, hc = holes[0]

    def known(vals):
        return [v for v in vals if v not in (None, '?')]

    col = known([g[r][hc] for r in range(3) if r != hr])
    row = known([g[hr][c] for c in range(3) if c != hc])
    want = None
    if col and len(set(col)) == 1:
        want = col[0]
    elif row and len(set(row)) == 1:
        want = row[0]
    else:
        rows = [g[r] for r in range(3)]
        full = known([v for r in rows for v in r])
        if row and col:
            miss_row = set(full) - set(row)
            miss_col = set(full) - set(col)
            if len(miss_row) == 1 and miss_row == miss_col:
                want = miss_row.pop()
        if want is None:
            complete = [r for r in rows if all(v not in (None, '?') for v in r)]
            if complete:
                base = complete[0]
                shift = (rows.index(base) - hr) % 3
                guess = base[(hc + shift) % 3]
                if guess not in (None, '?'):
                    want = guess
    if want is None:
        return None, None, g
    hits = [j for j, o in enumerate(q['options']) if desc(ink(o.get('fig', ''))) == want]
    return want, hits, g
