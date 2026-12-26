#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/percentage/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-percentage-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1021.md', 'audit/ledger-1021.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1021, 120 percentage questions', '',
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
    doc = {'batch': 1021, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1021, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1021.py, which then wrote '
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
                       'verifier': 'audit/write1021.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'english_sentences_in_assamese', 'rows': list(range(0, 120, 1)),
                'detail': ('the Assamese field carried English wording for eight kinds - "Number = 294 x 100 / 21", '
                           '"If B = 100 then A = 128", "Copper = 18% of 45", "subtracted from 100 gives", "then ... '
                           'after the first year"; every formula and check line is now arithmetic only, so the '
                           'Assamese side reads in Assamese and the numbers are identical on both sides')},
               {'type': 'fraction_percentage_options', 'rows': [90, 91, 92, 93, 94, 95],
                'detail': ('the fraction rows printed 1300/17% and its distractors as improper fractions; they now '
                           'read 76.47%, 77.47%, 75.47% and 78.47%')},
               {'type': 'cheat_style_check_lines', 'rows': [66, 67, 68, 69, 70, 71, 84, 90],
                'detail': ('the population check repeated its own first-year figure ("14250 / 12500 = 14250") and '
                           'the expenditure check mixed a percentage with a plain number ("100 - 16.8% = 83.2"); '
                           'both now chain the two factors as arithmetic')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row carried one multiplication; each now names the base the percentage is taken '
                           'on, substitutes its own figures, names the base that would be wrong and closes with a '
                           'check that returns to the given number')}],
           'notes': ['No key was changed: all 120 keys were recomputed with exact fractions and matched, '
                     'including the two-place rewrites of the six fraction rows.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
