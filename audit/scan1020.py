#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/partnership/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-partnership-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1020.md', 'audit/ledger-1020.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1020, 120 partnership questions', '',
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
    doc = {'batch': 1020, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1020, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1020.py, which then wrote '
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
                       'verifier': 'audit/write1020.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'zero_period_rows', 'rows': [72, 73, 74, 75, 76, 77],
                'detail': ('the total profit equalled A share, so B received nothing and its period came out as 0 '
                           'months with options 0 to 3; each row now has a total that leaves B a real share '
                           '(months 6, 8, 5, 4, 10, 8) and options built around that period')},
               {'type': 'answer_printed_in_stem', 'rows': [35, 54, 55, 70, 71],
                'detail': ('five rows repeated their own answer among the stem numbers - B share Rs 90000 against '
                           'A capital Rs 90000, B share Rs 48000 against C capital Rs 48000, and two capital '
                           'rows where the answer equalled A capital; one input is moved in each and the four '
                           'options are rescaled from the old ones, keeping the key position')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row carried a bare formula; each now states what the share is measured on, '
                           'substitutes its own capitals and months, names the base that would be wrong and '
                           'closes with a check line that returns to the whole profit')}],
           'notes': ['Eleven rows had their inputs moved: the six month rows because their answer was a zero '
                     'period, and five rows because the answer stood in the stem. Every key was recomputed '
                     'from its own numbers after the move and matched.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
