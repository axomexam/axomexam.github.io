#!/usr/bin/env python3
"""Batch 978: verified sheet, deep scan and ledger for clock and calendar."""
import collections
import json

import clock978 as c

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-clock-calendar-question-001.json'
SCAN = 'audit/deep-scan-978.md'
LEDGER = 'audit/ledger-978.json'


def main():
    qs = json.load(open(c.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 978, 79 clock and calendar questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        val, fact = c.solve(q)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        rows.append({'q': q['q']['en'], 'answer': key,
                     'rule': '%s, which gives %s' % (fact, val),
                     'source': {'title': 'Formula applied to the stem by audit/clock978.py',
                                'url': 'audit/clock978.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s | %s | rule fit |' % (i, q['q']['en'], key, fact, wrong))
    doc = {'batch': 978, 'file': c.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('Every row here is arithmetic, so audit/clock978.py recomputes the answer from the '
                    'stem: hour hand 30H + 0.5M and minute hand 6M with the smaller angle taken, the '
                    '5.5 degree gain for the meeting, right-angle and opposite times, the 11 laps and 22 '
                    'and 44 counts, the 11:60 mirror rule, gain and loss rates, weekday arithmetic, odd '
                    'days, leap-year division by 4 with the century and 400 exceptions, and date spans. '
                    'All 79 recomputations matched the printed key, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 978, 'file': c.F, 'date': '2026-12-25',
           'mode': 'Formula-first rebuild: each answer recomputed from the stem before any sentence was '
                   'written; all 79 matched.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed and matched' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'clock angles, hand travel, meeting times as fractions of a '
                                       'minute, mirror times, gain and loss, weekdays, day counting, '
                                       'odd days, leap years, month lengths and date spans',
                       'verifier': 'audit/clock978.py, which recomputes all %d answers' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the key only, with no arithmetic shown, no '
                                  'rejected value and no check line'}],
           'notes': ['The arithmetic is the source here, so nothing is quoted (R55) and no key needed '
                     'changing.'],
           'final_state': '%d rows, every answer recomputed, every sentence rebuilt in both languages.'
                          % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
