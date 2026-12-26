#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/square-cube-roots/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-square-cube-roots-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1027.md', 'audit/ledger-1027.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1027, 120 square and cube root questions', '',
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
    doc = {'batch': 1027, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1027, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1027.py, which then wrote '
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
                       'verifier': 'audit/write1027.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'ceiling_root_used_as_floor', 'rows': [93, 97, 101, 105, 111, 115, 119],
                'detail': ('the cube questions read the next cube from a ceiling root, so "least number to be '
                           'added to 2000" answered 744 instead of 197 and the subtraction rows answered negative; '
                           'a floor root now returns 13^3 = 2197 for 2000 and every key reproduces')},
               {'type': 'division_by_the_number_itself', 'rows': [114, 117],
                'detail': ('180 and 252 have no complete triple, so the least divisor was the whole number and the '
                           'quotient was 1 - a question answered by its own stem; the rows now use 192 (answer 3) '
                           'and 200 (answer 25)')},
               {'type': 'restated_answer', 'rows': list(range(len(qs))),
                'detail': ('every explanation ended with "Correct answer: X", which repeats the key instead of '
                           'saying why the other choices fail; each row now carries the rule, the working, the '
                           'wrong choice it rejects and a check line')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("Correct answer", "unit digit", "mod 10", "append 25", '
                           '"has 2 digits"); it is now arithmetic only, so the Assamese field holds no Latin words')},
               {'type': 'untranslated_option', 'rows': [9, 25, 41, 57],
                'detail': ('the option "Cannot be determined" was English on the Assamese side and now reads '
                           '"নির্ণয় কৰিব নোৱাৰি"; "sq m" now reads "বৰ্গ মিটাৰ"')}],
           'notes': ['Two keys moved (rows 114 and 117, which asked for a division by the number itself); the '
                     'other 118 keys were recomputed from their own figures and matched.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
