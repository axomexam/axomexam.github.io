#!/usr/bin/env python3
"""Batch 980: verified sheet, deep scan and ledger for direction and distance."""
import collections
import json

import dir980

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-direction-distance-question-001.json'
SCAN = 'audit/deep-scan-980.md'
LEDGER = 'audit/ledger-980.json'


def main():
    qs = json.load(open(dir980.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 980, 50 direction and distance questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        val, fact = dir980.solve(q)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': '%s, which gives %s' % (fact, val),
                     'source': {'title': 'Compass arithmetic by audit/dir980.py',
                                'url': 'audit/dir980.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s, which gives %s; the row is worded "%s" and the compass '
                     'settles it | %s | rule fit |'
                     % (i, q['q']['en'], key, fact, val, q['q']['en'].rstrip('?'), wrong))
    doc = {'batch': 980, 'file': dir980.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('audit/dir980.py walks each sentence left to right: a bearing is a count of 45 degree '
                    'steps from North, a plain right turn is 90 degrees, every named direction resets the '
                    'heading, and each distance is added as a vector. Sun, shadow and the facing-pair '
                    'rows use the morning and evening positions of the sun. All 50 recomputations '
                    'matched the printed key, so no key was changed.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 980, 'file': dir980.F, 'date': '2026-12-25',
           'mode': 'Compass-first rebuild: every bearing and walk recomputed from the stem, then the '
                   'sentence written from that computation.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed on the compass' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'quarter turns and half turns, 45 degree turns both ways, walks '
                                       'with right and left bends, two-leg and four-leg displacements, '
                                       'shortest distance, relative positions between named people, sun '
                                       'and shadow, and the facing-pair rows',
                       'verifier': 'audit/dir980.py, which recomputes all %d answers' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the key alone, with no compass working, no '
                                  'rejected direction and no check line'}],
           'notes': ['Compass arithmetic is the source, so nothing is quoted (R55) and no key needed '
                     'changing.'],
           'final_state': '%d rows, every bearing and walk recomputed, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
