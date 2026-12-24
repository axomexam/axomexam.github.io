#!/usr/bin/env python3
"""Read a 3 x 3 figure matrix and work out which option belongs in the missing cell.

Eight cells are drawn; each is reduced to the features a solver can compare — the kinds of shape and their side count,
how many figures, how many small dots, whether the shape is shaded, its size and its orientation. For every feature the
code fits the simplest rules that hold across the eight known cells (a straight progression along a row, a progression
down a column, a value fixed per column or per row, or a checkerboard), predicts the bottom-right cell and then looks
for the option that matches every prediction.
"""
import json
import math
import re
import sys

CELL = re.compile(r'<rect x="(\d+)" y="(\d+)" width="92" height="92"')
TOL = 0.12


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


def _shapes(fragment):
    """Every drawn primitive in a fragment, with its local geometry."""
    out = []
    stack = [([[1.0, 0.0], [0.0, 1.0]], (0.0, 0.0))]
    for tok in re.finditer(r'<g transform="([^"]+)"|</g>|<polygon points="([^"]+)"([^>]*)>|'
                           r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"([^>]*)>|'
                           r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*>|'
                           r'<polyline points="([^"]+)"([^>]*)>', fragment):
        if tok.group(1) is not None:
            m, t = _xform(tok.group(1))
            pm, pt = stack[-1]
            stack.append(([[pm[0][0] * m[0][0] + pm[0][1] * m[1][0], pm[0][0] * m[0][1] + pm[0][1] * m[1][1]],
                           [pm[1][0] * m[0][0] + pm[1][1] * m[1][0], pm[1][0] * m[0][1] + pm[1][1] * m[1][1]]],
                          _apply(pm, pt, *t)))
        elif tok.group(0) == '</g>':
            if len(stack) > 1:
                stack.pop()
        elif tok.group(2) is not None:
            pts = [tuple(map(float, p.split(','))) for p in tok.group(2).split()]
            m, t = stack[-1]
            out.append({'kind': 'poly', 'sides': len(pts), 'pts': [_apply(m, t, *p) for p in pts],
                        'fill': _fill(tok.group(3))})
        elif tok.group(4) is not None:
            m, t = stack[-1]
            c = _apply(m, t, float(tok.group(4)), float(tok.group(5)))
            k = math.sqrt(abs(m[0][0] * m[1][1] - m[0][1] * m[1][0]))
            out.append({'kind': 'circle', 'sides': 0, 'pts': [c], 'r': float(tok.group(6)) * k,
                        'fill': _fill(tok.group(7))})
        elif tok.group(8) is not None:
            m, t = stack[-1]
            pts = [_apply(m, t, float(tok.group(8)), float(tok.group(9))),
                   _apply(m, t, float(tok.group(10)), float(tok.group(11)))]
            out.append({'kind': 'line', 'sides': 0, 'pts': pts, 'fill': 'none'})
        elif tok.group(12) is not None:
            pts = [tuple(map(float, p.split(','))) for p in tok.group(12).split()]
            m, t = stack[-1]
            out.append({'kind': 'polyline', 'sides': len(pts), 'pts': [_apply(m, t, *p) for p in pts],
                        'fill': _fill(tok.group(13))})
    return out


def _fill(attrs):
    m = re.search(r'fill="([^"]+)"', attrs or '')
    return m.group(1) if m else 'none'


def tile_scale(fragment):
    """Scale factor of the tile a fragment is drawn in (cells use 0.92, option tiles 1.1)."""
    m = re.search(r'<g transform="([^"]+)"', fragment)
    if not m:
        return 1.0
    mm, _ = _xform(m.group(1))
    return math.sqrt(abs(mm[0][0] * mm[1][1] - mm[0][1] * mm[1][0])) or 1.0


