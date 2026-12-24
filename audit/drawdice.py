#!/usr/bin/env python3
"""Draw dice views: three faces per cube, either pips, a letter or a colour on each face.

The face geometry matches the figures already in the banks, so a redrawn cube sits in the same style: top face,
left face and right face as skewed parallelograms, with pips placed by bilinear interpolation inside a face.
"""
PIPS = {
    1: [(0.5, 0.5)],
    2: [(0.3, 0.3), (0.7, 0.7)],
    3: [(0.3, 0.3), (0.5, 0.5), (0.7, 0.7)],
    4: [(0.3, 0.3), (0.7, 0.3), (0.3, 0.7), (0.7, 0.7)],
    5: [(0.3, 0.3), (0.7, 0.3), (0.5, 0.5), (0.3, 0.7), (0.7, 0.7)],
    6: [(0.3, 0.2), (0.7, 0.2), (0.3, 0.5), (0.7, 0.5), (0.3, 0.8), (0.7, 0.8)],
}
COLOUR = {'Red': '#dc2626', 'Yellow': '#facc15', 'Green': '#16a34a', 'Orange': '#f97316',
          'Purple': '#7c3aed', 'Blue': '#2563eb'}


def _face(cx, which):
    if which == 'top':
        return [(cx, 50.0), (cx + 32.9, 31.0), (cx, 12.0), (cx - 32.9, 31.0)]
    if which == 'left':
        return [(cx, 50.0), (cx - 32.9, 31.0), (cx - 32.9, 69.0), (cx, 88.0)]
    return [(cx, 50.0), (cx + 32.9, 31.0), (cx + 32.9, 69.0), (cx, 88.0)]


def _at(poly, u, v):
    a, b, _c, d = poly
    x = a[0] + u * (b[0] - a[0]) + v * (d[0] - a[0])
    y = a[1] + u * (b[1] - a[1]) + v * (d[1] - a[1])
    return x, y


def _centre(poly):
    return (sum(p[0] for p in poly) / 4, sum(p[1] for p in poly) / 4)


def dice_svg(views):
    """`views` is a list of cubes, each a list of three face values (top, left, right)."""
    n = len(views)
    width = 60 + 110 * (n - 1) + 80
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 118" width="{int(width * 1.4)}" '
           f'height="165">',
           f'<rect x="2" y="2" width="{width - 4}" height="114" rx="10" fill="none" stroke="#e2e8f0"/>']
    for i, view in enumerate(views):
        cx = 60.0 + 110 * i
        for which, val in zip(('top', 'left', 'right'), view):
            poly = _face(cx, which)
            pts = ' '.join(f'{x},{y}' for x, y in poly)
            fill = COLOUR.get(val, '#f8fafc') if isinstance(val, str) else '#f8fafc'
            out.append(f'<polygon points="{pts}" fill="{fill}" stroke="#475569" stroke-width="1.4" '
                       f'stroke-linejoin="round"/>')
            if isinstance(val, int):
                for u, v in PIPS[val]:
                    x, y = _at(poly, u, v)
                    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#334155"/>')
            elif val not in COLOUR:
                x, y = _centre(poly)
                out.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" font-size="20" font-weight="700" '
                           f'text-anchor="middle" fill="#334155" font-family="Arial, Helvetica, sans-serif">'
                           f'{val}</text>')
        out.append(f'<text x="{cx:.0f}" y="112" font-size="10" fill="#94a3b8" text-anchor="middle" '
                   f'font-family="sans-serif">{i + 1}</text>')
    out.append('</svg>')
    return ''.join(out)
