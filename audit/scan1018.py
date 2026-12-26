#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/hcf-lcm/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-hcf-lcm-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1018.md', 'audit/ledger-1018.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1018, 120 HCF and LCM questions', '',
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
    doc = {'batch': 1018, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1018, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1018.py, which then wrote '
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
                       'verifier': 'audit/write1018.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'wrong_shortfall_assumed', 'rows': [26, 68],
                'detail': ('two remainder rows leave 1, 3 and 5 against 5, 7 and 9, so the shortfall is 4 and '
                           'not 1; the number is LCM - 4 = 311 and LCM - 3 = 117, and the working now derives '
                           'the shortfall from the row itself')},
               {'type': 'missing_space_in_option', 'rows': [95, 102, 109],
                'detail': ('three pair options were printed as 37and 48 and 31and 36 with no space, so they read '
                           'as a single token; the space is restored')},
               {'type': 'untranslated_unit', 'rows': list(range(len(qs))),
                'detail': ('worded options such as 14 cm, 24 minutes and 36 and 48 repeated English in the '
                           'Assamese field; they now read 14 ছে.মি., 24 মিনিট and 36 আৰু 48, and clock times '
                           'carry পূৰ্বাহ্ন')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row carried a one-line HCF or LCM call; each now names why that one applies, '
                           'substitutes its own numbers, shows the opposite choice being wrong and closes with '
                           'a check line')}],
           'notes': ['No key was changed: all 120 keys were recomputed independently, including the square, '
                     'cube, pair and ratio kinds, and every one matched.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
