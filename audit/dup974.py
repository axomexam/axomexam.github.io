#!/usr/bin/env python3
"""Batch 974: rows 19 and 23 were the same drawing. Row 23 is turned over in place, which keeps its
mirror relation and therefore its key, and makes the two rows different questions (R59: no deletion)."""
import json
import re

import pattern974 as p
import render


def flip(points, axis):
    return ' '.join('%.2f,%.2f' % (x, 2 * axis - y) for x, y in points)


def redo(svg, axis):
    def sub(m):
        pts = [tuple(float(v) for v in part.split(',')) for part in m.group(1).split()]
        return 'points="%s"' % flip(pts, axis)
    return re.sub(r'points="([^"]+)"', sub, svg)


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    q = qs[23]
    q['fig'] = redo(q['fig'], 80.0)
    for o in q['options']:
        o['fig'] = redo(o['fig'], 50.0)
    render.save(p.P, qs)
    print('row 23 turned over; rows 19 and 23 are now different drawings')


if __name__ == '__main__':
    main()
