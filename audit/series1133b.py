"""Batch 1133: test each series row against the rule families it can carry."""
import json
import math
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402
import series1133 as S  # noqa: E402

FAMILIES = ['turn', 'fill', 'kind', 'dots', 'sides', 'size', 'length', 'lines']


def kinds(shapes_):
    out = []
    for s in shapes_:
        if s[0] == 'P':
            out.append('polygon%d' % len(s[1]))
        elif s[0] == 'C':
            out.append('dot' if s[3] < 15 else 'circle')
        elif s[0] == 'R':
            out.append('rect')
        elif s[0] == 'L':
            out.append('line')
    return sorted(out)


def fills(shapes_):
    return sorted({s[2] for s in shapes_})


def dots(shapes_):
    return sum(1 for s in shapes_ if s[0] == 'C' and s[3] < 15)


def side_count(shapes_):
    for s in shapes_:
        if s[0] == 'P':
            return len(s[1])
        if s[0] == 'R':
            return 4
    return None


def span(shapes_):
    pts = [p for s in shapes_ for p in s[1]]
    if not pts:
        return 0
    w = max(p[0] for p in pts) - min(p[0] for p in pts)
    h = max(p[1] for p in pts) - min(p[1] for p in pts)
    for s in shapes_:
        if s[0] == 'C' and s[3] >= 15:
            w = h = 2 * s[3]
        elif s[0] == 'C' and dots(shapes_) == 1:
            w = h = 2 * s[3]                     # a lone small circle is a shrinking circle, not a dot
    return round(max(w, h))


def length(shapes_):
    line = next((s for s in shapes_ if s[0] == 'L'), None)
    if not line:
        return 0
    (x1, y1), (x2, y2) = line[1]
    tri = next((s for s in shapes_ if s[0] == 'P'), None)
    if tri:
        pts = tri[1]
        cx = sum(p[0] for p in pts) / 3.0
        cy = sum(p[1] for p in pts) / 3.0
        tip = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        sx, sy = (x1, y1) if math.hypot(x1 - tip[0], y1 - tip[1]) > math.hypot(x2 - tip[0], y2 - tip[1]) else (x2, y2)
        return round(math.hypot(sx - tip[0], sy - tip[1]))
    return round(math.hypot(x2 - x1, y2 - y1))


def tri_angle(shapes_):
    """orientation of a triangle, taken mod 120 degrees because the shape repeats every 120"""
    tri = next((s for s in shapes_ if s[0] == 'P' and len(s[1]) == 3), None)
    if not tri:
        return None
    pts = tri[1]
    cx = sum(p[0] for p in pts) / 3.0
    cy = sum(p[1] for p in pts) / 3.0
    angs = [math.degrees(math.atan2(p[1] - cy, p[0] - cx)) % 120 for p in pts]
    # the three should agree; take the circular mean
    s = sum(math.sin(math.radians(a * 3)) for a in angs)
    c = sum(math.cos(math.radians(a * 3)) for a in angs)
    return round((math.degrees(math.atan2(s, c)) / 3.0) % 120)


def dir8(shapes_):
    if any(s[0] == 'L' for s in shapes_) and any(s[0] == 'P' for s in shapes_):
        return S.tip(shapes_)
    return None


def line_angles(shapes_):
    out = set()
    for s in shapes_:
        if s[0] == 'L':
            (x1, y1), (x2, y2) = s[1]
            out.add(int(round((math.degrees(math.atan2(y2 - y1, x2 - x1)) % 180) / 45)) % 4)
    return tuple(sorted(out))


def series(values, mod=None, tol=0):
    if any(v is None for v in values):
        return None, None
    d1 = (values[1] - values[0]) % mod if mod else values[1] - values[0]
    d2 = (values[2] - values[1]) % mod if mod else values[2] - values[1]
    if abs(d1 - d2) > tol or d1 == 0:
        return None, None
    nxt = values[2] + d1
    return d1, (nxt % mod if mod else nxt)


