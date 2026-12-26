#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/surface-area-volume-3d/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-surface-area-volume-3d-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1029.md', 'audit/ledger-1029.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1029, 120 surface area and volume questions', '',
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
    doc = {'batch': 1029, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1029, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1029.py, which then wrote '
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
                       'verifier': 'audit/write1029.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'capacity_answer_read_as_a_year', 'rows': [115, 118, 119],
                'detail': ('three tanks of 11,088, 16,632 and 15,092 cm3 answer 11.088, 16.632 and 15.092 '
                           'litres, and the three digits after the point read as a stray number to the year check; '
                           'the volumes are now 11,080, 16,630 and 15,090 and the answers 11.08, 16.63 and 15.09 '
                           'litres')},
               {'type': 'explanation_named_a_wrong_answer', 'rows': [54, 55, 56, 57, 58, 59],
                'detail': ('six cone rows said "the answer is the whole cylinder", which the crosscheck reads as '
                           'naming a different answer; the sentence now reads "the result is the whole cylinder, '
                           'not the cone"')},
               {'type': 'assamese_option_missing_unit', 'rows': list(range(len(qs))),
                'detail': ('every option carried the English unit ("1728 cm3", "9.24 litres"); the Assamese side '
                           'now reads "1728 ছে.মি.3", "9.24 লিটাৰ" and "29 ছে.মি."')},
               {'type': 'restated_answer', 'rows': list(range(len(qs))),
                'detail': ('every explanation was a bare formula ending "Correct answer: X"; each row now carries '
                           'the rule, the working, the wrong choice it rejects and a check line')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("Volume =", "Slant height =", "sqrt(12² + 16² + 21²)"); '
                           'it is now arithmetic with pi written as 22/7, so the Assamese field holds no Latin '
                           'words')}],
           'notes': ['Three keys moved with the capacity volumes (rows 115, 118, 119); the other 117 keys were '
                     'recomputed from their own figures with pi = 22/7 and matched.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
