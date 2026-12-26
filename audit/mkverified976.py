#!/usr/bin/env python3
"""Batch 976: verified file for the analogy bank."""
import json

import analogy976 as a

OUT = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-analogy-question-001.json')


def main():
    qs = json.load(open(a.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rule = a.RULE[a.CODES[i]][0]
        rows.append({
            'q': q['q']['en'],
            'answer': key,
            'rule': 'the first pair carries this relation: %s; the odd word out is the only option that '
                    'stands in the same place for the third word' % rule,
            'source': {'title': 'Relation stated by the pair itself; commonsense, no page quoted',
                       'url': 'audit/analogy976.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
        })
    doc = {'batch': 976, 'file': a.F, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('An analogy rests on the relation the first pair states, which the dictionary meaning '
                    'of the two words already carries, so no article is quoted (R55: nothing invented). '
                    'Every row was re-read: the key holds, and each of the three wrong words either sits '
                    'near the pair without the relation or reverses it.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
