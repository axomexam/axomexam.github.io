"""Batch 1068: read a 3x3 figure matrix as (outer, inner) pairs and work out the missing cell."""
import re


def shape_name(pts):
    n = len(pts)
    if n == 10:
        return 'star'
    if n == 3:
        cx = sum(p[0] for p in pts) / 3
        cy = sum(p[1] for p in pts) / 3
        ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        dx, dy = ax - cx, ay - cy
        if abs(dy) >= abs(dx):
            return 'triangle pointing ' + ('down' if dy > 0 else 'up')
        return 'triangle pointing ' + ('right' if dx > 0 else 'left')
    if n == 5:
        return 'pentagon'
    if n == 6:
        return 'hexagon'
    if n == 4:
        axis = sum(1 for p, q in zip(pts, pts[1:] + pts[:1])
                   if abs(p[0] - q[0]) < 1e-6 or abs(p[1] - q[1]) < 1e-6) == 4
        return 'square' if axis else 'diamond'
    return '%d-gon' % n


def polygons(svg):
    return [[tuple(float(v) for v in t.split(',')) for t in m.group(1).split()]
            for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', svg)]


def desc(inner):
    """The two things a matrix cell can carry: the outer shape and then an inner shape or a number of dots."""
    ps = polygons(inner)
    out = [shape_name(ps[0])] if ps else []
    if len(ps) > 1:
        out.append(shape_name(ps[1]))
    else:
        n = len(re.findall(r'<circle', inner))
        if n:
            out.append('%d dot%s' % (n, '' if n == 1 else 's'))
        elif ps:
            out.append('shaded' if 'fill="#a5b4fc"' in inner else 'plain')
    return out


def cells(svg):
    """The nine cells in reading order, each a list of shape names (outer first); empty list for the missing cell."""
    out = []
    for m in re.finditer(r'<g transform="translate\(([\d.]+) ([\d.]+)\) scale\(([\d.]+)\)">(.*?)</g>', svg, re.S):
        out.append([shape_name(p) for p in polygons(m.group(4))])
    return out


def grid_of(svg):
    """The nine cells placed by their own translate() coordinates, so the blank can be anywhere."""
    grid = [[[] for _ in range(3)] for _ in range(3)]
    for m in re.finditer(r'<g transform="translate\(([\d.]+) ([\d.]+)\) scale\(([\d.]+)\)">(.*?)</g>', svg, re.S):
        x, y = float(m.group(1)), float(m.group(2))
        c, r = int(round((x - 2) / 32)), int(round((y - 2) / 32))
        if 0 <= r < 3 and 0 <= c < 3:
            grid[r][c] = desc(m.group(4))
    return grid


def solve(q):
    grid = grid_of(q['fig'])
    holes = [(r, c) for r in range(3) for c in range(3) if not grid[r][c]]
    if len(holes) != 1:
        return None, None, None, '%d blank cells' % len(holes)
    hr, hc = holes[0]
    outers = {grid[r][c][0] for r in range(3) for c in range(3) if grid[r][c] and r == hr}
    inners = {grid[r][c][1] for r in range(3) for c in range(3) if len(grid[r][c]) > 1 and c == hc}
    want_out = sorted(outers)
    want_in = sorted(inners)
    if len(want_out) != 1 or len(want_in) != 1:
        return None, None, None, 'row/column not fixed'
    want = [want_out[0], want_in[0]]
    hits = [j for j, o in enumerate(q['options']) if desc(o.get('fig', ''))[:2] == want]
    return want, hits, grid, 'ok'
