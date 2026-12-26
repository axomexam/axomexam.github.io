#!/usr/bin/env python3
"""Batch 969: check every figure analogy key against its own rule and drawing.

The rule of a row is read from the explanation, which the owner wrote for each item, and then the
drawing is asked whether it agrees. Families handled: a turn of the strokes, a mirror of the dot in one
axis, one more or one fewer side, reversed shading, a larger copy, a dot added or moved out, one more
line, an inner copy of the same shape, and a shaded half turned a quarter. An option matches a row only
when it satisfies that row's rule from the stem figure, and exactly one option may match.
"""
import json
import math
import re
import sys

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-analogy/'
     'question-001.json')
LINE = re.compile(r'x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"')
CIRC = re.compile(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"([^/>]*)')
POLY = re.compile(r'<polygon points="([^"]+)"([^/>]*)')
PATH = re.compile(r'<path d="M ([\d.]+) ([\d.]+) A [\d.]+ [\d.]+ 0 0 1 ([\d.]+) ([\d.]+) Z"')
DOT_R = 6.0
TOL = 0.4


def filled(attrs):
    return '#475569' in attrs


def elements(svg):
    out = []
    for m in POLY.finditer(svg):
        pts = [tuple(float(v) for v in pair.split(',')) for pair in m.group(1).split()]
        out.append(('poly', pts, filled(m.group(2))))
    for m in CIRC.finditer(svg):
        out.append(('circle', (float(m.group(1)), float(m.group(2)), float(m.group(3))),
                    filled(m.group(4))))
    for m in LINE.finditer(svg):
        out.append(('line', ((float(m.group(1)), float(m.group(2))),
                             (float(m.group(3)), float(m.group(4)))), False))
    for m in PATH.finditer(svg):
        a = (float(m.group(1)), float(m.group(2)))
        b = (float(m.group(3)), float(m.group(4)))
        out.append(('half', (a, b), True))
    return out


def centre(el):
    kind, val, _ = el
    if kind == 'poly':
        return (sum(p[0] for p in val) / len(val), sum(p[1] for p in val) / len(val))
    if kind == 'circle':
        return val[0], val[1]
    if kind == 'half':
        return ((val[0][0] + val[1][0]) / 2, (val[0][1] + val[1][1]) / 2)
    return ((val[0][0] + val[1][0]) / 2, (val[0][1] + val[1][1]) / 2)


def size(kind, val):
    if kind == 'poly':
        xs = [p[0] for p in val]
        ys = [p[1] for p in val]
        return math.hypot(max(xs) - min(xs), max(ys) - min(ys))
    if kind == 'circle':
        return val[2]
    return 0.0


def figure(els):
    dots = [e for e in els if e[0] == 'circle' and e[1][2] < DOT_R]
    shapes = [e for e in els if e[0] in ('poly', 'circle') and e not in dots]
    shapes.sort(key=lambda e: -size(e[0], e[1]))
    halves = [e[1] for e in els if e[0] == 'half']
    return {'dots': [e[1] for e in dots], 'shapes': shapes,
            'lines': [e[1] for e in els if e[0] == 'line'], 'halves': halves}


def kind_of(fig):
    return fig['shapes'][0][0] if fig['shapes'] else None


def sides_of(fig):
    s = fig['shapes'][0]
    return len(s[1]) if s[0] == 'poly' else 0


def size_of(fig):
    return size(fig['shapes'][0][0], fig['shapes'][0][1]) if fig['shapes'] else 0.0


def inside(dot, shape):
    kind, val, _ = shape
    if kind == 'circle':
        return math.hypot(dot[0] - val[0], dot[1] - val[1]) <= val[2] * 1.02
    x, y = dot
    n, hit = len(val), False
    for i in range(n):
        x1, y1 = val[i]
        x2, y2 = val[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def dot_uv(dot, fig):
    kind, val, _ = fig['shapes'][0]
    if kind == 'poly':
        xs = [p[0] for p in val]
        ys = [p[1] for p in val]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        half = max(max(xs) - min(xs), max(ys) - min(ys)) / 2
    else:
        cx, cy, half = val
    u, v = (dot[0] - cx) / half, (dot[1] - cy) / half
    return u, v, not inside(dot, fig['shapes'][0])


def angles(fig):
    return sorted(round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360)
                  for a, b in fig['lines'])


def turn(a, deg):
    return sorted((x + deg) % 360 for x in a)


def split_picture(svg):
    els = [e for e in elements(svg)
           if not (e[0] == 'poly' and len(e[1]) == 4 and max(p[0] for p in e[1]) > 300)]
    quads = {'A': [], 'B': [], 'C': []}
    for e in els:
        x, y = centre(e)
        if y < 125:
            quads['A' if x < 160 else 'B'].append(e)
        elif x < 160:
            quads['C'].append(e)
    return {k: figure(v) for k, v in quads.items()}


def rule_family(text):
    t = text.lower()
    if 'shaded half' in t:
        return ('half', 90)
    if 'rotates 90° clockwise' in t:
        return ('turn', 90)
    if 'rotates 90° anticlockwise' in t:
        return ('turn', -90)
    if 'rotates 180' in t:
        return ('turn', 180)
    if 'mirror position' in t:
        return ('mirror', 'u')
    if 'water-image' in t:
        return ('mirror', 'v')
    if 'sides increases by one' in t:
        return ('sides', 1)
    if 'sides decreases by one' in t:
        return ('sides', -1)
    if 'shading' in t:
        return ('shade', 0)
    if 'becomes larger' in t:
        return ('bigger', 0)
    if 'a dot is added' in t:
        return ('adddot', 0)
    if 'inside the figure to the outside' in t:
        return ('dotout', 0)
    if 'number of lines increases' in t:
        return ('lines', 1)
    if 'number of spokes increases' in t:
        return ('spokes', 1)
    if 'inner figure' in t:
        return ('inner', 0)
    if 'shaded half' in t:
        return ('half', 90)
    return None


def ok_rule(fam, pic, opt):
    kind, arg = fam
    a, b, c = pic['A'], pic['B'], pic['C']
    if kind == 'turn':
        return turn(angles(c), arg) == angles(opt) and len(angles(c)) == len(angles(opt))
    if kind == 'mirror':
        if not a['dots'] or not b['dots'] or len(c['dots']) != len(opt['dots']):
            return False
        ua, va, _ = dot_uv(a['dots'][0][:2], a)
        ub, vb, _ = dot_uv(b['dots'][0][:2], b)
        want = (-ub, vb) if arg == 'u' else (ub, -vb)
        got = dot_uv(opt['dots'][0][:2], opt)
        # the mirror is read from A to B, so the sign to flip is the one that moved
        flip_u = abs(ua + ub) < abs(ua - ub)
        uc, vc, _ = dot_uv(c['dots'][0][:2], c)
        pu, pv = (-uc if flip_u else uc), (uc if False else vc)
        if arg == 'u' and not flip_u:
            pu, pv = uc, vc
        if arg == 'u':
            pu = -uc
        else:
            pv = -vc
        return abs(pu - got[0]) <= TOL and abs(pv - got[1]) <= TOL and got[2] == dot_uv(c['dots'][0][:2], c)[2]
    if kind == 'sides':
        return (sides_of(b) - sides_of(a) == sides_of(opt) - sides_of(c)
                and kind_of(opt) == kind_of(c))
    if kind == 'shade':
        fa = a['shapes'][0][2] if a['shapes'] else False
        fb = b['shapes'][0][2] if b['shapes'] else False
        fc = c['shapes'][0][2] if c['shapes'] else False
        fo = opt['shapes'][0][2] if opt['shapes'] else False
        return (fa != fb) and (fc != fo) and kind_of(opt) == kind_of(c)
    if kind == 'bigger':
        if kind_of(opt) != kind_of(c) or sides_of(opt) != sides_of(c):
            return False
        ra = size_of(b) / size_of(a) if size_of(a) else 0
        rc = size_of(opt) / size_of(c) if size_of(c) else 0
        return ra > 1.2 and rc > 1.2
    if kind == 'adddot':
        return (len(c['dots']) == len(a['dots']) and len(opt['dots']) == len(b['dots'])
                and kind_of(opt) == kind_of(c) and sides_of(opt) == sides_of(c))
    if kind == 'spokes':
        return len(opt['lines']) - len(c['lines']) == arg and not c['shapes']
    if kind == 'dotout':
        if not c['dots'] or not opt['dots']:
            return False
        return (dot_uv(c['dots'][0][:2], c)[2] is False
                and dot_uv(opt['dots'][0][:2], opt)[2] is True
                and kind_of(opt) == kind_of(c) and sides_of(opt) == sides_of(c))
    if kind == 'lines':
        if len(opt['lines']) - len(c['lines']) != len(b['lines']) - len(a['lines']):
            return False
        want = angles(c)
        for a_ in sorted(angles(opt)):
            rest = list(want)
            if a_ in rest:
                rest.remove(a_)
        keep = list(angles(opt))
        for x in angles(c):
            if x in keep:
                keep.remove(x)
        return len(keep) == len(opt['lines']) - len(c['lines'])
    if kind == 'inner':
        return len(opt['shapes']) == len(b['shapes']) and len(c['shapes']) == len(a['shapes']) \
            and kind_of(opt) == kind_of(c)
    if kind == 'half':
        if not c['halves'] or not opt['halves']:
            return False
        va = (a['halves'][0][1][0] - a['halves'][0][0][0], a['halves'][0][1][1] - a['halves'][0][0][1])
        vb = (b['halves'][0][1][0] - b['halves'][0][0][0], b['halves'][0][1][1] - b['halves'][0][0][1])
        vc = (c['halves'][0][1][0] - c['halves'][0][0][0], c['halves'][0][1][1] - c['halves'][0][0][1])
        vo = (opt['halves'][0][1][0] - opt['halves'][0][0][0], opt['halves'][0][1][1] - opt['halves'][0][0][1])
        def ang(v):
            return round(math.degrees(math.atan2(v[1], v[0])) % 360)
        delta = (ang(vb) - ang(va)) % 360
        return (ang(vc) + delta) % 360 == ang(vo)
    return False


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, unknown = [], [], []
    for i, q in enumerate(qs):
        fam = rule_family(q['explanation']['en'])
        if fam is None:
            fam = {k: tuple(v) for k, v in json.load(
                open('audit/analogy969-rules.json', encoding='utf8')).items()}.get(str(i))
        if fam is None:
            unknown.append((i, q['explanation']['en'][:50]))
            continue
        pic = split_picture(q['fig'])
        hits = [j for j, o in enumerate(q['options'])
                if ok_rule(fam, pic, figure(elements(o['fig'])))]
        if q['correct'] not in hits:
            bad.append((i, fam, q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, fam, q['correct'], hits))
    print('questions        :', len(qs))
    print('rule not read    :', len(unknown), unknown[:5])
    print('key not matched  :', len(bad))
    for r in bad:
        print('   row %2d family %-14s key %d hits %s' % (r[0], str(r[1]), r[2], r[3]))
    print('more than one    :', len(multi))
    for r in multi:
        print('   row %2d family %-14s key %d hits %s' % (r[0], str(r[1]), r[2], r[3]))
    print('RESULT:', 'PASS' if not bad and not multi and not unknown else 'FAIL')


if __name__ == '__main__':
    main()
