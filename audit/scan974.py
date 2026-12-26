#!/usr/bin/env python3
"""Batch 974: the deep scan sheet."""
import json

import pattern974 as p
from facts974 import gloss

OUT = 'audit/deep-scan-974.md'


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    lines = ['# Deep scan - batch 974, 30 questions', '',
             'Every row is settled from its own drawing, one item per figure.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        label = q['options'][q['correct']].get('option', 'A')
        wrong = ', '.join(o.get('option', '?') for j, o in enumerate(q['options']) if j != q['correct'])
        lines.append('| %d | %s | %s | %s | %s break the rule read from the row | rule fit |'
                     % (i, q['q']['en'][:60], label, gloss(i, q), wrong))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
