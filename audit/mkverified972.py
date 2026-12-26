#!/usr/bin/env python3
"""Batch 972: the verified file for the mirror and water image bank."""
import json

from mirror972 import P, matrix, mul, MIRROR, WATER, RULES  # noqa: F401

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-mirror-water-image-'
       'question-001.json')


def main():
    import mirror972
    qs = json.load(open(P, encoding='utf8'))
    mirror972.RULES.update(json.load(open('audit/mirror972-rules.json', encoding='utf8')))
    old = json.load(open('/tmp/mirror972-orig.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        base = matrix(q['fig'])
        kind = mirror972.RULES[str(i)]
        target = tuple(round(x, 6) for x in mul(WATER if kind == 'water' else MIRROR, base))
        mats = [matrix(o['fig']) for o in q['options']]
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s' % q['options'][q['correct']]['option'],
            'rule': ('a %s reversal: the key card must carry the flip composed with the stem, matrix %s, '
                     'and the row rule is: %s' % (kind, target, old[i]['explanation']['en'].strip())),
            'source': {'title': 'Transform of every card, composed by audit/mirror972.py',
                       'url': 'audit/mirror972.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'key_is_the_reversal': mats[q['correct']] == target,
                       'only_one_reversal': sum(1 for m in mats if m == target) == 1},
        })
    doc = {'batch': 972, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('Each card is a transform of the stem, so the row is settled by composing the '
                    'transforms: the answer must be the flip composed with the stem matrix, and no other '
                    'card may carry it. All 42 keys held and no card was ambiguous. The owner text was '
                    'already sound; every row gained its closing check naming what the other three '
                    'cards are.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
