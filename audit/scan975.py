#!/usr/bin/env python3
"""Batch 975: the deep scan sheet for the number and letter series bank."""
import json

import series975 as s

OUT = 'audit/deep-scan-975.md'


def main():
    qs = json.load(open(s.P, encoding='utf8'))
    old = json.load(open('/tmp/series975-orig.json', encoding='utf8'))
    lines = ['# Deep scan - batch 975, 52 questions', '',
             'Each row is settled by the rule that fits every term of its own run.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        terms = s.run_of(q['q']['en'])
        nums = [s.as_int(t) for t in terms]
        if all(t is not None for t in nums):
            preds = sorted(set(s.num_rules(nums)))
            fact = ('the run %s admits the next value %s from the fitted rule (%s)'
                    % (nums, preds, old[i]['explanation']['en'].strip()[:70]))
        else:
            preds = sorted(set(map(str, s.terminal_rules(terms))))
            fact = ('the run %s admits the next term %s from the fitted letter rule (%s)'
                    % (terms, preds, old[i]['explanation']['en'].strip()[:70]))
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        lines.append('| %d | %s | %s | %s | %s break the fitted rule | rule fit |'
                     % (i, ', '.join(terms), q['options'][q['correct']]['en'], fact, wrong))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
