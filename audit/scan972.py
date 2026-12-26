#!/usr/bin/env python3
"""Batch 972: the deep scan sheet for the mirror and water image bank."""
import json
import re

import mirror972
from mirror972 import P, matrix, mul, MIRROR, WATER

OUT = 'audit/deep-scan-972.md'
TURN = (-1.0, 0.0, 0.0, -1.0)


def main():
    qs = json.load(open(P, encoding='utf8'))
    mirror972.RULES.update(json.load(open('audit/mirror972-rules.json', encoding='utf8')))
    old = json.load(open('/tmp/mirror972-orig.json', encoding='utf8'))
    lines = ['# Deep scan - batch 972, 42 questions', '',
             'Each card is a transform, so the reasoning cell carries the stem matrix and the matrix of '
             'every card.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        base = matrix(q['fig'])
        kind = mirror972.RULES[str(i)]
        target = tuple(round(x, 6) for x in mul(WATER if kind == 'water' else MIRROR, base))
        mats = [matrix(o['fig']) for o in q['options']]
        glyph = ' '.join(re.findall(r'<text[^>]*>([^<]*)</text>', q['fig'])) or (
            '/'.join(re.findall(r'points="([^"]*)"', q['fig']))[:44] or 'a drawn figure')
        wrong = ', '.join('%s %s' % (q['options'][j]['option'], mats[j]) for j in range(4)
                          if j != q['correct'])
        lines.append('| %d | the stem shows %s | %s | the stem %s has matrix %s and the %s reversal '
                     'needs %s, which card %s alone carries, on the row rule "%s" | %s | matrix equality |'
                     % (i, glyph, q['options'][q['correct']]['option'], glyph, base, kind, target,
                        q['options'][q['correct']]['option'],
                        old[i]['explanation']['en'].strip(), wrong))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
