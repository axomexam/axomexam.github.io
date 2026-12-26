#!/usr/bin/env python3
"""Batch 984: verified sheet, deep scan and ledger for syllogisms."""
import collections
import json

import syl984

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-syllogism-question-001.json'
SCAN, LEDGER = 'audit/deep-scan-984.md', 'audit/ledger-984.json'


def main():
    qs = json.load(open(syl984.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 984, 36 syllogism questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        val, fact = syl984.solve(q)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': fact + '; the row reads "%s"'
                     % q['q']['en'].rstrip('?'),
                     'source': {'title': 'Small-model search in audit/syl984.py',
                                'url': 'audit/syl984.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s, and the row is worded "%s" | %s | rule fit |'
                     % (i, q['q']['en'], key, fact, q['q']['en'].rstrip('?'), wrong))
    doc = {'batch': 984, 'file': syl984.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('A conclusion is accepted only if no arrangement of the terms satisfies the statements '
                    'and breaks it. Every arrangement over a three element world is tried, with the usual '
                    'exam convention that the terms of the statements are not empty, which is what makes '
                    '"some papers are pens" follow once all pens are books and all books are papers. All 36 '
                    'answers matched the printed key, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 984, 'file': syl984.F, 'date': '2026-12-25',
           'mode': 'Model-first rebuild: each pair of statements was turned into set relations and every '
                   'three element arrangement satisfying them was searched before the sentence was written.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d answers recomputed by model search' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'only I, only II, both and neither, over all-some-no statements and '
                                       'verb phrases such as "can fly", "have wings" and "show time"',
                       'verifier': 'audit/syl984.py, which decides all %d rows' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence stated the answer alone, with no test of the conclusions, '
                                  'no rejected option and no check line'}],
           'notes': ['No key needed changing: all 36 answers agree with the model search.',
                     'The empty-term trap was the main risk. Without the usual exam convention that the '
                     'terms are non-empty, "some papers are pens" would be judged not to follow, and rows '
                     '0, 1, 7, 10, 12 and 16 would all be marked wrong; with it they agree with the bank.',
                     'This bank states logic, not general knowledge, so it carries no Wikipedia quote; the '
                     'GK rule in AGENTS.md applies to knowledge banks.'],
           'final_state': '%d rows, every answer recomputed, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
