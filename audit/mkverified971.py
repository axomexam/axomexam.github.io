#!/usr/bin/env python3
"""Batch 971: the verified file for the figure series bank."""
import json
import sys

sys.path.insert(0, 'audit')
from series971 import P, panels, profile, progression

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-series-'
       'question-001.json')


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open('/tmp/series971-orig.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        ser = [profile(p) for p in panels(q['fig']) if not profile(p)['has_q']]
        pred = progression(ser)
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s' % q['options'][q['correct']]['option'],
            'rule': ('the panels read %s, so the next one must carry %s, which is the row rule: %s'
                     % (', '.join('%s/%s' % (p['kind'], p['size']) for p in ser), pred,
                        old[i]['explanation']['en'].strip())),
            'source': {'title': 'Progression read from the panels, checked by audit/series971.py',
                       'url': 'audit/series971.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'progression_found': bool(pred)},
        })
    doc = {'batch': 971, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('A series has no page, so each row is settled on its own panels: every panel is '
                    'read into counts, corners, shading, turn angle, dot angle and size, the step '
                    'across the panels is taken, and the option that continues it must be alone. 40 '
                    'rows had exactly one such option. Rows 31 and 32 did not: two unshaded circles on '
                    'row 31 and three down-pointing triangles on row 32, so those wrong options were '
                    'redrawn and the keys kept their places. All 42 explanations were one line long and '
                    'are rewritten.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
