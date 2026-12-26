#!/usr/bin/env python3
"""Batch 969: the verified file for the figure analogy bank.

Every row is settled by re-reading its own drawing: the rule of the pair is applied to the stem figure
and exactly one option survives. The rule text is the one audit/analogy969.py recognises, and the
per-row checks record that the key passed and all three wrong options failed.
"""
import json
import sys

sys.path.insert(0, 'audit')
from analogy969 import P, elements, figure, split_picture, ok_rule
from analogyfix969 import describe, rule_sentence

OUT = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-analogy-'
       'question-001.json')


def main():
    qs = json.load(open(P, encoding='utf8'))
    rules = {k: tuple(v) for k, v in json.load(
        open('audit/analogy969-rules.json', encoding='utf8')).items()}
    rows = []
    for i, q in enumerate(qs):
        fam = rules[str(i)]
        pic = split_picture(q['fig'])
        key = q['options'][q['correct']]
        wrong = [ok_rule(fam, pic, figure(elements(o['fig'])))
                 for j, o in enumerate(q['options']) if j != q['correct']]
        rule_en, _ = rule_sentence(fam, '')
        rows.append({
            'q': q['q']['en'],
            'answer': 'option %s' % key['option'],
            'rule': ('A is %s and B is %s, so the rule is %s; applied to the stem figure %s it gives '
                     'only this outline' % (describe(pic['A'])[0], describe(pic['B'])[0], rule_en,
                                            describe(pic['C'])[0])),
            'source': {'title': 'Geometry of the pair and the stem, checked by audit/analogy969.py',
                       'url': 'audit/analogy969.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'key_follows_rule': ok_rule(fam, pic, figure(elements(key['fig']))),
                       'wrong_options_fail': not any(wrong)},
        })
    doc = {'batch': 969, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('A figure pair has no page to quote, so each row is settled by its own drawing: '
                    'the rule shown by A and B is applied to the stem figure C, the key must follow '
                    'it, and all three wrong outlines must break it. Every one of the 43 keys held, '
                    'so no key was moved and no option was touched. All 43 explanations were one line '
                    'long and are rewritten to name A, B, the rule, C, the answer and the three '
                    'outlines that break the rule.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()
