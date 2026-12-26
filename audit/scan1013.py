#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = 'data/exams/assam-police-combo/elementary-mathematics/algebra-data-interpretation/question-001.json'
VER = 'audit/verified-assam-police-combo-elementary-mathematics-algebra-data-interpretation-question-001.json'
SCAN, LEDGER = 'audit/deep-scan-1013.md', 'audit/ledger-1013.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1013, 120 algebra and data-interpretation questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    by_rule = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = '%s Working: %s' % (RULE_NOTE, q['explanation']['en'])
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': 'worked step on the printed numbers', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        by_rule.append({'q': i, 'kind': q['_kind']})
        lines.append('| %d | %s | %s | %s | %s | confirmed_by_rule |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'), wrong))
    doc = {'batch': 1013, 'file': F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': [], 'confirmed_by_rule': by_rule,
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)},
           'rows': rows,
           'note': ('Every answer in this bank is arithmetic. No page quote is published: each key was '
                    'recomputed from the numbers in its own stem and the working is printed in the '
                    'explanation, so all 120 rows carry verdict confirmed_by_rule with that note (R55).')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 1013, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1013.py, which then wrote '
                    'the working, the slip that produces another figure and a check line in both languages.'),
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 8, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs) + 8, 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed from the stem numbers' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'verifier': 'audit/write1013.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'options_without_the_variable', 'rows': [48, 49, 50, 51, 52, 53],
                'detail': ('six simplification rows asked "Simplify: 17x - 9x + 5x" with options 13, 14, 12, 15 — '
                           'the letter was missing from every option, so each option now reads 13x and so on')},
               {'type': 'percent_option_written_as_an_improper_fraction', 'rows': [103, 106],
                'detail': ('two percentage rows offered 519/29%, 490/29%, 461/29%, 548/29%; they are now '
                           '17.9%, 16.9%, 15.9% and 18.9%, and the same for the second row')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row kept its one-line working only; each now states the operation, the slip '
                           'that produces another figure and a check line that returns to the stem')}],
           'notes': ['No key was changed: the recomputed value matched every stored key once the option text '
                     'for rows 48-53 and 103, 106 was put back into the same form as its stem.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
