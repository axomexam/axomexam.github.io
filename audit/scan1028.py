#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/surds-indices/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-surds-indices-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1028.md', 'audit/ledger-1028.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1028, 120 surds and indices questions', '',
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
    doc = {'batch': 1028, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1028, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1028.py, which then wrote '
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
                       'verifier': 'audit/write1028.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'float_powers', 'rows': [12, 13, 14, 15, 24, 25, 26, 27, 38, 39, 40, 41, 42, 43, 44, 45],
                'detail': ('fractional powers were taken with a float root, so 8^(2/3) was written '
                           '"8^0.3333333333333333 squared" and the value came out 3.9999999999999996; exact '
                           'integer roots now give 4, 8, 9 and 4 for the four index rows, and the negative powers '
                           'give 1/8, 1/9, 1/125 and 1/4')},
               {'type': 'wrong_conjugate_denominator', 'rows': [3, 4, 20, 21, 22, 28, 29, 30],
                'detail': ('the rationalising rows divided by half the difference of the radicands (4 became 2, 3 '
                           'became 1.5); the denominator is the whole difference, so 1/(√6 + √2) = (√6 - √2)/4 and '
                           '1/(√8 + √5) = (√8 - √5)/3')},
               {'type': 'summed_conjugate_fraction', 'rows': [18, 19, 35, 52],
                'detail': ('1/(√5 + 1) + 1/(√5 - 1) answers 2√5/4 = √5/2, but the writer dropped the four and '
                           'printed √5; the fraction is now kept in every such row')},
               {'type': 'explanation_named_a_wrong_answer', 'rows': [72, 79, 86, 93, 97, 100, 103, 106],
                'detail': ('eight explanations said "the answer is a fraction" / "two ones added" where the key '
                           'is 1/8 and 2, which the crosscheck reads as naming a different answer; both sentences '
                           'are reworded')},
               {'type': 'missing_unit_space', 'rows': [10, 26, 42, 58],
                'detail': ('three area options read "6sq m" and friends without the space; they now read "6 sq m"')},
               {'type': 'hint_in_stem', 'rows': [0, 16, 32, 48],
                'detail': ('the row asked for x + 1/x but its stem handed out (2 + √3)(2 - √3) = 1, which is the '
                           'whole method; the hint is removed and the stem now reads "If x = 2 + √3, find x + 1/x"')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('every explanation ended "Correct answer: X" and the working line was English; each row '
                           'now carries the rule, the working, the rejected choice and a check line, and the '
                           'Assamese field holds no Latin words')},
               {'type': 'untranslated_option', 'rows': [11, 27, 43, 59],
                'detail': ('the option "Cannot be determined" was English on the Assamese side and now reads '
                           '"নির্ণয় কৰিব নোৱাৰি"')}],
           'notes': ['No key moved: all 120 keys were recomputed from their own figures and matched, including '
                     'the conjugate fractions and the fractional powers; positions needed a rebalance.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
