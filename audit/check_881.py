#!/usr/bin/env python3
"""Recompute every key of the adre-grade-3 cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from diceviews import views

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'


def optval(o):
    return o.get('en') or ''


def expected(q):
    s = q['q']['en']
    if 'positions of the same dice' in s:
        faces = [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]
        t = re.search(r'showing (\S+?)\?', s).group(1)
        seen = set()
        for v in faces:
            if t in v:
                seen |= {x for x in v if x != t}
        left = [x for x in '123456' if x != t and x not in seen]
        return left[0] if len(left) == 1 else None
    m = re.search(r'(\d+) x (\d+) x (\d+)', s)
    if 'pairs of opposite faces' in s:
        return '3'
    if 'faces of a cube meet at each vertex' in s or 'edges meet at each vertex' in s:
        return '3'
    if re.search(r'faces does a (cube|solid cuboid|cuboid) have', s):
        return '6'
    if re.search(r'edges does a (cube|cuboid) have', s):
        return '12'
    if re.search(r'vertices( \(corners\))? does a (cube|cuboid) have', s):
        return '8'
    if 'different lengths of edge' in s:
        return '3'
    if 'faces of a cuboid are rectangles' in s:
        return '6'
    if 'opposite faces always add up' in s:
        return '7'
    if 'cannot be opposite' in s:
        shown = re.findall(r'\d', re.search(r'shows ([\d, and]+) together', s).group(1))
        t = re.search(r'cannot be opposite (\d)', s).group(1)
        opts = [optval(o) for o in q['options']]
        left = [x for x in opts if x in shown and x != t]
        return left[0] if len(left) == 1 else None
    if 'shown together are' in s:
        return 'They cannot be opposite faces'
    if 'corner cubes does' in s:
        return '8'
    if 'painted faces does a corner cube' in s:
        return '3'
    if 'centre of an edge' in s:
        return '2'
    if 'centre of a face' in s:
        return '1'
    if 'innermost cube' in s:
        return '0'
    if 'dice is cut from a solid cube' in s:
        return '6'
    if 'at least one painted face' in s:
        n = int(re.search(r'A (\d+) cm cube', s).group(1))
        return str(n ** 3 - (n - 2) ** 3)
    if re.search(r'(three faces|exactly two faces|exactly one face|no face) painted', s):
        n = int(re.search(r'A (\d+) cm cube', s).group(1))
        inner = n - 2
        if 'three faces' in s:
            return '8'
        if 'two faces' in s:
            return str(12 * inner)
        if 'one face' in s:
            return str(6 * inner ** 2)
        return str(inner ** 3)
    if 'small cubes are formed' in s:
        n = int(re.search(r'side (\d+) cm', s).group(1))
        return str(n ** 3)
    if 'sum of the numbers on the top face' in s:
        return '7'
    if 'on top' in s or 'shows on top' in s or 'appears' in s or 'is rolled' in s:
        n = int(re.search(r'(?:If |shows |and |rolled and )(\d)', s).group(1))
        return str(7 - n)
    if m:
        a, b, c = (int(x) for x in m.groups())
        return str(a * b * c)
    return None


def main():
    d = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(d):
        want = expected(q)
        got = optval(q['options'][q['correct']])
        if want is None:
            bad.append((i, 'not understood', q['q']['en'][:60]))
        elif str(want).lower() != str(got).lower():
            bad.append((i, got, want, q['q']['en'][:60]))
    print(f'{len(d) - len(bad)} of {len(d)} keys agree with the recomputation')
    for b in bad:
        print('  ', b)


if __name__ == '__main__':
    main()
