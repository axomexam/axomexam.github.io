"""Batch 1131: rebuild each analogy row and check which option the rule gives."""
import json
import math
import re
import sys

TOL = 4.0
PANELS = [(15, 115, 65), (135, 235, 185), (275, 375, 325)]
OPT_C = (50.0, 50.0)


def prims(svg):
    out = []
    for m in re.finditer(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"([^/]*)/>', svg or ''):
        x1, y1, x2, y2, rest = m.groups()
        if 'e2e8f0' in rest:
            continue
        out.append(('L', [(float(x1), float(y1)), (float(x2), float(y2))], 'fill'))
    for m in re.finditer(r'<polygon points="([^"]+)"([^/]*)/>', svg or ''):
        pts = [(float(a), float(b)) for a, b in (p.split(',') for p in m.group(1).split())]
        out.append(('P', pts, 'none' if 'fill="none"' in m.group(2) else 'fill'))
    for m in re.finditer(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"([^/]*)/>', svg or ''):
        x, y, r, rest = m.groups()
        out.append(('C', [(float(x), float(y))], 'none' if 'fill="none"' in rest else 'fill', float(r)))
    for m in re.finditer(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"([^/]*)/>', svg or ''):
        if 'e2e8f0' in m.group(5):
            continue
        x, y, w, h, rest = m.groups()
        out.append(('R', [(float(x), float(y)), (float(x) + float(w), float(y) + float(h))],
                    'none' if 'fill="none"' in rest else 'fill'))
    return out


def panel_of(p):
    x = p[1][0][0]
    for i, (lo, hi, cx) in enumerate(PANELS):
        if lo <= x <= hi:
            return i
    return None


def rel(p, cx=0.0, cy=60.0):
    return (p[0], [(x - cx, y - cy) for x, y in p[1]], p[2]) + ((p[3],) if len(p) > 3 else ())


def xform(p, f):
    return (p[0], [f(x, y) for x, y in p[1]], p[2]) + ((p[3],) if len(p) > 3 else ())


def origin(p, cx=0.0, cy=0.0):
    return (p[0], [(x + cx, y + cy) for x, y in p[1]], p[2]) + ((p[3],) if len(p) > 3 else ())


def dist(a, b):
    return max(math.hypot(x1 - x2, y1 - y2) for (x1, y1), (x2, y2) in zip(a[1], b[1]))


def same(a, b):
    if a[0] != b[0] or a[2] != b[2]:
        return False
    if len(a[1]) != len(b[1]):
        return False
    if len(a) > 3 and abs(a[3] - b[3]) > 1.0:
        return False
    if a[0] in ('L', 'R'):
        return dist(a, b) < TOL
    # polygons and circles: nearest vertex match, cyclic shift allowed
    n = len(a[1])
    for seq in (b[1], list(reversed(b[1]))):
        for k in range(n):
            shifted = seq[k:] + seq[:k]
            if all(math.hypot(p[0] - q[0], p[1] - q[1]) < TOL for p, q in zip(a[1], shifted)):
                return True
    return False


def covers(expected, actual):
    if len(expected) != len(actual):
        return False
    pool = list(actual)
    for e in expected:
        hit = next((a for a in pool if same(e, a)), None)
        if hit is None:
            return False
        pool.remove(hit)
    return True


def rot(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return lambda x, y: (x * c - y * s, x * s + y * c)


def mirror_h():
    return lambda x, y: (-x, y)


def mirror_v():
    return lambda x, y: (x, -y)


def by_panel(pl):
    out = {0: [], 1: [], 2: []}
    for p in pl:
        k = panel_of(p)
        if k is not None:
            cx = PANELS[k][2]
            out[k].append(rel(p, cx, 60.0))
    return out


def find_rotation(pa, pb):
    for deg in (45, 90, 135, 180, 225, 270, 315):
        if pa and covers([xform(p, rot(deg)) for p in pa], pb):
            return ('rot', deg)
    if pa and covers([xform(p, mirror_h()) for p in pa], pb):
        return ('mirror_h', 0)
    if pa and covers([xform(p, mirror_v()) for p in pa], pb):
        return ('mirror_v', 0)
    return None


def apply_rule(rule, pc):
    kind, deg = rule
    if kind == 'rot':
        return [xform(p, rot(deg)) for p in pc]
    if kind == 'mirror_h':
        return [xform(p, mirror_h()) for p in pc]
    return [xform(p, mirror_v()) for p in pc]


def option_prims(opt):
    return [rel(p, 50.0, 50.0) for p in prims(opt.get('fig', ''))]


def check_geometric(i, q):
    pl = prims(q['fig'])
    pn = by_panel(pl)
    rule = find_rotation(pn[0], pn[1])
    if not rule:
        return None
    expected = apply_rule(rule, pn[2])
    hits = [j for j, o in enumerate(q['options']) if covers(expected, option_prims(o))]
    return rule, hits


def signature(i, q):
    """shape-only signature for the rows whose rule is not a transform"""
    pn = by_panel(prims(q['fig']))
    def sig(ps):
        polys = [len(p[1]) for p in ps if p[0] == 'P']
        dots = [p for p in ps if p[0] == 'C']
        fills = [p[2] for p in ps]
        size = max((max(abs(x) for x, _ in p[1]) for p in ps if p[0] in ('C', 'P', 'R')), default=0)
        return {'sides': max(polys) if polys else 0, 'circles': len(dots),
                'ring': sum(1 for p in dots if p[2] == 'none'), 'filled': sum(1 for p in dots if p[2] == 'fill'),
                'fills': fills, 'size': size}
    return sig(pn[0]), sig(pn[1]), sig(pn[2])


def main():
    path = sys.argv[1]
    qs = json.load(open(path, encoding='utf8'))
    fails = []
    for i, q in enumerate(qs):
        res = check_geometric(i, q)
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        if res is None:
            print('row %-2d rule not a transform; skipped' % i)
            continue
        rule, hits = res
        if hits != [key]:
            fails.append((i, rule, key, hits))
    print('transform rows checked, mismatches:', len(fails))
    for f in fails:
        print('  row', f[0], 'rule', f[1], 'key', f[2], 'matching options', f[3])


if __name__ == '__main__':
    main()
