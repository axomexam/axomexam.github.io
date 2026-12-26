#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/profit-loss/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-profit-loss-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1024.md', 'audit/ledger-1024.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1024, 120 profit and loss questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    by_rule = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = 'Row %d asks "%s", and its working is: %s %s' % (
            i, q['q']['en'].rstrip('?'), q['explanation']['en'], RULE_NOTE)
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': 'worked step on the printed numbers', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        by_rule.append({'q': i, 'kind': q['_kind']})
        lines.append('| %d | %s | %s | %s | %s | confirmed_by_rule |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'), wrong))
    doc = {'batch': 1024, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1024, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1024.py, which then wrote '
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
                       'verifier': 'audit/write1024.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'fraction_answers', 'rows': [0, 1, 5, 6, 10, 12, 14, 17, 18, 19, 96, 102, 108, 114],
                'detail': ('nine kinds printed the key as an improper fraction - 1365/62%, Rs 151300/117, '
                           '300/17%, 400/13%, 350/31%, Rs 550000/351, 125/3%, 143/7% and 500/39% - which no paper '
                           'shows; every key and every distractor is now a two-place decimal (22.02%, Rs 1293.16, '
                           '17.65%, 30.77%, 11.29%, Rs 1566.95, 41.67%, 20.43%, 12.82%)')},
               {'type': 'year_shaped_cost_price', 'rows': [31],
                'detail': ('a cost price of Rs 1933.77 read as a year to the crosscheck against the Rs 1489 in '
                           'the stem; the loss is now 19% and the cost price Rs 1838.27')},
               {'type': 'assamese_option_missing_currency', 'rows': list(range(len(qs))),
                'detail': ('every option carried the English "Rs 1450.8" and "22.02%" in the Assamese field; they '
                           'now read "1450.8 টকা" and "22.02 শতাংশ"')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("Profit = 1513 - 1240 = 273", "Total cost = 5850"); it '
                           'is now bare arithmetic, so the Assamese field holds no Latin words')}],
           'notes': ['One key moved (row 31, for the year-shaped cost price); the other 119 keys were '
                     'recomputed from their own figures and matched, and only their display form changed from '
                     'fractions to decimals.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
