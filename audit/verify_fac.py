#!/usr/bin/env python3
"""Check figure-analogy and odd-one-out rows against the figures themselves."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import figlib as F
import xml.etree.ElementTree as ET

P = 'data/exams/dhs-dme-medical/logical-reasoning/non-verbal-reasoning/figure-analogy-classification/question-001.json'
P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-analogy-classification/question-001.json'
qs = json.load(open(P, encoding='utf8'))


def sig(el):
    """Structure of one figure: shape, rotation, mirror, fill and dots."""
    g = el.find(F.NS + 'g')
    mirror = ''
    rot = None
    shapes = []
    for ch in g.iter():
        tr = ch.get('transform') or ''
        if 'scale(-1 1)' in tr:
            mirror = 'h'
        if 'scale(1 -1)' in tr:
            mirror = 'v'
        m = re.match(r'rotate\((-?[\d.]+)', tr)
        if m:
            rot = int(float(m.group(1))) % 360
        t = ch.tag.replace(F.NS, '')
        if t == 'polygon':
            shapes.append(('poly', re.sub(r'\s+', ' ', ch.get('points', '')).strip(),
                           'shaded' if ch.get('fill') not in (None, 'none') else 'outline'))
        elif t == 'circle':
            shapes.append(('dot', f"{ch.get('cx')},{ch.get('cy')}", 'dot'))
    return {'rot': rot, 'mirror': mirror, 'shapes': tuple(shapes)}


def shapes_only(s):
    return tuple((t, a) for t, a, _ in s['shapes'])


def op_between(a, b):
    """The single change that turns figure a into figure b, or None."""
    if len(b['shapes']) == len(a['shapes']) + 1 and b['shapes'][:-1] == a['shapes']:
        return ('dot', b['shapes'][-1])
    if shapes_only(a) != shapes_only(b):
        return None
    if a['mirror'] != b['mirror'] and a['rot'] == b['rot']:
        return ('mirror', b['mirror'])
    if a['mirror'] == b['mirror'] and a['rot'] != b['rot']:
        return ('rotate', (b['rot'] - a['rot']) % 360)
    fa = [f for t, _, f in a['shapes']]
    fb = [f for t, _, f in b['shapes']]
    if fa != fb and a['rot'] == b['rot'] and a['mirror'] == b['mirror']:
        return ('fill', fb)
    return None


def apply(s, op):
    kind, val = op
    s = {'rot': s['rot'], 'mirror': s['mirror'], 'shapes': list(s['shapes'])}
    if kind == 'rotate':
        s['rot'] = (s['rot'] + val) % 360
    elif kind == 'mirror':
        s['mirror'] = val
    elif kind == 'fill':
        s['shapes'] = [(t, a, val[i]) for i, (t, a, _) in enumerate(s['shapes'])]
    elif kind == 'dot':
        s['shapes'] = s['shapes'] + [val]
    s['shapes'] = tuple(s['shapes'])
    return s


stat = {'analogy': 0, 'odd': 0}
bad = []
for i, q in enumerate(qs):
    if not q.get('fig'):
        stat['odd'] += 1
        continue
    ss = F.svgs(q['fig'])
    A, B, C = (sig(s) for s in ss)
    op = op_between(A, B)
    if op is None:
        bad.append((i, 'no single op', A, B))
        continue
    want = apply(C, op)
    opts = [sig(F.svgs(o['fig'])[0]) for o in q['options']]
    m = [j for j, o in enumerate(opts) if o == want]
    stat['analogy'] += 1
    if not (len(m) == 1 and m[0] == q['correct']):
        bad.append((i, op, len(m), m, q['correct']))
print(stat, 'bad', len(bad))
for b in bad[:12]:
    print('  ', b[0], b[1:3])
