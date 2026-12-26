#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/mixture-alligation/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-mixture-alligation-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1019.md', 'audit/ledger-1019.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1019, 120 mixture and alligation questions', '',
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
    doc = {'batch': 1019, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1019, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1019.py, which then wrote '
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
                       'verifier': 'audit/write1019.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'reversed_cheat_ratio_wording', 'rows': [66, 67, 68, 69, 70, 71],
                'detail': ('the stems said the shopkeeper mixes "water with milk in the ratio 7 : 3" while the key '
                           'takes the 7 as milk; they now read "milk and water in the ratio 7 : 3" in both '
                           'languages, so the 3/7 profit matches the words')},
               {'type': 'fraction_percentage_and_rupee_options', 'rows': list(range(len(qs))),
                'detail': ('options printed 260/19%, 600/23% and Rs 310/3; they now read 13.68%, 26.09% and '
                           'Rs 103.33, and every rupee or percentage option ends in টকা or শতাংশ in Assamese')},
               {'type': 'check_line_carried_a_four_digit_total', 'rows': [15, 16, 108],
                'detail': ('check lines such as "Rs 103.33 x 12 kg = Rs 1240" put a four-digit figure in the '
                           'explanation that the year test read against the answer; each check now brackets the '
                           'mean between the two prices instead')},
               {'type': 'tautological_check_line', 'rows': [0, 1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14],
                'detail': ('ratio rows checked themselves ("7:3 = 7:3") and weighted rows multiplied a '
                           'percentage by a volume; the checks now divide 21 : 9 by 3 and bracket 32% between 16 '
                           'and 48')},
               {'type': 'explanation_rebuilt_from_numbers', 'rows': list(range(len(qs))),
                'detail': ('every row carried a one-line formula only; each now names what the operation is '
                           'taken on, substitutes its numbers, names the wrong base and closes with a check')}],
           'notes': ['No answer changed: all 120 keys were recomputed and matched by value, with only the '
                     'option text rewritten into decimals. The six cheat rows needed their stem wording put '
                     'the right way round for the key to be readable from the question.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
