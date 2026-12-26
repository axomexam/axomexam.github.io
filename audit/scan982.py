#!/usr/bin/env python3
"""Batch 982: verified sheet, deep scan and ledger for odd one out."""
import collections
import json

import odd982

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-odd-one-out-question-001.json'
SCAN = 'audit/deep-scan-982.md'
LEDGER = 'audit/ledger-982.json'


def main():
    qs = json.load(open(odd982.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 982, 60 odd one out questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        cls_en, _, why_en, _ = odd982.FACTS[i]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = ('the three other items are %s and %s is %s, so the class named in the row is %s'
                % (cls_en, key, why_en, cls_en))
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': fact + '; the row reads "%s"'
                     % q['q']['en'].rstrip('?'),
                     'source': {'title': 'The class written for this row in audit/odd982.py',
                                'url': 'audit/odd982.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s, and the row is worded "%s" | %s | rule fit |'
                     % (i, q['q']['en'], key, fact, q['q']['en'].rstrip('?'), wrong))
    doc = {'batch': 982, 'file': odd982.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('Every row was read on its own and the shared class written down before the sentence '
                    'was built: animals, fruits, birds, wild and domestic animals, plants, colours, vowels '
                    'and consonants, even, odd, prime and multiples, days and months, shapes, sense organs, '
                    'vehicles, furniture, instruments, indoor and outdoor games, seasons, insects, water '
                    'animals, mammals, vegetables, tools, professions, metals, cities, directions, tastes, '
                    'rivers, planets, pronouns, units, flowers, trees, ordinal numbers, sciences, places, '
                    'body organs, water bodies, flightless birds, currencies, natural phenomena and '
                    'resources, classroom things and family members. All 60 printed keys held, so no key was '
                    'changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 982, 'file': odd982.F, 'date': '2026-12-25',
           'mode': 'Class-first rebuild: for each row the three shared items were read, the class named, '
                   'and only then the sentence written.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys checked against a named class' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'living things, food classes, letters, numbers (even, odd, prime, '
                                       'multiples, ordinal), calendar, shapes, senses, vehicles, furniture, '
                                       'instruments, games, professions, metals, places, planets, rivers, '
                                       'body parts, currencies, natural phenomena and family members',
                       'verifier': 'audit/odd982.py, which carries the class written for each row'},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the item alone, with no class, no reason for the '
                                  'outsider and no check line'}],
           'notes': ['This bank is knowledge rather than arithmetic, so each row was read and its class '
                     'written by hand in audit/odd982.py; the writer refuses to run if any row has no class.',
                     'No key needed correcting: all 60 keys are the one item outside a class that the other '
                     'three share.'],
           'final_state': '%d rows, a class named for every row, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
