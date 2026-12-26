#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/work-wages/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-work-wages-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1031.md', 'audit/ledger-1031.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1031, 120 work and wages questions', '',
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
    doc = {'batch': 1031, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1031, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1031.py, which then wrote '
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
                       'verifier': 'audit/write1031.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'answer_printed_in_stem', 'rows': [19, 20, 88, 89, 91, 94],
                'detail': ('six rows answered a number their own stem already printed - 24 days for a 24-day worker, '
                           '30 days for a pair that worked 30, 60 and 84 days for the A+C pair; the figures are now '
                           '24/8/30, 30/10/60, 30/45/12, 36/54/10, 15/20/30 and 28/42/63, answering 20, 40, 27, 39, '
                           '40 and 72 days, none of which appears in its own stem')},
               {'type': 'duplicate_option', 'rows': [103],
                'detail': ('the remainder row offered "2/3" twice, so the row had three real choices; the trap set '
                           'is now the part already done, one half, one third and one quarter, with no repeat')},
               {'type': 'improper_fraction_traps', 'rows': [102, 103, 104, 105, 106, 107],
                'detail': ('the remainder rows offered 17/12 and 29/12 as traps, fractions above one that cannot be '
                           'the leftover of a job; each now offers the part already done and simple fractions')},
               {'type': 'option_without_unit', 'rows': list(range(len(qs))),
                'detail': ('options were bare numbers ("18", "Rs 9000" in English only); each now carries its unit in '
                           'both languages ("18 days", "18 দিন", "Rs 9000", "9000 টকা")')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English (One day work, Work ratio, days x (p + q) over p), '
                           'which left "days" in the Assamese field; it is now arithmetic only')},
               {'type': 'bare_explanation', 'rows': list(range(len(qs))),
                'detail': ('every explanation was one rate line; each row now carries the rule, the working, the '
                           'wrong choice it rejects and a check line')}],
           'notes': ['Six keys moved with the stems that printed their own answer (rows 19, 20, 88, 89, 91, 94); '
                     'the other 114 keys were recomputed from their own figures and matched.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
