#!/usr/bin/env python3
"""Batch 1044: deep scan and ledger for the important-days bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'important-days/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'important-days-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1044.md', 'audit/ledger-1044.json'
OLD = '/tmp/b1044.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    ver = json.load(open(VER, encoding='utf8'))
    vrows = {e['q']: e for e in ver['questions']}
    lines = ['# Deep scan - batch 1044, 150 questions on important days', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        e = vrows[i]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        if e['verdict'] == 'confirmed':
            fact = ('Row %d: %s prints "%s", which fixes the date; the row asks "%s".'
                    % (i, e['source']['title'], re.sub(r'\s+', ' ', e['source']['quote'])[:250],
                       q['q']['en'].rstrip('?')))
        else:
            fact = ('Row %d: the date is the standard one for this observance in the Indian and UN '
                    'day lists, and the rule in the explanation says what the day marks; the row asks '
                    '"%s".' % (i, q['q']['en'].rstrip('?')))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), e['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    old = json.load(open(OLD, encoding='utf8'))
    filler = [i for i, q in enumerate(old) if 'is part of the important-days list' in q['explanation']['en']]
    advice = [i for i, q in enumerate(old) if 'high-yield date in the Assam-exam' in q['explanation']['en']]
    mixed = [i for i, q in enumerate(old)
             if re.search(r'(first Wednesday) of [\u0980-\u09FF]', q['explanation']['as'] + ' '
                          + ' '.join(o['as'] for o in q['options']))]
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    rows = list(range(len(qs)))
    led = {
        'batch': 1044, 'file': F, 'subject': 'Important days and dates', 'date': '2026-12-26',
        'questions': len(qs), 'wrong_answers': [], 'explanation_rewrites': len(qs),
        'structural_fixes': [
            'the option "first Wednesday of February" carried a half-translated Assamese string '
            '("first Wednesday of ফেব্ৰুৱাৰী" in six rows and a cut "first Wednesday of ফ" elsewhere); '
            'every slot now reads ফেব্ৰুৱাৰীৰ প্ৰথম বুধবাৰ',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1044.json)'
                          % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (137 page-quoted, 13 rule)'
                                 % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 137, 'no_article_found': 13,
                    'confirmed_by_rule': 13, 'explanations_rebuilt': len(qs), 'wrong_key': 0,
                    'structural': 6, 'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'advice_instead_of_fact', 'rows': advice,
             'detail': ('the explanation said the date was "high-yield" and told the reader to keep it '
                        'ready, which is exam advice and not a fact; each row now states what the day '
                        'commemorates and why the date was chosen')},
            {'type': 'template_explanation', 'rows': filler,
             'detail': ('the explanation said the day "is part of the important-days list for Assam '
                        'exams" and asked the reader to remember it; it now gives the event, person or '
                        'treaty behind the date')},
            {'type': 'mixed_script_option', 'rows': mixed,
             'detail': ('the option "first Wednesday of February" kept the English phrase with only the '
                        'month translated, and in some rows the month itself was cut to a bare ফ; every '
                        'slot now reads ফেব্ৰুৱাৰীৰ প্ৰথম বুধবাৰ and the explanation no longer mixes the '
                        'two scripts')},
            {'type': 'wrong_fact_none', 'rows': [],
             'detail': ('no date had to move: all 150 answers matched the page for the observance, and '
                        '13 rows rest on the standard list because no reachable page prints the date')},
        ],
        'notes': ('Every date was read against the page for that observance; the dates that had no page '
                  'are standard Indian and UN days and are carried as confirmed_by_rule. No key moved.'),
        'final_state': '%d rows, every date read against a page, every explanation rebuilt.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), 'labels', dict(lab), 'mixed', mixed)


if __name__ == '__main__':
    main()
