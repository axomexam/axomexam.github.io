"""Batch 1065: read the SVG of an embedded-figure row and decide which option is really embedded in it."""
import re


def _pts(s):
    return [tuple(float(v) for v in p.split(',')) for p in s.split()]


def segments(svg, only_first=True):
    """Every straight segment of the drawing: <line> endpoints plus <polygon> edges (closed)."""
    out = []
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', svg):
        p = _pts(m.group(1))
        out += [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
    for m in re.finditer(r'<line[^>]*x1="([\d.]+)"[^>]*y1="([\d.]+)"[^>]*x2="([\d.]+)"[^>]*y2="([\d.]+)"', svg):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        out.append(((x1, y1), (x2, y2)))
    return out


def option_edges(svg):
    m = re.search(r'<polygon[^>]*points="([^"]+)"', svg)
    if not m:
        return []
    p = _pts(m.group(1))
    return [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def covered(edge, segs, tol=0.6):
    (p, q) = edge
    for a, b in segs:
        length = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 or 1.0
        if abs(_cross(a, b, p)) / length > tol or abs(_cross(a, b, q)) / length > tol:
            continue
        lo_x, hi_x = min(a[0], b[0]) - tol, max(a[0], b[0]) + tol
        lo_y, hi_y = min(a[1], b[1]) - tol, max(a[1], b[1]) + tol
        if all(lo_x <= t[0] <= hi_x and lo_y <= t[1] <= hi_y for t in (p, q)):
            return True
    return False


def _scale_of(svg, qsvg):
    import re as _re
    def vb(s):
        m = _re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
        return float(m.group(1)) if m else 100.0
    f = vb(qsvg) / vb(svg)
    m = _re.search(r'transform="scale\(([\d.]+)\)"', svg)
    return f * (float(m.group(1)) if m else 1.0)


def embedded(qsvg, osvg):
    """Return (edges_covered, total_edges) for one option against the drawing, in the drawing's units."""
    segs = segments(qsvg)
    # option figures share the drawing's coordinate system; the viewBox only changes display size
    k = 1.0
    edges = option_edges(osvg)
    hit = [cov for cov in (covered(e, segs) for e in edges)]
    return sum(hit), len(edges)


def embedded_anywhere(qsvg, osvg):
    """True when the option figure appears in the drawing after a pure translation (same size and shape)."""
    segs = segments(qsvg)
    # option figures share the drawing's coordinate system; the viewBox only changes display size
    k = 1.0
    edges = option_edges(osvg)
    if not edges:
        return False
    anchors = {(round(x, 1), round(y, 1)) for e in segs for x, y in e}
    for ax, ay in anchors:
        for ux, uy in {(round(edges[0][0][0], 1), round(edges[0][0][1], 1))}:
            dx, dy = ax - ux, ay - uy
            if all(covered(((p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy)), segs) for p, q in edges):
                return True
    return False


def describe_edges(qsvg, osvg):
    """Which drawing segments carry each edge of the option, as human text."""
    segs = segments(qsvg)
    out = []
    for e in option_edges(osvg):
        for a, b in segs:
            if covered(e, [ (a, b) ]):
                out.append((e, a, b))
                break
    return out


def _clean(svg):
    """Drop the decorative frame rect so it is not read as a square in the figure."""
    s = re.sub(r'<rect[^>]*(?:rx="[89]"|fill="#ffffff")[^>]*/>', '', svg)
    return re.sub(r'<rect x="2" y="2"[^>]*/>', '', s)


def kinds(svg):
    """Shape kinds present in a figure: circle, square, rectangle, triangle, pentagon, star, segment."""
    s = _clean(svg)
    out = []
    for _ in re.finditer(r'<circle\b', s):
        out.append('circle')
    for m in re.finditer(r'<rect[^>]*x="([\d.]+)"[^>]*y="([\d.]+)"[^>]*width="([\d.]+)"[^>]*height="([\d.]+)"', s):
        w, h = float(m.group(3)), float(m.group(4))
        out.append('square' if abs(w - h) < 1.5 else 'rectangle')
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', s):
        n = len(m.group(1).split())
        out.append({3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 10: 'star'}.get(n, '%d-sided polygon' % n))
    if '<line' in s:
        out.append('straight lines')
    return out
