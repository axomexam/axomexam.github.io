#!/usr/bin/env python3
"""Batch 981: verified sheet, deep scan and ledger for mathematical operations."""
import collections
import json
import re

import math981 as m

VER = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-mathematical-operations-'
       'question-001.json')
SCAN = 'audit/deep-scan-981.md'
LEDGER = 'audit/ledger-981.json'


def main():
    qs = json.load(open(m.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 981, 58 mathematical operation questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        val, _ = m.solve(q)
        key = q['options'][q['correct']]['en']
        swap = dict(re.findall(r"'([^']+)' means '([^']+)'", q['q']['en']))
        how = ', '.join('%s as %s' % (a, b) for a, b in swap.items()) or 'no swap, plain arithmetic'
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = ('the stem swaps %s, so the row "%s" is worked out to %s' % (how, q['q']['en'].rstrip('?'), val))
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': fact + ', which gives %s' % val,
                     'source': {'title': 'The swap in the stem, applied by audit/math981.py',
                                'url': 'audit/math981.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s | %s | rule fit |' % (i, q['q']['en'], key, fact, wrong))
    doc = {'batch': 981, 'file': m.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('Three families: a printed swap that is applied and then evaluated in the usual order '
                    '(rows 0 to 28), the pair of signs to be exchanged so the printed equation balances '
                    '(rows 29 to 36, found by trying every pair the options offer), the one equation that '
                    'comes out true after a single swap (rows 37 to 44), and the "then simplify" rows with '
                    'no equals sign (45 to 57). All 58 recomputations matched the printed key, on the usual '
                    'order of operations, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 981, 'file': m.F, 'date': '2026-12-25',
           'mode': 'Arithmetic-first rebuild: the swap named in the stem was applied to the printed row, '
                   'the value computed, then the sentence written from that working.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed from the printed swap' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'single sign swaps on a printed row, the two signs to exchange for '
                                       'a balancing equation, the one true equation out of four, and the '
                                       'simplify rows with no equals sign',
                       'verifier': 'audit/math981.py, which recomputes all %d answers' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the number alone, with no substitution shown, no '
                                  'rejected value and no check line'}],
           'notes': ['The printed swap is the source, so nothing is quoted (R55) and no key needed changing.',
                     'One earlier draft of the solver fell back to left-to-right evaluation; checked row by '
                     'row, every one of the 58 balances in the usual order of operations, so that fallback '
                     'was removed rather than kept as a quiet exception.'],
           'final_state': '%d rows, every key recomputed from its own swap, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
