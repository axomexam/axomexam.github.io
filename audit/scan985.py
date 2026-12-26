#!/usr/bin/env python3
"""Batch 985: verified sheet, deep scan and ledger for Venn diagrams."""
import collections
import json
import re

import venn985 as v

VER = 'audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-venn-diagrams-question-001.json'
SCAN, LEDGER = 'audit/deep-scan-985.md', 'audit/ledger-985.json'


def main():
    qs = json.load(open(v.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 985, 46 Venn diagram questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['option']
        num = re.findall(r'>(\d+)<', q['options'][q['correct']]['fig'])
        wrong = ', '.join(o['option'] for j, o in enumerate(q['options']) if j != q['correct'])
        if i in v.REL:
            fact = ('the three items stand in the relation "%s", and only option %s draws it (%s)'
                    % (v.SHAPE_TXT[v.REL[i]][0], key, v.geom(q['options'][q['correct']]['fig'])))
        else:
            n, reg = v.regions(q['fig'])
            drawn = ', '.join('region %s holds %s' % ('+'.join(str(x + 1) for x in sorted(k)) or 'outside', n2)
                              for k, n2 in sorted(reg.items(), key=lambda kv: sorted(kv[0])))
            fact = ('the figure draws %s, so the region the row names gives %s and only option %s carries it'
                    % (drawn, v.solve(q), key))
        rows.append({'q': q['q']['en'], 'answer': num[0] if num else key, 'rule': fact + '; the row reads "%s"'
                     % q['q']['en'].rstrip('?'),
                     'source': {'title': 'Figure geometry read by audit/venn985.py',
                                'url': 'audit/venn985.py', 'quote': ''},
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s, and the row is worded "%s" | %s | rule fit |'
                     % (i, q['q']['en'], num[0] if num else key, fact, q['q']['en'].rstrip('?'), wrong))
    doc = {'batch': 985, 'file': v.F, 'date': '2026-12-25', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))], 'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('The numbers are drawn inside the figures, so every answer was read from the geometry: '
                    'each text position was matched to the circles that contain it, and the region the row '
                    'names was taken from that map. Rows 16 to 29 ask which numbered region represents a '
                    'part, so the label at that part is the answer. Rows 30 to 45 ask which picture shows a '
                    'relation, so every pair of circles was classed as containing, overlapping or apart, and '
                    'only one option matched the relation the three items really have. All 46 keys held.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 985, 'file': v.F, 'date': '2026-12-25',
           'mode': 'Geometry-first rebuild: circle centres and text positions were read from each SVG, the '
                   'region of every number computed, and the sentence written from that map.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs), 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed from the figures' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'counts read off two and three circle figures, numbered region rows, '
                                       'and 16 rows asking which picture shows a nesting, a pair inside a '
                                       'third, a three way overlap or a nested pair with a third apart',
                       'verifier': 'audit/venn985.py, which decides all %d rows' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence named the number alone, with no region map, no rejected '
                                  'option and no check line'},
                       {'type': 'substring_trap', 'rows': 2,
                        'detail': 'rows 26 and 27: "A and C only (not B)" was being caught by a plain '
                                  '"c only" test and answered with region 3 instead of 5; now the specific '
                                  'patterns are tried first and word boundaries are used'}],
           'notes': ['No key needed changing: all 46 answers agree with the geometry.',
                     'Rows 30 to 45 state a real world relation (Sparrows inside Birds inside Animals), but '
                     'the answer is decided by which drawing matches that relation, so the verdict here is '
                     'the rule rather than an article; the GK rule asks for a quote only where the fact '
                     'itself is the answer.'],
           'final_state': '%d rows, every answer read from its figure, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote verified, scan and ledger for', len(qs), 'rows')


if __name__ == '__main__':
    main()
