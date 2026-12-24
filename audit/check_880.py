#!/usr/bin/env python3
"""Recompute every key of the assam-police-combo cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views

P = 'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'


def optval(o):
    if o.get('en'):
        m = re.search(r'(\d+|\b[A-F]\b|\b(?:Red|Green|Blue|Yellow|Orange|Purple)\b)', o['en'])
        return m.group(1) if m else o['en']
    m = re.search(r'>([^<>]+)</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else ''


def side(stem):
    m = re.search(r'cut into (\d+) × \d+ × \d+', stem)
    if m:
        return int(m.group(1))
    m = re.search(r'side (\d+) cm', stem) or re.search(r'A (\d+) cm cube', stem)
    return int(m.group(1)) if m else None


def painted(stem):
    n = side(stem)
    if n is None:
        return None
    inner = max(n - 2, 0)
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    if 'How many small cubes are formed' in stem:
        return n ** 3
    words = {'three faces': 3, 'two faces': 2, 'one face': 1, 'no face': 0}
    for w, k in words.items():
        if w in stem:
            return by[k]
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    if not m:
        return None
    mode, k = m.group(1), int(m.group(2))
    if mode == 'exactly':
        return by[k]
    if mode == 'at least':
        return sum(by[j] for j in range(k, 4))
    return sum(by[j] for j in range(0, k + 1))


def colour(stem):
    n = side(stem)
    inner = max(n - 2, 0)
    if 'all three colours' in stem:
        return 8
    if 'exactly two colours' in stem:
        return 12 * inner
    if 'only one colour' in stem:
        return 6 * inner ** 2
    return None


def dice(svg, target, opts):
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
        elif 'cut into' in s or 'painted' in s:
            fam, got = 'painted', painted(s)
        elif 'positions of the same dice' in s or 'positions of the same dice' in s:
            fam = 'dice'
            t = (re.search(r'opposite to the face showing (\S+?)\?', s)
                 or re.search(r'opposite to (\S+?)\?', s))
            got = dice(q['fig'], t.group(1), [optval(o) for o in q['options']]) if t else None
        elif 'How many faces does a cube have' in s:
            fam, got = 'solid', 6
        elif 'How many edges does a cube have' in s:
            fam, got = 'solid', 12
        elif 'How many vertices' in s:
            fam, got = 'solid', 8
        elif 'faces does a cuboid have' in s:
            fam, got = 'solid', 6
        elif 'faces of a cuboid are rectangles' in s:
            fam, got = 'solid', 6
        elif 'unit cubes are needed to build' in s:
            fam, got = 'solid', int(re.search(r'(\d+) x \d+ x \d+', s).group(1)) ** 3
        elif 'opposite faces always add up' in s:
            fam, got = 'solid', 7
        elif 'which number is at the bottom' in s:
            fam, got = 'solid', 7 - int(re.search(r'If (\d) is on top', s).group(1))
        elif 'net of a cube' in s:
            fam = 'net'
            t = re.search(r'opposite to (\S+?)\?', s)
            pairs = net_pairs_any(q['fig'])
            if pairs and t:
                got = {k.lower(): v.lower() for k, v in pairs.items()}.get(t.group(1).lower())
        tally.setdefault(fam, [0, 0])
        tally[fam][0] += 1
        if got is not None and str(got).lower() == str(key).lower():
            tally[fam][1] += 1
        elif got is not None:
            bad.append((i, fam, key, got, s[:70]))
        else:
            bad.append((i, fam, key, None, s[:70]))
    for fam, (n, ok) in sorted(tally.items()):
        print(f'{fam:<8} {n:4d} rows, {ok:4d} agree')
    print('rows needing a look:', len(bad))
    for b in bad[:15]:
        print('  ', b)


if __name__ == '__main__':
    main()
