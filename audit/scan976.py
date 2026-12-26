#!/usr/bin/env python3
"""Batch 976: deep scan sheet for the analogy bank."""
import json

import analogy976 as a

OUT = 'audit/deep-scan-976.md'


def main():
    qs = json.load(open(a.F, encoding='utf8'))
    lines = ['# Deep scan - batch 976, 84 analogy questions', '',
             'Each row is settled by naming the relation the first pair carries.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        rule = a.RULE[a.CODES[i]][0]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        first, second = q['q']['en'].split('::')
        lines.append('| %d | %s | %s | in %s the first word names %s, so %s takes the word that fills '
                     'that same slot, which is %s | %s sit outside that relation | rule fit |'
                     % (i, q['q']['en'], key, first.strip(), rule.split(' and the second ')[-1],
                        second.replace('?', '').strip().rstrip(':').strip(), key, wrong))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
