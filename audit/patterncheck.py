#!/usr/bin/env python3
"""Check pattern completion keys by reading the grid and replaying its repeat.

The figure is a grid of framed cells, one of them empty and marked with a question mark. The checker reads
the drawing in every cell: a polygon with its corner angles, a circle with its radius, a pair of crossed
lines, or a shaded half disc with the direction it bulges. It then looks for the step that carries one cell
to the cell that repeats it, either along a row, down a column or along a diagonal, fills the empty cell
from that step, and compares the result with the four options. A sound row has exactly one matching option
and it is the key.

Usage: patterncheck.py <data file>
"""
import json
import math
import re
import sys

NUM = r'(-?\d+(?:\.\d+)?)'
STEPS = [(0, 1), (0, 2), (0, 3), (1, 0), (2, 0), (3, 0),
         (1, 1), (1, 2), (2, 1), (-1, 1), (1, -1), (-1, 2), (2, -1), (-1, -1), (-1, -2), (-2, -1)]


def cells(svg):
    frames = [(m.start(), float(m.group(1)), float(m.group(2))) for m in
              re.finditer(rf'<rect x="{NUM}" y="{NUM}" width="96" height="96" rx="8"', svg)]
    out = []
    for i, (pos, x, y) in enumerate(frames):
        end = frames[i + 1][0] if i + 1 < len(frames) else len(svg)
        out.append(((x, y), figure(svg[pos:end])))
    return out


def figure(body):
    poly = re.search(r'<polygon[^>]*points="([^"]+)"', body)
    if poly:
        pts = [tuple(float(v) for v in p.split(',')) for p in poly.group(1).split()]
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        ang = tuple(sorted(round(math.degrees(math.atan2(p[1] - cy, p[0] - cx)) % 360) for p in pts))
        return ('polygon', len(pts), ang)
    circ = re.search(rf'<circle[^>]*r="{NUM}"', body)
    if circ:
        return ('circle', round(float(circ.group(1)), 1))
    arc = re.search(rf'<path[^>]*d="M {NUM} {NUM} A {NUM} {NUM} {NUM} {NUM} {NUM} {NUM} {NUM}', body)
    if arc:
        x1, y1, rx, ry, xrot, laf, sweep, x2, y2 = (float(v) for v in arc.groups())
        chord = math.degrees(math.atan2(y2 - y1, x2 - x1))
        return ('half disc', round((chord - 90 if sweep == 1 else chord + 90) % 360, 1))
    lines = re.findall(rf'<line[^>]*x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"', body)
    if lines:
        angs = tuple(sorted(round(math.degrees(math.atan2(float(l[3]) - float(l[1]),
                                                         float(l[2]) - float(l[0]))) % 180)
                            for l in lines))
        return ('cross' if len(lines) == 2 else 'line', angs)
    if re.search(r'<text[^>]*>\s*\?\s*</text>', body):
        return ('empty', None)
    return ('blank', None)


def grid(cs):
    ys = sorted({y for (x, y), f in cs})
    xs = sorted({x for (x, y), f in cs})
    g = {}
    for (x, y), f in cs:
        g[(ys.index(y), xs.index(x))] = f
    return g, len(ys), len(xs)


def main():
    path = sys.argv[1]
    data = json.load(open(path, encoding='utf8'))
    good, bad = 0, []
    for i, row in enumerate(data):
        g, rows, cols = grid(cells(row['fig']))
        empty = [k for k, v in g.items() if v[0] == 'empty']
        if len(empty) != 1:
            bad.append((i, row['correct'], [], 'no single empty cell'))
            continue
        e = empty[0]
        found = {}
        for dr, dc in STEPS:
            pairs = 0
            ok = True
            for (r, c), f in g.items():
                if f[0] in ('empty', 'blank'):
                    continue
                q = (r + dr, c + dc)
                if q in g and g[q][0] not in ('empty', 'blank'):
                    pairs += 1
                    if g[q] != f:
                        ok = False
                        break
            if not ok or pairs < 2:
                continue
            for src, dst in (((e[0] - dr, e[1] - dc), (dr, dc)), ((e[0] + dr, e[1] + dc), (-dr, -dc))):
                if src in g and g[src][0] not in ('empty', 'blank'):
                    found[(dr, dc)] = g[src]
        want = None
        if found:
            answers = set(found.values())
            if len(answers) == 1:
                want = answers.pop()
        cand = [j for j, o in enumerate(row['options']) if figure(o['fig']) == want]
        if cand == [row['correct']]:
            good += 1
        else:
            bad.append((i, row['correct'], cand, f'steps {sorted(found)} want {want}'))
    print(f'{path}\n  rows {len(data)}  the grid rule picks exactly the key: {good}')
    for i, key, cand, note in bad:
        print(f'  row {i}: key {key}, matching options {cand}, {note}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
