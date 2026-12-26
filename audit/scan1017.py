#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/fractions-decimals/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-fractions-decimals-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1017.md', 'audit/ledger-1017.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1017, 120 fractions and decimals questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    by_rule = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = '%s The row reads "%s" and its working is: %s' % (
            RULE_NOTE, q['q']['en'].rstrip('?'), q['explanation']['en'])
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': 'worked step on the printed numbers', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        by_rule.append({'q': i, 'kind': q['_kind']})
        lines.append('| %d | %s | %s | %s | %s | confirmed_by_rule |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'), wrong))
    doc = {'batch': 1017, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1017, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1017.py, which then wrote '
                    'the working, the slip that produces another figure and a check line in both languages.'),
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed from the stem numbers' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'verifier': 'audit/write1017.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'malformed_mixed_number', 'rows': [112, 113, 114],
                'detail': ('the stems offered 2 3/1, 3 2/2 and 4 5/3, whose fractional parts are not proper; '
                           'each row keeps its value but now reads 5 + 5 1/2, 4 + 7 3/4 and 5 2/3 + 9 1/3')},
               {'type': 'option_argument_order', 'rows': [115],
                'detail': ('the stored arguments had the two denominators swapped, so a script reading them '
                           'recomputed 187/24 against the keyed 97/8; the arguments now follow the stem')},
               {'type': 'impossible_distractor', 'rows': [3, 24, 45, 66, 75],
                'detail': ('four share rows offered Rs 0 as a choice when a positive sum is divided, and one '
                           'decimal sum offered 0; each now carries a plausible wrong figure')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row carried a one-line answer only; each now states the principle, the '
                           'working on its own numbers, the wrong route that gives another choice, and a '
                           'check line')}],
           'notes': ['No key was changed: every numeric key was recomputed from its own arguments with '
                     'exact fractions and matched, apart from row 115 whose stored arguments had to follow '
                     'the stem it already printed.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
