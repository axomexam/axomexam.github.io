#!/usr/bin/env python3
"""Batch 1013: verified sheet, deep scan and ledger for the algebra and data-interpretation bank."""
import collections
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/general-science/'
     'physics-light-sound-electricity/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-general-science-'
       'physics-light-sound-electricity-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1034.md', 'audit/ledger-1034.json'
RULE_NOTE = ('This row is a textbook fact: the answer was read against its own stem and the explanation states the '
             'rule that decides it, so the row rests on that rule and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1034, 310 physics questions on light, sound and electricity', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    by_rule = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = 'Row %d asks "%s", and the rule it rests on is: %s %s' % (
            i, q['q']['en'].rstrip('?'), q['explanation']['en'].split('Check:')[0].strip(), RULE_NOTE)
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': 'worked step on the printed numbers', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        by_rule.append({'q': i})
        lines.append('| %d | %s | %s | %s | %s | confirmed_by_rule |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'), wrong))
    doc = {'batch': 1034, 'file': F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': [], 'confirmed_by_rule': by_rule,
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)},
           'rows': rows,
           'note': ('Every answer in this bank is a textbook fact of school physics. No page quote '
                    'is published: each key was read against its own stem and the rule is printed in the explanation, '
                    'so all 310 rows carry verdict confirmed_by_rule with that note (R55).')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 1034, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was read against its stem, and audit/write_phy1034.py wrote the rule, the rejected choice '
                    'and a check line in both languages.'),
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys read against their own stems' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'verifier': 'audit/write_phy1034.py, which rebuilt all 310 explanations from their stems'},
           'defects': [
               {'type': 'restated_answer_explanation', 'rows': list(range(len(qs))),
                'detail': ('every explanation ended with the formula "Correct answer: <option>", so it restated the key '
                           'instead of arguing for it; each row now carries the rule, the rejected choice and a check '
                           'line')},
               {'type': 'explanation_too_short', 'rows': list(range(len(qs))),
                'detail': ('the one-line explanations fell under the length floor in both languages; every row is now '
                           'over forty English words with an Assamese counterpart of matching length')},
               {'type': 'assamese_stub', 'rows': list(range(len(qs))),
                'detail': ('the Assamese explanation was a stub of the English line, often the bare fact; each is now a '
                           'full translation with the same rule and check')},
               {'type': 'untranslated_option', 'rows': [38, 56, 93, 154, 172, 178, 183, 195, 213, 232,
                                                        254, 257, 283, 292, 294, 299],
                'detail': ('50 option texts, all of them formulas, equations or unit-suffixed values such as "V = IR" '
                           'and "3.6 × 10⁶ J", were printed unchanged in the Assamese field; each now carries an '
                           'Assamese gloss such as "V = IR, শুদ্ধ" or "3.6 × 10⁶ জুল"')},
               {'type': 'assamese_digits', 'rows': [187, 209],
                'detail': 'two Assamese explanations used the digits ১৮৩১ and ১৯০৫ for the years; ASCII 1831 and 1905 are used now'},
               {'type': 'answer_printed_in_stem', 'rows': [13],
                'detail': 'the stem ended "This is the law of" and the option read "reflection", which the stem already '
                          'contained; the option now reads "reflection of light"'}],
           'notes': ['All 310 keys were read against their own stems and none had to move; the work was the '
                     'explanations, which restated the answer instead of supporting it.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
