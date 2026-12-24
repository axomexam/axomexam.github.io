#!/usr/bin/env python3
"""Recompute every key of the adre-grade-4 cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from diceviews import views

P = 'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'


def optval(o):
    m = re.search(r'>([^<>]{1,8})</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else ''


def drawn_cubes(fig):
    """Every cube in these figures is drawn with a left face; stacked cubes lose only their top face."""
    return len(re.findall(r'fill="#cbd5e1"', fig))


def expected(q):
    s = q['q']['en']
    if 'sum of the three numbers' in s:
        which = 0 if 'first position' in s else 1
        return str(sum(int(f['label'] or f['colour'] or str(f['pips'])) for f in views(q['fig'])[which]))
    if 'does not appear in either position' in s:
        shown = {str(f['label'] or f['colour'] or f['pips']) for v in views(q['fig']) for f in v}
        left = [x for x in '123456' if x not in shown]
        return left[0] if len(left) == 1 else None
    if 'shown together with' in s:
        t = re.search(r'together with (\d+) in the', s).group(1)
        which = 0 if 'first position' in s else 1
        opts = [optval(o) for o in q['options']]
        faces_here = {str(f['label'] or f['colour'] or f['pips']) for f in views(q['fig'])[which]}
        left = [x for x in opts if x in faces_here and x != t]
        return left[0] if len(left) == 1 else None
    if 'positions of the same dice' in s:
        faces = [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]
        t = re.search(r'having (\d+)', s).group(1)
        seen = set()
        for v in faces:
            if t in v:
                seen |= {x for x in v if x != t}
        left = [x for x in '123456' if x != t and x not in seen]
        return left[0] if len(left) == 1 else None
    if 'unfolded net' in s:
        pairs = net_pairs(q['fig'])
        t = int(re.search(r'having (\d+)', s).group(1))
        return str(pairs[t]) if pairs else None
    if 'standard dice add up to 7' in s:
        n = int(re.search(r'shows (\d+)', s).group(1))
        return str(7 - n)
    if 'How many more unit cubes' in s:
        return str(27 - drawn_cubes(q['fig']))
    if 'How many small cubes are there in the figure' in s:
        return str(drawn_cubes(q['fig']))
    if 'painted' in s:
        n = int(re.search(r'cut into (\d+) x', s).group(1))
        inner = n - 2
        if 'exactly two faces' in s:
            return str(12 * inner)
        if 'exactly three faces' in s or 'three faces' in s:
            return '8'
        if 'exactly one face' in s or 'one face painted' in s:
            return str(6 * inner ** 2)
        if 'no face' in s:
            return str(inner ** 3)
        return None
    if 'required to form a solid cube of edge' in s:
        n = int(re.search(r'solid cube of edge (\d+) cm', s).group(1))
        return str(n ** 3)
    if 'cut into small cubes of edge' in s:
        n = int(re.search(r'edge (\d+) cm is cut', s).group(1))
        return str(n ** 3)
    return None


def main():
    d = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(d):
        want = expected(q)
        got = optval(q['options'][q['correct']])
        if want is None:
            bad.append((i, 'not understood', q['q']['en'][:70]))
        elif str(want) != str(got):
            bad.append((i, 'key ' + got, 'recomputed ' + str(want), q['q']['en'][:70]))
    print(f'{len(d) - len(bad)} of {len(d)} keys agree with the recomputation')
    for b in bad:
        print('  ', b)


if __name__ == '__main__':
    main()
