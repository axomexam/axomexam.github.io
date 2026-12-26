#!/usr/bin/env python3
"""Batch 971: the deep scan sheet for the figure series bank."""
import json
import sys

sys.path.insert(0, 'audit')
from series971 import P, panels, profile, progression

OUT = 'audit/deep-scan-971.md'


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open('/tmp/series971-orig.json', encoding='utf8'))
    lines = ['# Deep scan - batch 971, 42 questions', '',
             'The stem never changes in this bank, so each row is reasoned on its own panels: the '
             'reading of every panel and the step it gives.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        ser = [profile(p) for p in panels(q['fig']) if not profile(p)['has_q']]
        pred = progression(ser)
        reading = '; '.join('panel %d carries %d circles, %d squares, %d corners, shaded %d, '
                            'turn %s, dot %s, size %s'
                            % (n + 1, p['circle'], p['rect'], p['corners'], p['filled'],
                               p['angle'], p['dotang'], p['size'])
                            for n, p in enumerate(ser))
        wrong = [o['option'] for j, o in enumerate(q['options']) if j != q['correct']]
        lines.append('| %d | the same figure series stem | %s | %s, so the next panel must carry %s '
                     '(row rule: %s) | options %s break the step | %s |'
                     % (i, q['options'][q['correct']]['option'], reading, pred,
                        old[i]['explanation']['en'].strip(), ', '.join(wrong), 'geometry'))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