def test_row(q):
    ps = S.panels(q['fig'])
    if len(ps) != 3:
        return None
    key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
    opts = [A.option_prims(o) for o in q['options']]
    out = {}
    d8 = [dir8(p) for p in ps]
    if all(v is not None for v in d8):
        s, nxt = series(d8, 8)
        if s is not None:
            out['turn'] = [j for j, o in enumerate(opts) if dir8(o) == nxt]
    tri = [tri_angle(p) for p in ps]
    if all(v is not None for v in tri):
        s, nxt = series(tri, 120, tol=6)
        if s is not None:
            out['turn'] = [j for j, o in enumerate(opts)
                           if tri_angle(o) is not None and min(abs(tri_angle(o) - nxt), 120 - abs(tri_angle(o) - nxt)) <= 6]
    single = [line_angles(p) for p in ps]
    if all(len(x) == 1 for x in single):
        vals = [x[0] for x in single]
        s, nxt = series(vals, 4)
        if s is not None:
            out['line'] = [j for j, o in enumerate(opts) if line_angles(o) == (nxt,)]
    la = [line_angles(p) for p in ps]
    if all(len(x) == 2 for x in la):
        if la[0] == la[2] and la[1] != la[0]:
            out['lines'] = [j for j, o in enumerate(opts) if line_angles(o) == la[1]]
    f = [tuple(fills(p)) for p in ps]
    k = [tuple(kinds(p)) for p in ps]
    if f[0] == f[2] and f[1] != f[0]:
        out['fill'] = [j for j, o in enumerate(opts) if tuple(fills(o)) == f[1] and tuple(kinds(o)) == k[0]]
    if k[0] == k[2] and k[1] != k[0]:
        out['kind'] = [j for j, o in enumerate(opts) if tuple(kinds(o)) == k[1]]
    dd = [dots(p) for p in ps]
    if dd[0] and dd[1] == 2 * dd[0] and dd[2] == 2 * dd[1]:
        out['dots'] = [j for j, o in enumerate(opts) if dots(o) == 2 * dd[2]]
    elif dd[0] and dd[1] * 2 == dd[0] and dd[2] * 2 == dd[1]:
        out['dots'] = [j for j, o in enumerate(opts) if dots(o) == dd[2] // 2]
    else:
        s, nxt = series(dd)
        if s is not None and nxt >= 0:
            out['dots'] = [j for j, o in enumerate(opts) if dots(o) == nxt]
    sc = [side_count(p) for p in ps]
    s, nxt = series(sc)
    if s is not None:
        out['sides'] = [j for j, o in enumerate(opts) if side_count(o) == nxt]
    sp = [span(p) for p in ps]
    if all(v for v in sp):
        d1, d2 = sp[1] - sp[0], sp[2] - sp[1]
        if d1 and abs(d1 - d2) <= 2:
            out['size'] = [j for j, o in enumerate(opts) if abs(span(o) - (sp[2] + d1)) <= 6]
        elif sp[0] < sp[1] < sp[2]:
            out['size'] = [j for j, o in enumerate(opts) if span(o) > sp[2]]
        elif sp[0] > sp[1] > sp[2]:
            out['size'] = [j for j, o in enumerate(opts) if 0 < span(o) < sp[2]]
    ln = [length(p) for p in ps]
    if all(ln) and ln[0] < ln[1] < ln[2]:
        out['length'] = [j for j, o in enumerate(opts) if length(o) > ln[2]]
    elif all(ln) and ln[0] > ln[1] > ln[2] > 0:
        out['length'] = [j for j, o in enumerate(opts) if 0 < length(o) < ln[2]]
    return out, key


def main():
    qs = json.load(open(sys.argv[1], encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        r = test_row(q)
        if not r:
            bad.append((i, 'cannot read three boxes'))
            continue
        out, key = r
        good = [name for name, hits in out.items() if hits == [key]]
        if not good:
            bad.append((i, 'no family gives the key; measured %s, key %d' % (out, key)))
    print('rows', len(qs), 'failing:', len(bad))
    for b in bad:
        print('  row %-2d %s' % (b[0], b[1]))


if __name__ == '__main__':
    main()
