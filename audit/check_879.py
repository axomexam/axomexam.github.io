#!/usr/bin/env python3
"""Recompute every key of the assam-police cubes-dice bank from the drawing or the stem."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views

P = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'


def optval(o):
    m = re.search(r'>([^<>]+)</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else o.get('option')


def painted(stem):
    n = int(re.search(r'cut into (\d+) × \d+ × \d+', stem).group(1))
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    if not m:
        return None
    mode, k = m.group(1), int(m.group(2))
    inner = max(n - 2, 0)
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    if mode == 'exactly':
        return by[k]
    if mode == 'at least':
        return sum(by[j] for j in range(k, 4))
    return sum(by[j] for j in range(0, k + 1))


def colour(stem):
    n = int(re.search(r'cut into (\d+) × \d+ × \d+', stem).group(1))
    inner = max(n - 2, 0)
    if 'all three colours' in stem:
        return 8
    if 'exactly two colours' in stem:
        return 12 * inner
    if 'only one colour' in stem:
        return 6 * inner ** 2
    return None


def dice(svg, target, opts):
    """The opposite face is the one option that never appears next to the target in any view."""
    vs = views(svg)
    seen = {}
    for v in vs:
        faces = [f['label'] or f['colour'] or str(f['pips']) for f in v]
        for f in faces:
            seen.setdefault(f, set()).update(x for x in faces if x != f)
    left = [x for x in opts if x != target and x not in seen.get(target, set())]
    return left[0] if len(left) == 1 else None


def main():
    d = json.load(open(P, encoding='utf8'))
    tally, bad = {}, []
    for i, q in enumerate(d):
        s = q['q']['en']
        key = optval(q['options'][q['correct']])
        got, fam = None, 'other'
        if 'pair of opposite' in s:
            fam, got = 'colour', colour(s)
        elif 'painted' in s and 'cut into' in s:
            fam, got = 'painted', painted(s)
        elif 'positions of the same dice' in s:
            fam = 'dice'
            t = re.search(r'opposite to (\S+?)\?', s)
            got = dice(q['fig'], t.group(1), [optval(o) for o in q['options']]) if t else None
        elif 'net of a cube' in s:
            fam = 'net'
            t = re.search(r'opposite to (\S+?)\?', s)
            pairs = net_pairs_any(q['fig'])
            if pairs and t:
                low = {k.lower(): v for k, v in pairs.items()}
                got = low.get(t.group(1).lower())
        tally.setdefault(fam, [0, 0])
        tally[fam][0] += 1
        if got is not None and str(got) == str(key):
            tally[fam][1] += 1
        elif got is not None:
            bad.append((i, fam, key, got, s[:70]))
    for fam, (n, ok) in sorted(tally.items()):
        print(f'{fam:<8} {n:4d} rows, {ok:4d} agree with the recomputation')
    print('disagreements:', len(bad))
    for b in bad[:20]:
        print('  ', b)


if __name__ == '__main__':
    main()
