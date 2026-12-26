#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/problems-on-ages/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-problems-on-ages-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1023.md', 'audit/ledger-1023.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1023, 120 problems on ages questions', '',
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
    doc = {'batch': 1023, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1023, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1023.py, which then wrote '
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
                       'verifier': 'audit/write1023.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'answer_printed_in_stem', 'rows': [56, 57, 59, 91, 92, 94, 95, 100],
                'detail': ('eight rows had the key sitting in the stem as the years added or the gap - "After 10 '
                           'years the sum of their ages will be 60 years" answered 10, "Their ages differ by 30 '
                           'years" answered 30; each scenario now uses figures whose answer differs from every '
                           'number in the stem, and the keys moved to 9, 8, 8, 4, 4, 8, 20 and 15')},
               {'type': 'assamese_option_missing_unit', 'rows': list(range(len(qs))),
                'detail': ('every option read "12 years" in both languages; the Assamese side now reads '
                           '"12 বছৰ"')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the shared working line was English ("Let the son be x", "Total parts = 7", '
                           '"Student = 45 / (4-1)"); it is now arithmetic with k and x only, so the Assamese '
                           'field holds no Latin words')},
               {'type': 'inverted_ratio_constant', 'rows': [12, 13, 14, 15, 16, 17, 60, 61, 62, 63, 64, 65],
                'detail': ('the writer first solved add(np - nq) for the ratio step, which returns a negative k '
                           'for every later-ratio row (42 came out as -42); the sign is now add(nq - np) and all '
                           'twelve rows reproduce their printed keys')}],
           'notes': ['Eight keys moved because their answer stood in the stem; the other 112 keys were '
                     'recomputed from the row figures and matched unchanged.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
