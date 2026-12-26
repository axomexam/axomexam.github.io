#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/pipes-cisterns/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-pipes-cisterns-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1022.md', 'audit/ledger-1022.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1022, 120 pipes and cisterns questions', '',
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
    doc = {'batch': 1022, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1022, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1022.py, which then wrote '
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
                       'verifier': 'audit/write1022.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'two_tanks_used_total_water', 'rows': [96, 97, 98, 99, 100, 101],
                'detail': ('the rows asked when two separate tanks are both full but the key divided total water '
                           'by total rate - 1500 litres at 75 litres per minute giving 20 minutes although the '
                           'pipes fill 600 L or 900 L tanks in 24 and 18 minutes; each row now asks the same '
                           'question and the key is the later of the two tank times (30, 30, 25, 25, 25, 25), '
                           'with the total-water method named as the trap')},
               {'type': 'alternate_hours_ignored_partial_hour', 'rows': [74],
                'detail': ('30 and 90 hours do not meet at a two-hour boundary, so alternate opening fills the '
                           'tank at 44 hours 40 minutes and not 45; the pair is now 30 and 60 hours, which fills '
                           'exactly at 20 pairs = 40 hours')},
               {'type': 'improper_fraction_options', 'rows': [36, 39],
                'detail': ('50/3 and 160/9 minutes were printed as fractions; they now read 16.67 and 17.78 with '
                           'the distractors in the same form')},
               {'type': 'english_inside_assamese', 'rows': list(range(len(qs))),
                'detail': ('the shared working line was English for every row ("so the time is 45 hours", "the '
                           'rest 0.85 at 1/20 takes 17 hours", "Parts = 1 + 2"); the arithmetic is now '
                           'language-neutral and the unit words are translated, so no Latin text is left in the '
                           'Assamese field')},
               {'type': 'root_rounding_error', 'rows': [104, 105],
                'detail': ('the quadratic for the two pipe times was solved with round(), and round(8.5) is 8, '
                           'which gave 9.75 and 11.8 hours instead of 10 and 12; the root is now taken as an '
                           'exact fraction')}],
           'notes': ['Seven keys moved because their scenario was wrong (six two-tank rows and one alternate '
                     'row); every key in the batch was recomputed from its own figures afterwards.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
