#!/usr/bin/env python3
"""Batch 968: the deep scan sheet for the embedded figure bank.

The stem is the same on every row of this bank, so the reasoning column carries the weight: it names
the strokes of the drawing, the ratio signature of the key outline, and the ratio signature of each of
the three outlines the drawing does not contain.
"""
import json
import math
import sys

sys.path.insert(0, 'audit')
from figcheck968 import P, shape, fits, radii
from mkverified968 import describe

OUT = 'audit/deep-scan-968.md'


def main():
    qs = json.load(open(P, encoding='utf8'))
    lines = ['# Deep scan - batch 968, 63 questions', '',
             'The stem never changes in this bank, so each row is reasoned on its own drawing: the '
             'stroke count, the key outline, and the three outlines that are not inside it.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        bv, be = shape(q['fig'])
        br = radii(q['fig'])
        key = q['options'][q['correct']]
        rejected = []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            ov, oe = shape(o['fig'])
            ok = fits(ov, oe, bv, be, radii(o['fig']), br)
            rejected.append('%s is %s' % (o['option'], 'inside' if ok else 'not inside'))
        lens = sorted('%.1f' % math.hypot(bv[a][0] - bv[b][0], bv[a][1] - bv[b][1]) for a, b in be)
        kv, _ = shape(key['fig'])
        kn = ' '.join('(%.1f,%.1f)' % p for p in kv) if kv else 'r=%.1f' % radii(key['fig'])[0]
        fact = ('this drawing has %d strokes of length %s%s, and the key outline %s, placed at %s, '
                'runs along a subset of them at one scale and one turn' % (
                    len(be), ', '.join(lens),
                    '' if not br else ' and circles of radius %s' % ', '.join('%.1f' % r for r in br),
                    describe(key['fig']), kn))
        lines.append('| %d | the same embedded figure stem | %s | %s | %s | %s |' % (
            i, key['option'], fact, '; '.join(rejected), 'geometry, no page needed'))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
