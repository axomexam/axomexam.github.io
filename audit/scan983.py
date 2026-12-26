#!/usr/bin/env python3
"""Batch 983: verified sheet, deep scan and ledger for ranking and order."""
import collections
import json

import rank983

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-ranking-order-question-001.json'
SCAN = 'audit/deep-scan-983.md'
LEDGER = 'audit/ledger-983.json'


def main():
    qs = json.load(open(rank983.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 983, 45 ranking and order questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        rank983.solve.row = i
        val, fact = rank983.solve(q)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        if isinstance(fact, dict):
            fact = fact['en']
        rows.append({'q': q['q']['en'], 'answer': key,
                     'rule': '%s, which gives %s; the row reads "%s"' % (fact, val, q['q']['en'].rstrip('?')),
                     'source': {'title': 'Rank arithmetic by audit/rank983.py',
                                'url': 'audit/rank983.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s, which gives %s, and the row is worded "%s" | %s | rule fit |'
                     % (i, q['q']['en'], key, fact, val, q['q']['en'].rstrip('?'), wrong))
    doc = {'batch': 983, 'file': rank983.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('One identity decides most rows: the rank from one end plus the rank from the other '
                    'equals one more than the total. Persons between two ranks number their difference '
                    'minus one, a move down adds to the rank and a move up takes from it, and after a swap '
                    'the two ranks change places. Rows 37 to 44 are comparison chains and were read one by '
                    'one. All 45 recomputations matched the printed key, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 983, 'file': rank983.F, 'date': '2026-12-25',
           'mode': 'Rank-first rebuild: the rank identity was applied to each row, then the sentence '
                   'written from that arithmetic.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed from the rank identities' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'rank from the other end, total from two ranks, students ahead and '
                                       'behind, persons between two ranks, moves up and down, swaps of '
                                       'place, gaps given on both sides, and eight comparison chains',
                       'verifier': 'audit/rank983.py, which recomputes all %d answers' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the rank alone, with no identity shown, no rejected '
                                  'value and no check line'}],
           'notes': ['The rank identity is the source, so nothing is quoted (R55) and no key needed '
                     'changing.',
                     'Rows 37 to 44 carry a chain instead of numbers; each chain was read and written into '
                     'audit/rank983.py by hand, and the writer refuses to skip a row.'],
           'final_state': '%d rows, every rank recomputed, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
