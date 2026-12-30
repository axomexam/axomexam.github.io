#!/usr/bin/env python3
"""Fit the rule of each alphabet series and compare the next term with the stored key."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/alphabet-series/question-001.json'
qs = json.load(open(P, encoding='utf8'))
AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def idx(c):
    return AZ.index(c) + 1


def preds_letter(v):
    """Return the next value under every rule that fits the series."""
    d = [(b - a) % 26 for a, b in zip(v, v[1:])]
    out = {}
    if len(set(d)) == 1:
        out['constant step'] = (v[-1] + d[0] - 1) % 26 + 1
    if len(d) >= 2:
        dd = [(b - a) % 26 for a, b in zip(d, d[1:])]
        if len(set(dd)) == 1:
            out['step grows by a fixed amount'] = (v[-1] + (d[-1] + dd[0])) % 26 or 26
    if len(d) >= 3 and all(d[i] == d[i % 2] for i in range(len(d))):
        out['two alternating steps'] = (v[-1] + d[len(d) % 2]) % 26 or 26
    return out


def preds_number(v):
    d = [b - a for a, b in zip(v, v[1:])]
    out = {}
    if len(set(d)) == 1:
        out['constant step'] = v[-1] + d[0]
    if len(d) >= 2:
        dd = [b - a for a, b in zip(d, d[1:])]
        if len(set(dd)) == 1:
            out['step grows by a fixed amount'] = v[-1] + d[-1] + dd[0]
    return out


rows = []
for i, q in enumerate(qs):
    en = q['q']['en']
    key = q['options'][q['correct']]['en'].strip()
    m = re.fullmatch(r'Which letter is midway between ([A-Z]) and ([A-Z]) in the alphabet\?', en)
    if m:
        a, b = idx(m.group(1)), idx(m.group(2))
        mid = (a + b) / 2
        want = AZ[int(mid) - 1] if mid == int(mid) else None
        rows.append((i, {'midway': want}, key))
        continue
    m = re.fullmatch(r'Complete the series: (.+), \?', en)
    terms = [t.strip() for t in m.group(1).split(',')]
    letters = [idx(t[0]) for t in terms]
    lp = preds_letter(letters)
    want = set()
    for name, val in lp.items():
        if len(terms[0]) > 1:
            nums = [int(t[1:]) for t in terms]
            for nname, nval in preds_number(nums).items():
                want.add(AZ[val - 1] + str(nval))
        else:
            want.add(AZ[val - 1])
    rows.append((i, lp, key, want))

bad, amb, none = [], [], []
for r in rows:
    i = r[0]
    if 'midway' in r[1]:
        key, got = r[2], {r[1]['midway']}
    else:
        key, got = r[2], r[3]
    if not got:
        none.append(i)
    elif len(got) > 1:
        amb.append((i, sorted(got), key))
    elif key not in got:
        bad.append((i, sorted(got), key))

print('rows', len(rows), 'wrong', len(bad), 'ambiguous', len(amb), 'no rule', len(none))
for b in bad[:10]:
    print('  BAD', b)
for b in amb[:10]:
    print('  AMB', b)
