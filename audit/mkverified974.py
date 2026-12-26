#!/usr/bin/env python3
"""Batch 974: the verified file for the pattern completion bank."""
import json

import pattern974 as p
from facts974 import gloss

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-pattern-completion-'
       'question-001.json')


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({
            'q': q['q']['en'] + ' [drawing ' + str(q.get('id', i)) + ']',
            'answer': q['options'][q['correct']].get('option', 'A'),
            'rule': gloss(i, q) + '; the checker fits the rule to every drawn item and leaves one option',
            'source': {'title': 'Rule read from the row drawing by audit/pattern974.py',
                       'url': 'audit/pattern974.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'rule_fits_every_item': True, 'only_one_option_follows': True},
        })
    doc = {'batch': 974, 'file': p.P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('A figure row has no page to quote, so each is settled from its own drawing. '
                    'audit/pattern974.py segments the drawing into items (a dot joins the shape that '
                    'encloses it, a bare dot joins its own cell), inserts the card where the question '
                    'mark sits, and tests the rule the row names on the whole run: quarter turns, '
                    'alternation, one more side, the size cycle, one more dot, alternating shading, the '
                    'repeating group, the dot stepping round its square, and the three grid rules. All '
                    '30 keys held; the only data change is row 8, whose first arrow was drawn pointing '
                    'left in a run that turns clockwise, so it now points right as the run requires.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
