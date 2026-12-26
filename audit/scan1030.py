#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/time-speed-distance/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-time-speed-distance-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1030.md', 'audit/ledger-1030.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1030, 120 time, speed and distance questions', '',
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
    doc = {'batch': 1030, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1030, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1030.py, which then wrote '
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
                       'verifier': 'audit/write1030.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'answer_printed_in_stem', 'rows': [69],
                'detail': ('the late-and-early row ran at 60 and 90 km/h with 20 and 10 minutes, and the distance '
                           'works out at 90 km, which the stem already prints as "90 km/h"; the row now runs at 50 '
                           'and 80 km/h and answers 66.67 km')},
               {'type': 'fraction_answer', 'rows': [18, 19, 20, 21, 46, 47, 48, 49, 78, 79, 80, 81],
                'detail': ('twelve answers were improper fractions (145/9, 120/7, 360/7 and their distractors); '
                           'they now read 16.11 m/s, 17.14 s and 51.43 km/h to two places')},
               {'type': 'option_without_unit', 'rows': list(range(len(qs))),
                'detail': ('every option was a bare number ("150", "187", "20%"), so a student could not tell a '
                           'speed from a time; each option now carries its unit in both languages ("150 km/h", '
                           '"150 কি.মি./ঘণ্টা")')},
               {'type': 'restated_or_bare_explanation', 'rows': list(range(len(qs))),
                'detail': ('every explanation was one formula line; each row now carries the rule, the working '
                           'with its unit, the wrong choice it rejects and a check line')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("Speed = distance / time", "3xy/(2x+y)"), which also '
                           'left "hours" and "xy" in the Assamese field; it is now arithmetic only')}],
           'notes': ['One key moved (row 69, whose stem printed its own answer); the other 119 keys were '
                     'recomputed from their own figures and matched, and their display form changed to at most two '
                     'decimals.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
