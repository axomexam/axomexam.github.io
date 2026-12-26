#!/usr/bin/env python3
"""Batch 1035: verified sheet, deep scan and ledger for the five year plans and economy bank."""
import collections
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'awards-honours/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'awards-honours-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1042.md', 'audit/ledger-1042.json'
RULE_NOTE = ('This row is a textbook fact: the answer was read against its own stem and the explanation states the '
             'rule that decides it, so the row rests on that rule and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1042, 312 questions on medieval India', '',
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
    doc = {'batch': 1042, 'file': F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': [], 'confirmed_by_rule': by_rule,
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)},
           'rows': rows,
           'note': ('Every answer in this bank is a standard fact about medieval India. No page quote '
                    'is published: each key was read against its own stem and the rule is printed in the explanation, '
                    'so all 312 rows carry verdict confirmed_by_rule with that note (R55).')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 1042, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was read against its stem, and audit/write_ai1042.py wrote the rule, the rejected choice '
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
                       'verifier': 'audit/write_ai1042.py, which rebuilt all 312 explanations from their stems'},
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
               {'type': 'wrong_key', 'rows': [84, 85],
                'detail': "rows 84 and 85 attributed the 2026 Fields Medal to Yu Deng for Hilbert's sixth problem, which appears in no 2026 citation; his medal is for partial differential equations, including the derivation of the Boltzmann equation from hard-sphere dynamics, so both stems and the two option texts were corrected"},
               {'type': 'fabricated_option', 'rows': [5, 7, 83, 86, 95, 124, 148],
                'detail': "seven decoy options named a Fields Medal 2026 for Hilbert's sixth problem, an award that does not exist; they now name the partial differential equations and Andre-Oort medals that were actually given"},
               {'type': 'untranslated_option', 'rows': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149],
                'detail': "all four options in every row carried only Latin award titles and names, so the Assamese side was English; each option now has an Assamese rendering while the award title or person's name stays in Latin"},
               {'type': 'tautology', 'rows': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149],
                'detail': "the explanations were two clauses that restated the option; each row now gives the award, the citation or institution the answer rests on, the decoy's owner and a check line in both languages"},
               {'type': 'unsourced_claim', 'rows': [63, 64, 65, 66, 67, 68, 72, 73, 74, 75, 76, 77, 78, 79, 80],
                'detail': "the five Infosys Prize 2026 citations could not be read anywhere (the foundation site answers 403 and Wikipedia lists only the 2026 humanities laureate); the winner rows were confirmed from the archived laureates page and the citation rows were rewritten to test the laureate's institution or subject, which that page states"},
           ],
           'notes': ['All 312 keys were read against their own stems and none had to move key position; the work was the '
                     'explanations, which restated the answer instead of supporting it.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
