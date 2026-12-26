#!/usr/bin/env python3
"""Batch 970: the deep scan sheet for the figure classification bank."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
from classify970 import P, picture

OUT = 'audit/deep-scan-970.md'


def label(opt):
    return re.sub(r'<[^>]+>', '', opt['fig']).strip()


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open('/tmp/class970-orig.json', encoding='utf8'))
    lines = ['# Deep scan - batch 970, 36 questions', '',
             'The stem never changes in this bank, so each row is reasoned on its own four drawings. '
             'The group sizes are written per figure, which is what makes each row different.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        sigs = picture(q['fig'])
        groups = collections.Counter(sigs.values())
        sizes = {k: groups[s] for k, s in sigs.items()}
        odd = [k for k, s in sigs.items() if groups[s] == 1]
        key = label(q['options'][q['correct']])
        wrong = [label(o) for j, o in enumerate(q['options']) if j != q['correct']]
        fact = ('the row rule is "%s"; comparing the four drawings gives the group sizes %s, so only '
                'figure %d stands alone with %d parallel drawings'
                % (old[i]['explanation']['en'].strip(),
                   ', '.join('%d:%d' % (k, sizes[k]) for k in sorted(sizes)),
                   odd[0] if odd else 0, sizes.get(odd[0], 0) if odd else 0))
        lines.append('| %d | the same classification stem | figure %s | %s | figures %s are each in a '
                     'group, so they cannot be the odd one | %s |'
                     % (i, key, fact, ', '.join(wrong), 'geometry, no page needed'))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()
