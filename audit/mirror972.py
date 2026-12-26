#!/usr/bin/env python3
"""Batch 972: check the mirror and water image keys from the drawing transforms.

Every option holds the same figure wrapped in a transform. A mirror image is a left-right reversal, so
its matrix must be (-1, 0, 0, 1) and nothing else; a water image is a top-bottom reversal, so its matrix
must be (1, 0, 0, -1). Rotations, a plain copy, and any flip combined with a turn are the wrong answers.
The checker composes the transforms of an option, compares the result with the row's rule, and demands
that exactly one option matches.
"""
import json
import math
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/mirror-water-image/'
     'question-001.json')
TR = re.compile(r'transform="([^"]*)"')
NUM = re.compile(r'-?\d+\.?\d*')
MIRROR = (-1.0, 0.0, 0.0, 1.0)
WATER = (1.0, 0.0, 0.0, -1.0)


def mul(a, b):
    """The standard product of two 2 by 2 linear parts, outer transform first."""
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1],
            a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3])


def matrix(svg):
    """The linear part of every transform in the drawing, composed in order."""
    m = (1.0, 0.0, 0.0, 1.0)
    for spec in TR.findall(svg):
        for name, args in re.findall(r'(translate|scale|rotate|matrix)\(([^)]*)\)', spec):
            v = [float(x) for x in NUM.findall(args)]
            if name == 'translate':
                continue
            if name == 'scale':
                sx = v[0]
                sy = v[1] if len(v) > 1 else v[0]
                m = mul(m, (sx, 0.0, 0.0, sy))
            elif name == 'rotate':
                a = math.radians(v[0])
                m = mul(m, (round(math.cos(a), 6), round(math.sin(a), 6),
                            round(-math.sin(a), 6), round(math.cos(a), 6)))
            elif name == 'matrix' and len(v) == 6:
                m = mul(m, (v[0], v[1], v[2], v[3]))
    return tuple(round(x, 6) for x in m)


def want(explanation):
    t = explanation.lower()
    if 'water image' in t:
        return WATER, 'water'
    if 'mirror image' in t:
        return MIRROR, 'mirror'
    return None, None


RULES = {}


def main():
    qs = json.load(open(P, encoding='utf8'))
    try:
        RULES.update(json.load(open('audit/mirror972-rules.json', encoding='utf8')))
    except FileNotFoundError:
        pass
    bad, multi, unknown = [], [], []
    for i, q in enumerate(qs):
        kind = RULES.get(str(i)) or want(q['explanation']['en'])[1]
        target = WATER if kind == 'water' else (MIRROR if kind == 'mirror' else None)
        if target is None:
            unknown.append(i)
            continue
        base = matrix(q['fig'])
        target = mul(target, base)
        target = tuple(round(x, 6) for x in target)
        mats = [matrix(o['fig']) for o in q['options']]
        hits = [j for j, m in enumerate(mats) if m == target]
        if q['correct'] not in hits:
            bad.append((i, kind, q['options'][q['correct']]['option'], mats[q['correct']], hits))
        elif len(hits) > 1:
            multi.append((i, kind, q['correct'], hits, [q['options'][j]['option'] for j in hits]))
    print('questions        :', len(qs))
    print('rule not read    :', unknown)
    print('key not the flip :', len(bad), [(r[0], r[1], r[2], r[3]) for r in bad])
    print('more than one    :', len(multi), [(r[0], r[4]) for r in multi])
    print('RESULT:', 'PASS' if not bad and not multi and not unknown else 'FAIL')


if __name__ == '__main__':
    main()
