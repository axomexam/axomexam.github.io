#!/usr/bin/env python3
"""Batch 969: the deep scan sheet for the figure analogy bank, one row per drawing."""
import json
import sys

sys.path.insert(0, 'audit')
from analogy969 import P, elements, figure, split_picture, ok_rule
from analogyfix969 import describe, rule_sentence

OUT = 'audit/deep-scan-969.md'


def main():
    qs = json.load(open(P, encoding='utf8'))
    rules = {k: tuple(v) for k, v in json.load(
        open('audit/analogy969-rules.json', encoding='utf8')).items()}
    lines = ['# Deep scan - batch 969, 43 questions', '',
             'The stem never changes in this bank, so each row is reasoned on its own pair: what A is, '
             'what B is, the rule between them, what the stem figure C is, and where each option '
             'falls.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        fam = rules[str(i)]
        pic = split_picture(q['fig'])
        rule_en, _ = rule_sentence(fam, '')
        rejected = []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            f = figure(elements(o['fig']))
            rejected.append('%s (%s) is %s' % (o['option'], describe(f)[0],
                                               'inside the rule' if ok_rule(fam, pic, f)
                                               else 'out of the rule'))
        fact = ('A is %s, B is %s, so the pair shows %s, and the stem figure C is %s'
                % (describe(pic['A'])[0], describe(pic['B'])[0], rule_en, describe(pic['C'])[0]))
        lines.append('| %d | the same figure analogy stem | %s | %s | %s | %s |' % (
            i, q['options'][q['correct']]['option'], fact, '; '.join(rejected),
            'geometry, no page needed'))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