def cells(fig):
    """The eight drawn cells, keyed by (row, col) with the cell origin subtracted."""
    marks = [(int(m.group(1)), int(m.group(2))) for m in CELL.finditer(fig)]
    out = {}
    for k, (x, y) in enumerate(marks):
        start = fig.index(f'<rect x="{x}" y="{y}"')
        end = fig.index(f'<rect x="{marks[k + 1][0]}" y="{marks[k + 1][1]}"') if k + 1 < len(marks) else len(fig)
        fragment = fig[start:end]
        shapes = _shapes(fragment)
        for s in shapes:
            s['pts'] = [(px - x, py - y) for px, py in s['pts']]
        out[(round((y - 10) / 104), round((x - 10) / 104))] = (shapes, tile_scale(fragment))
    return out


def features(shapes, tile=1.0):
    """What a solver sees in one cell, with the tile scale divided out so a cell and an option tile compare."""
    dots = [s for s in shapes if s['kind'] == 'circle' and s['r'] <= 8]
    body = [s for s in shapes if s not in dots]
    sides = max([s['sides'] for s in body], default=0)
    big = max(body, key=lambda s: _size(s), default=None)
    return {'dots': len(dots), 'shapes': len(body), 'sides': sides,
            'regular': 1 if big is not None and _regular(big) else 0,
            'shaded': 1 if big and big['fill'] != 'none' else 0,
            'size': round(_size(big) / tile, 1) if big else 0.0,
            'angle': round(_angle(big), 0) if big else 0.0,
            'kind': big['kind'] if big else 'none'}


def _regular(shape):
    """A regular polygon has every vertex the same distance from its centre, so its orientation is not readable."""
    if shape['kind'] != 'poly' or len(shape['pts']) < 3:
        return shape['kind'] == 'circle'
    cx = sum(p[0] for p in shape['pts']) / len(shape['pts'])
    cy = sum(p[1] for p in shape['pts']) / len(shape['pts'])
    rs = [math.hypot(p[0] - cx, p[1] - cy) for p in shape['pts']]
    return max(rs) - min(rs) <= 0.02 * max(rs)


def _size(shape):
    if shape['kind'] == 'circle':
        return 2 * shape.get('r', 0)
    xs = [p[0] for p in shape['pts']]
    ys = [p[1] for p in shape['pts']]
    return max(max(xs) - min(xs), max(ys) - min(ys))


def _angle(shape):
    if shape['kind'] == 'circle' or len(shape['pts']) < 3:
        return 0.0
    cx = sum(p[0] for p in shape['pts']) / len(shape['pts'])
    cy = sum(p[1] for p in shape['pts']) / len(shape['pts'])
    far = max(shape['pts'], key=lambda p: math.hypot(p[0] - cx, p[1] - cy))
    return math.degrees(math.atan2(far[1] - cy, far[0] - cx)) % 360


def grid(fig):
    cs = cells(fig)
    return {(r, c): features(shapes, tile) for (r, c), (shapes, tile) in cs.items()}


def _linear_fit(vals):
    """a*r + b*c + k that reproduces every known cell exactly, or None."""
    import itertools
    known = list(vals.items())
    for trio in itertools.combinations(known, 3):
        (r0, c0), v0 = trio[0]
        (r1, c1), v1 = trio[1]
        (r2, c2), v2 = trio[2]
        mat = [[r0, c0, 1], [r1, c1, 1], [r2, c2, 1]]
        rhs = [v0, v1, v2]
        det = (mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
               - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
               + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0]))
        if abs(det) < 1e-9:
            continue
        fit = _fit_from(mat, rhs, known)
        if fit:
            return fit
    return None


def _fit_from(mat, rhs, known):
    def solve3(m, rhs):
        d = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
             - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
             + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        xs = []
        for col in range(3):
            mm = [row[:] for row in m]
            for row in range(3):
                mm[row][col] = rhs[row]
            dd = (mm[0][0] * (mm[1][1] * mm[2][2] - mm[1][2] * mm[2][1])
                  - mm[0][1] * (mm[1][0] * mm[2][2] - mm[1][2] * mm[2][0])
                  + mm[0][2] * (mm[1][0] * mm[2][1] - mm[1][1] * mm[2][0]))
            xs.append(dd / d)
        return xs
    a, b, k = solve3(mat, rhs)
    for (r, c), v in known:
        if abs(a * r + b * c + k - v) > 1e-6:
            return None
    return a, b, k


