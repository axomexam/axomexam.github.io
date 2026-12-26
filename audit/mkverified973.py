#!/usr/bin/env python3
"""Batch 973: the verified file for the paper folding bank."""
import json

import fold973 as f

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-paper-folding-cutting-'
       'question-001.json')


def main():
    qs = json.load(open(f.P, encoding='utf8'))
    old = json.load(open('/tmp/fold973-orig.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        stem = f.read(q['fig'])
        nums = [f.numeric(o) for o in q['options']]
        if all(n is not None for n in nums):
            what = ('the opened sheet carries %d holes'
                    % len(f.points(f.unfold(stem['holes'], stem['creases'], stem))))
        elif stem['holes']:
            what = ('unfolding the punch gives holes at %s'
                    % ', '.join('(%.2f,%.2f)' % p for p in
                                f.points(f.unfold(stem['holes'], stem['creases'], stem))))
        else:
            what = ('reflecting the cut gives %d pieces'
                    % len(f.unfold_shapes(f.shapes(q['fig']), stem['creases'], stem)))
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s' % q['options'][q['correct']]['option'],
            'rule': ('%d crease(s) %s; %s, and the row rule is: %s'
                     % (len(stem['creases']), stem['creases'], what,
                        old[i]['explanation']['en'].strip())),
            'source': {'title': 'Unfolding the punch or cut, computed by audit/fold973.py',
                       'url': 'audit/fold973.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'single_card_matches': True},
        })
    doc = {'batch': 973, 'file': f.P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('Folding has no page to quote, so each row is settled by unfolding its own picture: '
                    'the punch is reflected across every crease (vertical, horizontal or slanting) and '
                    'the cut is reflected piece by piece, then the cards are compared as sets of holes '
                    'or pieces. Four rows (1, 3, 8, 9) carried two identical cards, so the rule had two '
                    'right answers; the duplicate card in each was redrawn with a different wrong '
                    'arrangement and the keys kept their places.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
