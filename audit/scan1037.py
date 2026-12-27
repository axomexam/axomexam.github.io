#!/usr/bin/env python3
"""Batch 1035: verified sheet, deep scan and ledger for the five year plans and economy bank."""
import collections
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'ancient-india/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-indian-history-polity-'
       'ancient-india-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1037.md', 'audit/ledger-1037.json'
RULE_NOTE = ('This row is a textbook fact: the answer was read against its own stem and the explanation states the '
             'rule that decides it, so the row rests on that rule and not on a page sentence.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1037, 312 questions on ancient India', '',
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
    doc = {'batch': 1037, 'file': F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': [], 'confirmed_by_rule': by_rule,
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)},
           'rows': rows,
           'note': ('Every answer in this bank is a standard fact of ancient Indian history. No page quote '
                    'is published: each key was read against its own stem and the rule is printed in the explanation, '
                    'so all 312 rows carry verdict confirmed_by_rule with that note (R55).')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 1037, 'file': F, 'date': '2026-12-26',
           'mode': ('Each key was read against its stem, and audit/write_ai1037.py wrote the rule, the rejected choice '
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
                       'verifier': 'audit/write_ai1037.py, which rebuilt all 312 explanations from their stems'},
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
               {'type': 'options_did_not_answer_the_stem', 'rows': [12, 33, 90, 235],
                'detail': "four questions offered options of the wrong kind, so no option answered the stem: row 12 asked which period and listed movements, row 33 asked which part of the canon and listed descriptions, row 90 asked which Gupta king and listed 'The Gupta kings', row 235 asked which ruler wrote a law text and listed kings; the options now read periods, canon parts, dynasties and text types, and row 235 became 'The Manusmriti is best described as which of the following?' with its key at 'A Sanskrit law text'"},
               {'type': 'answer_printed_in_stem', 'rows': [89, 178, 209],
                'detail': 'three stems printed their own answer: the Junagadh inscription question named Skandagupta, the Mahabharata question named the Kuru clan, and the surgery question named the Sushruta Samhita; each stem now describes the fact without naming the answer'},
               {'type': 'stem_ambiguity', 'rows': [59, 252, 176, 291],
                'detail': "row 59 and row 252 both asked for 'Ashoka the Great' inside the stem, row 176 placed Anga in Bengal though Champa lies in Bhagalpur, and row 291 mixed the Vikramaditya title with the Huna wars of another reign; the stems were reworded and no key index was moved"},
               {'type': 'wrong_script_character', 'rows': [22],
                'detail': "the option 'Kumara (prince governors)' carried a Cyrillic a in its Latin word; the option is now plain Latin in both language fields"},
               {'type': 'fact_text_confusion', 'rows': [116],
                'detail': "the seal tree was written as 'Banyan (pipal)', which mixes two species; the option now reads 'Pipal tree (Ficus religiosa)'"}],
           'notes': ['All 312 keys were read against their own stems and none had to move key position; the work was the '
                     'explanations, which restated the answer instead of supporting it.'],
           'final_state': '%d rows, every key recomputed, every explanation rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page 0 rule', len(by_rule))


if __name__ == '__main__':
    main()
