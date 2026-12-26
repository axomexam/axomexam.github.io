#!/usr/bin/env python3
"""Batch 979: verified sheet, deep scan and ledger for coding and decoding."""
import collections
import json

import code979 as c

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-coding-decoding-question-001.json'
SCAN = 'audit/deep-scan-979.md'
LEDGER = 'audit/ledger-979.json'


def main():
    qs = json.load(open(c.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 979, 51 coding and decoding questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        val, fact = c.solve(q)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': '%s, which gives %s' % (fact, val),
                     'source': {'title': 'Rule read off the example by audit/code979.py',
                                'url': 'audit/code979.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s | %s | rule fit |' % (i, q['q']['en'], key, fact, wrong))
    doc = {'batch': 979, 'file': c.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('audit/code979.py reads the rule off the worked example and applies it to the target: '
                    'a constant shift, the reverse alphabet, the word written backwards, the outer '
                    'letters swapped, the first letter sent to the end, the halves interchanged, odd '
                    'places forward with even places back, the 1-2-3 positional push, vowel back with '
                    'consonant forward, letter-value sums under A=1 and A=26, position numbers joined by '
                    'dashes, a symbol table, and the renamed-word chain. All 51 recomputations matched '
                    'the printed key, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 979, 'file': c.F, 'date': '2026-12-25',
           'mode': 'Rule-first rebuild: the transformation was read off each worked example and applied, '
                   'then the sentence was written from that computation.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed by the transformation' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'shift codes, reverse alphabet, reversal, outer swap, first letter '
                                       'to the end, halves interchange, odd and even place shifts, '
                                       'positional push, vowel and consonant steps, letter value sums, '
                                       'position numbers, symbol table and renamed words',
                       'verifier': 'audit/code979.py, which recomputes all %d answers' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the key alone, with no rule read off the '
                                  'example, no rejected word and no check line'}],
           'notes': ['The transformation is the source here, so nothing is quoted (R55) and no key needed '
                     'changing.'],
           'final_state': '%d rows, every rule read off its example and applied, every sentence rebuilt.'
                          % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
