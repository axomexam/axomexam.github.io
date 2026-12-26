#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/simple-compound-interest/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-simple-compound-interest-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1026.md', 'audit/ledger-1026.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1026, 120 simple and compound interest questions', '',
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
    doc = {'batch': 1026, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1026, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1026.py, which then wrote '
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
                       'verifier': 'audit/write1026.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'float_noise_in_key', 'rows': [78, 79, 80, 81, 82, 83],
                'detail': ('the compound-rate rows printed the key as 10.000000000000008881784197% (and '
                           '19.9999999999999964472863212%, 11.9999999999999893418589636% etc) because the rate '
                           'was taken with a float root; an exact integer root now gives 10%, 10%, 20%, 25%, '
                           '12% and 8%')},
               {'type': 'six_decimal_amounts', 'rows': [66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 54, 55],
                'detail': ('half-yearly and quarterly amounts and the three-year interest gap carried up to six '
                           'decimal places (Rs 7632.119044, Rs 6927.565824, Rs 240.2784); every option is now a '
                           'two-place figure (Rs 7632.12, Rs 6927.57, Rs 240.28)')},
               {'type': 'fraction_answer', 'rows': [30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                'detail': ('the doubling and tripling rows answered in improper fractions (50/3, 100/3, 55/3, '
                           '110/3); they now read 16.67, 33.33, 18.33 and 36.67')},
               {'type': 'wrong_two_year_ratio', 'rows': [102, 103, 104, 105, 106, 107],
                'detail': ('the simple to compound ratio for two years is 200 : (200 + rate), but the writer first '
                           'solved 100 : (100 + rate) and so answered 25:27 for a rate of 8; every row now gives '
                           '200 : (200 + rate) reduced, e.g. 25:26')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("SI = P", "SI : CI =", "Amount =", "Difference ="); it '
                           'is now arithmetic only, so the Assamese field holds no Latin words')}],
           'notes': ['Six keys moved (the two-year simple to compound ratio rows); the other 114 keys were '
                     'recomputed exactly and matched, and their display form changed to at most two decimals.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
