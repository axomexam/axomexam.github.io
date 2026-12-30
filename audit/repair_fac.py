#!/usr/bin/env python3
"""Odd-one-out rows where shading and rotation each single out a different option.

Three of the four figures are the same outline shape, but one of them is shaded and another is
turned, so "outline" and "not turned" also split the set 3-1 and the row has three defensible
answers. The repair keeps every shape and only levels the distractors: all four become outline and
the three copies of the majority shape take different turns, so the shape is the only property
that three of them share.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figlib as F
import render
from verify_fac import sig

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-analogy-classification/question-001.json'


def features(sigs):
    out = {}
    for name, f in [('rot', lambda s: s['rot']), ('mirror', lambda s: s['mirror']),
                    ('fill', lambda s: tuple(x[2] for x in s['shapes'])),
                    ('ndots', lambda s: sum(1 for x in s['shapes'] if x[0] == 'dot')),
                    ('shape', lambda s: tuple(a for t, a, _ in s['shapes'] if t == 'poly'))]:
        vals = [f(s) for s in sigs]
        c = collections.Counter(vals)
        if len(c) == 2 and max(c.values()) == 3:
            out[name] = [j for j, v in enumerate(vals) if c[v] == 1][0]
    return out


def set_angle(fig, angle):
    return re.sub(r'rotate\(-?[\d.]+', f'rotate({angle}', fig)


def set_outline(fig):
    return re.sub(r'(<polygon [^>]*?)fill="#[0-9a-fA-F]{6}"', r'\1fill="none"', fig)


qs = json.load(open(P, encoding='utf8'))
changed = []
for i, q in enumerate(qs):
    if q.get('fig') != '' or not all(F.svgs(o['fig']) for o in q['options']):
        continue
    sigs = [sig(F.svgs(o['fig'])[0]) for o in q['options']]
    feats = features(sigs)
    if len({v for v in feats.values()}) <= 1:
        continue
    shapes = [tuple(a for t, a, _ in s['shapes'] if t == 'poly') for s in sigs]
    major = collections.Counter(shapes).most_common(1)[0][0]
    same = [j for j, s in enumerate(shapes) if s == major]
    for k, j in enumerate(same):
        q['options'][j]['fig'] = set_outline(set_angle(q['options'][j]['fig'], [0, 90, 180][k]))
    q['options'][q['correct']]['fig'] = set_outline(q['options'][q['correct']]['fig'])
    changed.append(i)

render.save(P, qs)
print('rows levelled:', changed)

qs = json.load(open(P, encoding='utf8'))
bad = []
for i, q in enumerate(qs):
    if q.get('fig') != '' or not all(F.svgs(o['fig']) for o in q['options']):
        continue
    sigs = [sig(F.svgs(o['fig'])[0]) for o in q['options']]
    feats = features(sigs)
    odds = {v for v in feats.values()}
    if odds != {q['correct']}:
        bad.append((i, feats, q['correct']))
print('odd rows still ambiguous or wrong:', len(bad))
for b in bad[:8]:
    print('  ', b)