def models(vals):
    """Every simple rule that reproduces the eight known cells, as (name, predictor)."""
    out = []
    lin = _linear_fit(vals)
    if lin:
        a, b, k = lin
        out.append(('row+col', lambda r, c: a * r + b * c + k + 0.0))
    by_col = {}
    for (r, c), v in vals.items():
        by_col.setdefault(c, set()).add(round(v, 2))
    if all(len(s) == 1 for s in by_col.values()):
        out.append(('per column', lambda r, c: list(by_col[c])[0]))
    by_row = {}
    for (r, c), v in vals.items():
        by_row.setdefault(r, set()).add(round(v, 2))
    if all(len(s) == 1 for s in by_row.values()):
        out.append(('per row', lambda r, c: list(by_row[r])[0]))
    par = {}
    for (r, c), v in vals.items():
        par.setdefault((r + c) % 2, set()).add(round(v, 2))
    if all(len(s) == 1 for s in par.values()) and len(par) == 2:
        out.append(('checkerboard', lambda r, c: list(par[(r + c) % 2])[0]))
    return out


def angle_model(g):
    """A per-row turn: every row's step from column to column is the same angle."""
    missing = (2, 2)
    rows = {}
    for (r, c), v in g.items():
        if (r, c) == missing:
            continue
        rows.setdefault(r, {})[c] = v['angle']
    steps = set()
    for r, cols in rows.items():
        if 0 in cols and 1 in cols:
            steps.add(round((cols[1] - cols[0]) % 360, 1))
    if len(steps) != 1:
        return None
    step = steps.pop()
    if step == 0:
        return None
    return (rows[2][1] + step) % 360


def predict(g):
    """Predicted features for the missing cell plus the rules that produced them."""
    missing = (2, 2)
    pred, used, ambiguous = {}, [], []
    known = {k: v for k, v in g.items() if k != missing}
    flat = {f for f in ('dots', 'shapes', 'sides', 'shaded') if len({v[f] for v in known.values()}) > 1}
    if not flat and all(v['regular'] == 0 for v in known.values()):
        turn = angle_model(g)
        if turn is not None:
            pred['angle'] = round(turn, 1)
            used.append(('angle', 'per row turn'))
    for f in ('dots', 'shapes', 'sides', 'shaded', 'size'):
        vals = {k: v[f] for k, v in g.items() if k != missing}
        ms = models(vals)
        if not ms:
            continue
        values = {round(m[1](*missing), 2) for m in ms}
        used.append((f, ms[0][0]))
        if len(values) > 1:
            ambiguous.append((f, sorted(values)))
        pred[f] = round(ms[0][1](*missing), 2)
    return pred, used, ambiguous


def match(pred, feats):
    for f, v in pred.items():
        got = feats[f]
        if f == 'angle':
            if min(abs((got - v) % 360), 360 - abs((got - v) % 360)) > 6:
                return False
        elif f == 'size':
            if abs(got - v) > max(2.0, TOL * max(got, v)):
                return False
        elif round(got, 2) != round(v, 2):
            return False
    return True


if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = none = amb = 0
    for i, q in enumerate(d):
        g = grid(q['fig'])
        pred, used, ambiguous = predict(g)
        hits = [j for j, o in enumerate(q['options'])
                if match(pred, features(_shapes(o['fig']), tile_scale(o['fig'])))]
        if not pred:
            none += 1
            print(f'[{i}] no rule found for the known cells')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} does not fit {pred}; matching {hits} (rules {used})')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options fit {pred}: {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | key does not fit: {bad} | several fit: {amb} | no rule: {none} of {len(d)}')
