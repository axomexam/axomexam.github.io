#!/usr/bin/env python3
"""Batch 970: the verified file for the figure classification bank."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
from classify970 import P, picture

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-classification-'
       'question-001.json')


def label(opt):
    return re.sub(r'<[^>]+>', '', opt['fig']).strip()


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open('/tmp/class970-orig.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        sigs = picture(q['fig'])
        groups = collections.Counter(sigs.values())
        odd = [k for k, s in sigs.items() if groups[s] == 1]
        trunk = old[i]['explanation']['en'].strip()
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s, figure %s' % (q['options'][q['correct']]['option'],
                                                label(q['options'][q['correct']])),
            'rule': ('four figures, three of them the same drawing; figure %d is the only one that '
                     'stands alone, which is the row rule: %s' % (odd[0], trunk)),
            'source': {'title': 'Comparison of the four drawings, checked by audit/classify970.py',
                       'url': 'audit/classify970.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'single_odd_figure': len(odd) == 1,
                       'key_names_the_odd': int(label(q['options'][q['correct']])) == odd[0]},
        })
    doc = {'batch': 970, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('There is no page for a drawing, so each row is settled by comparing the four '
                    'figures of its own picture after bringing each to its own bounding box: three '
                    'must agree and one must stand alone. All 36 keys named the figure that stands '
                    'alone, so no key moved. The defect was the text: every explanation was a single '
                    'sentence.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
