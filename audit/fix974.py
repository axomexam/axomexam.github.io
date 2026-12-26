#!/usr/bin/env python3
"""Batch 974: repairs the drawings the checker proved wrong, in place (R59: never delete)."""
import json
import re

import render
import pattern974 as p

P = p.P


def shift(points, dx, dy):
    return ' '.join('%.2f,%.2f' % (x + dx, y + dy) for x, y in points)


def main():
    qs = json.load(open(P, encoding='utf8'))
    q = qs[8]
    cells = p.items_of(q['fig'])
    cells = [c for c in cells if any(e['k'] == 'poly' for e in c)]
    first = min(cells, key=lambda c: sum(e['c'][0] for e in c) / len(c))
    fpoly = [e for e in first if e['k'] == 'poly'][0]
    card = [e for e in p.parse(q['options'][0]['fig']) if e['k'] == 'poly'][0]
    dx = fpoly['c'][0] - card['c'][0]
    dy = fpoly['c'][1] - card['c'][1]
    old = re.search(r'<polygon points="([^"]+)"', q['fig']).group(1)
    new = shift(card['pts'], dx, dy)
    q['fig'] = q['fig'].replace(old, new, 1)
    render.save(P, qs)
    print('row 8 first arrow now points right')


if __name__ == '__main__':
    main()
