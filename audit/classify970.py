#!/usr/bin/env python3
"""Batch 970: check the odd-one-out keys of the figure classification bank from the drawings.

The picture holds four numbered figures. The bank's promise is that three of them are the same drawing
and one is not, so the checker reads each of the four as a set of strokes and fills, brings it to its
own bounding box, and compares the four normalised readings. The key must be the figure that stands
alone; if two figures stand alone, or the odd figure is not the key, the row fails.
"""
import collections
import json
import re
import sys

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
TAG = re.compile(r'<(polygon|circle|rect|line|path)\b([^>]*)>')
NUM = re.compile(r'-?\d+\.?\d*')


def attr(tag, name):
    m = re.search(r'%s="([^"]*)"' % name, tag)
    return m.group(1) if m else None


def elements(svg):
    out = []
    for m in TAG.finditer(svg):
        kind, tag = m.group(1), m.group(2)
        fill = attr(tag, 'fill') or 'none'
        dark = fill not in ('none', '#ffffff', '')
        if kind == 'polygon':
            pts = [tuple(float(v) for v in p.split(',')) for p in attr(tag, 'points').split()]
            out.append(('poly', pts, dark))
        elif kind == 'circle':
            c = (float(attr(tag, 'cx')), float(attr(tag, 'cy')))
            out.append(('circle', [c, float(attr(tag, 'r'))], dark))
        elif kind == 'rect':
            x, y = float(attr(tag, 'x')), float(attr(tag, 'y'))
            w, h = float(attr(tag, 'width')), float(attr(tag, 'height'))
            if x < 5 and w > 150:
                continue
            out.append(('poly', [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], dark))
        elif kind == 'line':
            out.append(('line', [(float(attr(tag, 'x1')), float(attr(tag, 'y1'))),
                                 (float(attr(tag, 'x2')), float(attr(tag, 'y2')))], dark))
        else:
            pts, arc = [], False
            for cmd, args in re.findall(r'([MLAZ])([^MLAZ]*)', attr(tag, 'd')):
                v = [float(x) for x in NUM.findall(args)]
                if cmd in ('M', 'L'):
                    pts.extend((v[i], v[i + 1]) for i in range(0, len(v) - 1, 2))
                elif cmd == 'A':
                    arc = True
                    pts.append((v[-2], v[-1]))
            out.append(('path', pts, dark, arc))
    return out


def points_of(items):
    pts = []
    for item in items:
        if item[0] == 'circle':
            pts.append(item[1][0])
        else:
            pts.extend(item[1])
    return pts


def signature(items):
    pts = points_of(items)
    if not pts:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ox, oy = min(xs), min(ys)
    sc = max(max(xs) - ox, max(ys) - oy) or 1.0

    def n(p):
        return (round((p[0] - ox) / sc, 2), round((p[1] - oy) / sc, 2))

    sig = []
    for item in items:
        kind, val, dark = item[0], item[1], item[2]
        arc = item[3] if len(item) > 3 else False
        if kind == 'circle':
            sig.append(('c', n(val[0]), round(val[1] / sc, 2), dark))
        else:
            sig.append((('open' if kind == 'path' else kind[0]), tuple(n(p) for p in val), dark,
                        arc))
    return tuple(sorted(str(x) for x in sig))


def picture(svg):
    body = svg.split('</rect>', 1)[-1] if '</rect>' in svg else svg
    body = re.sub(r'<rect x="2" y="2"[^>]*/>', '', svg)
    quads = {1: [], 2: [], 3: [], 4: []}
    for e in elements(body):
        x, y = points_of([e])[0]
        quads[(1 if x < 100 else 2) if y < 80 else (3 if x < 100 else 4)].append(e)
    return {k: signature(v) for k, v in quads.items()}


def label(opt):
    return re.sub(r'<[^>]+>', '', opt['fig']).strip()


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, noodd = [], []
    for i, q in enumerate(qs):
        sigs = picture(q['fig'])
        groups = collections.Counter(sigs.values())
        odd = [k for k, s in sigs.items() if groups[s] == 1]
        want = int(label(q['options'][q['correct']]))
        if len(odd) != 1:
            noodd.append((i, want, sorted(odd), dict(groups.items())))
        elif odd[0] != want:
            bad.append((i, want, odd[0]))
    print('questions        :', len(qs))
    print('no single odd one:', len(noodd), [(r[0], r[1], r[2]) for r in noodd])
    print('key not the odd  :', len(bad), bad)
    print('RESULT:', 'PASS' if not bad and not noodd else 'FAIL')


if __name__ == '__main__':
    main()
