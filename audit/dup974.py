#!/usr/bin/env python3
"""Batch 974: rows 19 and 23 arrived as the same drawing. Row 23 is mirrored left to right, in place,
which keeps its mirror relation and therefore its key, and makes it a different question (R59)."""
import json
import re

import render
import pattern974 as p

WIDE = 200.0


def flip_x(nums):
    out, take = [], True
    for i, n in enumerate(nums):
        out.append('%.2f' % (WIDE - float(n)) if take else n)
        take = not take
    return out


def redo(svg):
    def pairs(m):
        r"""
        Mirror the x of a coordinate pair list: points="x,y ..." or path "M x y ...".
        """
        body = m.group(2)
        nums = re.findall(r'-?\d+(?:\.\d+)?', body)
        nums = flip_x(nums)
        it = iter(nums)
        text = re.sub(r'-?\d+(?:\.\d+)?', lambda _: next(it), body)
        return m.group(1) + text + m.group(3)
    svg = re.sub(r'(points=")([^"]*)(")', pairs, svg)
    svg = re.sub(r'( d=")([^"]*)(")', pairs, svg)
    svg = re.sub(r'cx="([\d.]+)"', lambda m: 'cx="%.2f"' % (WIDE - float(m.group(1))), svg)
    svg = re.sub(r'x="([\d.]+)"([^>]*width="([\d.]+)")',
                 lambda m: 'x="%.2f"%s' % (WIDE - float(m.group(1)) - float(m.group(3)), m.group(2)), svg)
    return svg


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    q = qs[23]
    q['fig'] = redo(q['fig'])
    for o in q['options']:
        o['fig'] = redo(o['fig'])
    render.save(p.P, qs)
    print('row 23 mirrored left to right')


if __name__ == '__main__':
    main()
