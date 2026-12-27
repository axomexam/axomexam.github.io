"""Batch 1072: read the 3x3 pattern grid and say which figure the empty cell must carry."""
import math
import re

CELL = re.compile(r'<g transform="translate\(([\d.]+),([\d.]+)\)">(.*?)</g>', re.S)
Q = re.compile(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>\?</text>')


def shape(inner):
    ink = re.sub(r'<[^>]*(?:stroke="#e2e8f0"|fill="#e2e8f0"|fill="#ffffff")[^>]*>', '', inner)
    polys = [m.group(1) for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', ink)]
    circles = len(re.findall(r'<circle', ink))
    rects = len(re.findall(r'<rect', ink))
    if circles:
        return 'circle'
    if rects:
        return 'square'
    if not polys:
        return '?'
    pts = [tuple(float(v) for v in t.split(',')) for t in polys[0].split()]
    n = len(pts)
    if n == 3:
        cx = sum(p[0] for p in pts) / 3
        cy = sum(p[1] for p in pts) / 3
        ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        if abs(ay - cy) >= abs(ax - cx):
            return 'triangle pointing ' + ('down' if ay > cy else 'up')
        return 'triangle pointing ' + ('right' if ax > cx else 'left')
    return {4: 'diamond', 5: 'pentagon', 6: 'hexagon', 8: 'octagon', 10: 'star'}.get(n, '%d-gon' % n)


def cell_xy(x, y):
    return int(round((y - 12) / 79)), int(round((x - 12) / 79))


def grid(fig):
    g = [[None] * 3 for _ in range(3)]
    for m in CELL.finditer(fig):
        r, c = cell_xy(float(m.group(1)), float(m.group(2)))
        if 0 <= r < 3 and 0 <= c < 3:
            g[r][c] = shape(m.group(3))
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
        full = {v for v in known([g[r][c] for r in range(3) for c in range(3)])}
        if row and full - set(row) and col and full - set(col):
            miss_row, miss_col = full - set(row), full - set(col)
            if len(miss_row) == 1 and len(miss_col) == 1 and miss_row == miss_col:
                want = miss_row.pop()
        if want is None and row:
            # the rows are the same three figures, each row shifted one place from the row above
            rows = [g[r] for r in range(3)]
            filled = [r for r in rows if all(v not in (None, '?') for v in r)]
            if len(filled) >= 1:
                base = filled[0]
                shift = (rows.index(base) - hr) % 3
                guess = base[(hc + shift) % 3]
                if guess not in (None, '?'):
                    want = guess
    if want is None:
        return None, None, g
    hits = [j for j, o in enumerate(q['options'])
            if shape(re.sub(r'<svg[^>]*>|</svg>', '', o.get('fig', ''))) == want]
    return want, hits, g
