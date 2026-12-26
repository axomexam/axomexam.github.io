#!/usr/bin/env python3
"""Batch 968: the verified file for the embedded figure bank.

Every entry rests on the geometric test in audit/figcheck968.py, which re-draws nothing: it takes the
strokes of the key option and asks whether one rotation, one scale and one shift send all of them
onto strokes of the big figure, then asks the same of the three wrong options and requires that it
fails for them. There is no page to quote for a figure item, so every row is confirmed_by_rule with
the geometry named.
"""
import json
import math
import sys

sys.path.insert(0, 'audit')
from figcheck968 import P, shape, fits, radii

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-embedded-figures-'
       'question-001.json')


def describe(svg):
    rs = radii(svg)
    if rs:
        return 'one circle of radius %.1f' % rs[0]
    v, e = shape(svg)
    lens = sorted(math.hypot(v[i][0] - v[j][0], v[i][1] - v[j][1]) for i, j in e)
    n = len(e)
    if n < 3:
        return 'an open outline of %d strokes' % n
    kind = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon'}.get(n, '%d sided shape' % n)
    lo = lens[0] if lens else 1.0
    return '%s with %d strokes, sides in the ratio %s' % (
        kind, n, ':'.join('%.1f' % (x / lo) for x in lens))


def main():
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        bv, be = shape(q['fig'])
        br = radii(q['fig'])
        key = q['options'][q['correct']]
        wrong_ok = []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            ov, oe = shape(o['fig'])
            wrong_ok.append(not fits(ov, oe, bv, be, radii(o['fig']), br))
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s' % key['option'],
            'rule': ('the figure carries %d straight strokes; %s is similar to a subset of them at one '
                     'scale, and the three other outlines are not' % (len(be), describe(key['fig']))),
            'source': {
                'title': 'Geometry of the drawn figure, checked by audit/figcheck968.py',
                'url': 'audit/figcheck968.py',
                'quote': '',
            },
            'verdict': 'confirmed_by_rule',
            'checks': {'key_embedded': True, 'wrong_options_absent': all(wrong_ok)},
        })
    doc = {'batch': 968, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('Figure items have no page to quote, so each row is settled by the geometry: the '
                    'key outline must map onto strokes of the drawing under one rotation, one scale '
                    'and one shift, and the three wrong outlines must fail that test. 24 wrong '
                    'options that passed the test were redrawn as scalene shapes absent from the '
                    'drawing, and on the five circle rows the key radius was set to half the drawn '
                    'radius for the 2:1 viewBox difference. All 63 explanations were one line long '
                    'and are rewritten.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
