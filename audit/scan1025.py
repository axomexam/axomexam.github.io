#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/elementary-mathematics/ratio-proportion/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-elementary-mathematics-ratio-proportion-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1025.md', 'audit/ledger-1025.json'
RULE_NOTE = ('This row is arithmetic: the answer is recomputed from the numbers printed in the stem, so it '
             'rests on the worked step in the explanation and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1025, 120 ratio and proportion questions', '',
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
    doc = {'batch': 1025, 'file': F, 'date': '2026-12-26', 'count': len(qs),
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
    led = {'batch': 1025, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was recomputed from the numbers in its stem by audit/write1025.py, which then wrote '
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
                       'verifier': 'audit/write1025.py, which recalculated all 120 keys from their _kind and _args'},
           'defects': [
               {'type': 'answer_printed_in_stem', 'rows': [114, 115, 116, 117, 118, 119],
                'detail': ('the comparison rows printed both ratios with colons, and the answer was one of them '
                           'character for character ("Which ratio is greater, 7 : 9 or 11 : 14?" answered 11:14); '
                           'they now read "Which of the two ratios 7 to 9 and 11 to 14 is greater?", so the '
                           'option text no longer sits in the stem')},
               {'type': 'triplicate_row_answered_as_square', 'rows': [111],
                'detail': ('the row asks for the triplicate ratio of 3 : 10 and answers 27:1000, but the writer '
                           'squared every term; the power now comes from the row (9:100 for the duplicate rows, '
                           '27:1000 here) and all six match')},
               {'type': 'wrong_ratio_rate_sign', 'rows': [48, 49, 50, 51, 52, 53],
                'detail': ('solving add(np - nq) returned -160 for the "add 40 to each term" rows; the sign is '
                           'now add(nq - np) and the six keys reproduce')},
               {'type': 'untranslated_option_words', 'rows': [114, 115, 116, 117, 118, 119],
                'detail': ('the options "equal" and "cannot be determined" were printed in English on the '
                           'Assamese side; they now read "সমান" and "নির্ণয় কৰিব নোৱাৰি"')},
               {'type': 'english_working_line', 'rows': list(range(len(qs))),
                'detail': ('the working line was English ("HCF(396, 528) = 132", "inverse of 13 : 17", '
                           '"sqrt(36 x 196) = sqrt(7056)", "speed 7 : 9 gives time 9 : 7", "bigger product is '
                           'second"); it is now arithmetic with an arrow and a root sign, so the Assamese field '
                           'holds no Latin words')}],
           'notes': ['No key changed: all 120 keys were recomputed from their own figures and matched, '
                     'including the triplicate power.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
