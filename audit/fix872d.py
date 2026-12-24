#!/usr/bin/env python3
"""Batch 872 part four: the 24 "how many cubes" rows.

Their figures are flat outlines that carry no cube information at all, so the key could not be checked and no
explanation could be written. Each is now drawn as a real isometric block: the block is factorised into length,
width and height, the three visible faces are ruled into unit cubes, and the count follows from the block itself.
"""
import json
import math
import sys

sys.path.insert(0, 'audit')
from figcount import key_number

FRAME = ('<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" '
         'stroke-width="1.4"/>')
LINE = ('<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#334155" stroke-width="1.6" '
        'stroke-linecap="round"/>')
COS, SIN = math.cos(math.pi / 6), math.sin(math.pi / 6)


def factor(n):
    """The most cube-like box that holds n cubes: factors as close together as possible."""
    best = (n, 1, 1)
    for a in range(2, int(n ** 0.5) + 1):
        if n % a:
            continue
        rest = n // a
        for b in range(2, int(rest ** 0.5) + 1):
            if rest % b == 0:
                c = rest // b
                triple = tuple(sorted((a, b, c)))
                if max(triple) < max(best):
                    best = triple
    return best


def block_figure(a, b, c):
    scale = min(34, 110 / max(a + b, 1), 90 / max(a + b + 2 * c, 1))
    ox, oy = 85, 40 + c * scale * 0.5

    def proj(x, y, z):
        return (ox + (x - y) * COS * scale, oy + (x + y) * SIN * scale - z * scale)

    lines = []
    for z in (0, c):                                  # top and bottom rims
        for (x0, y0), (x1, y1) in (((0, 0), (a, 0)), ((a, 0), (a, b)), ((a, b), (0, b)), ((0, b), (0, 0))):
            lines.append((proj(x0, y0, z), proj(x1, y1, z)))
    for x, y in ((0, 0), (a, 0), (a, b), (0, b)):     # vertical edges
        lines.append((proj(x, y, 0), proj(x, y, c)))
    for i in range(1, a):                             # rulings on the two visible side faces
        lines.append((proj(i, 0, 0), proj(i, 0, c)))
        lines.append((proj(i, 0, c), proj(i, b, c)))
    for j in range(1, b):
        lines.append((proj(0, j, 0), proj(0, j, c)))
        lines.append((proj(0, j, c), proj(a, j, c)))
    for k in range(1, c):
        lines.append((proj(0, 0, k), proj(a, 0, k)))
        lines.append((proj(0, 0, k), proj(0, b, k)))
    body = ''.join(LINE.format(x1=round(p[0], 1), y1=round(p[1], 1), x2=round(q[0], 1), y2=round(q[1], 1))
                   for p, q in lines)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            + FRAME + body + '</svg>')


def main():
    banks = ('data/exams/assam-police/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
             'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
             'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json')
    done = 0
    for path in banks:
        d = json.load(open(path, encoding='utf8'))
        for i, q in enumerate(d):
            if 'cube' not in q['q']['en'].lower():
                continue
            n = key_number(q)
            a, b, c = factor(n)
            if a * b * c != n:
                print(f'  {path.split("/")[3]} [{i}] {n} does not factor into a box, left alone')
                continue
            q['fig'] = block_figure(a, b, c)
            q['explanation'] = {
                'en': (f'The figure is a single stack {a} cubes long, {b} wide and {c} high, and the lines on its '
                       f'three visible faces mark every unit cube. The block holds {a} × {b} × {c} = {n} cubes, '
                       f'counting the cubes that are hidden inside.'),
                'as': (f'চিত্ৰখন {a} টা দীঘল, {b} টা বহল আৰু {c} টা ওখ একাষৰীয়া স্তূপ; তাৰ তিনিওটা দেখা '
                       f'পৃষ্ঠৰ ৰেখাই প্ৰতিটো একক ঘনক দেখুৱায়। ভিতৰত লুকাই থকা ঘনকবোৰ ধৰি মুঠ '
                       f'{a} × {b} × {c} = {n} টা ঘনক।')}
            done += 1
        json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{done} cube figures drawn as real blocks')


if __name__ == '__main__':
    main()
