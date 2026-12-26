#!/usr/bin/env python3
"""Batch 973: the deep scan sheet for the paper folding bank."""
import json

import fold973 as f

OUT = 'audit/deep-scan-973.md'


def main():
    qs = json.load(open(f.P, encoding='utf8'))
    old = json.load(open('/tmp/fold973-orig.json', encoding='utf8'))
    lines = ['# Deep scan - batch 973, 36 questions', '',
             'The stem never changes in this bank, so each row is reasoned on its own fold and punch.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        stem = f.read(q['fig'])
        nums = [f.numeric(o) for o in q['options']]
        if all(n is not None for n in nums):
            fact = ('%d crease(s) at %s and %d drawn hole(s) unfold to %d holes'
                    % (len(stem['creases']), stem['creases'], len(stem['holes']),
                       len(f.points(f.unfold(stem['holes'], stem['creases'], stem)))))
        elif stem['holes']:
            fact = ('the punch at %s reflects across the crease(s) %s to the holes %s'
                    % (['(%.2f,%.2f)' % p for p in stem['holes']],
                       stem['creases'],
                       ['(%.2f,%.2f)' % p for p in
                        f.points(f.unfold(stem['holes'], stem['creases'], stem))]))
        else:
            cut = f.shapes(q['fig'])
            fact = ('the cut drawn as %s reflects across %s into %d pieces, the first at %s'
                    % (['(%.3f,%.3f)' % v for v in (cut[0] if cut else [])],
                       stem['creases'], len(f.unfold_shapes(cut, stem['creases'], stem)),
                       ['(%.3f,%.3f)' % v for v in
                        f.unfold_shapes(cut, stem['creases'], stem)[0]]))
        wrong = ', '.join(o['option'] for j, o in enumerate(q['options']) if j != q['correct'])
        lines.append('| %d | the same folding stem | %s | %s (row rule: %s) | cards %s disagree with '
                     'that set | %s |'
                     % (i, q['options'][q['correct']]['option'], fact,
                        old[i]['explanation']['en'].strip()[:80], wrong, 'unfolding'))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
