#!/usr/bin/env python3
"""Batch 872 part two: rebuild the explanations of the counting-figure banks from the figure itself.

Only rows whose answer can be read off the drawing are rewritten: triangles, squares, rectangles, a triangle plus
square total, and straight lines (where the count is the number of distinct straight lines, collinear pieces merged).
The 24 "how many cubes" rows are left alone - their drawings are flat outlines that carry no cube information, so
no honest explanation can be derived from them and they stay on the open list.
"""
import itertools
import json
import math
import sys

sys.path.insert(0, 'audit')
from figcount import collinear, count, covered, key_number, kind_of, lines_of, off_line, points_of

BANKS = [
    'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
]


def distinct_lines(segs):
    groups = []
    for a, b in segs:
        for g in groups:
            if off_line(a, *g[0]) < 0.05 and off_line(b, *g[0]) < 0.05:
                g.append((a, b))
                break
        else:
            groups.append([(a, b)])
    return len(groups)


def triangle_ladder(segs):
    tris = []
    for a, b, c in itertools.combinations(points_of(segs), 3):
        if collinear(a, b, c):
            continue
        if covered(a, b, segs) and covered(b, c, segs) and covered(c, a, segs):
            tris.append(abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2)
    tris.sort()
    sizes = []
    for area in tris:
        if sizes and abs(area - sizes[-1][0]) < 1.5:
            sizes[-1][1] += 1
        else:
            sizes.append([area, 1])
    return [k for _, k in sizes]


def grid_of(segs):
    xs = sorted({round(p[0], 3) for s in segs for p in s})
    ys = sorted({round(p[1], 3) for s in segs for p in s})
    return len(xs) - 1, len(ys) - 1


def main():
    total = 0
    left = 0
    for path in BANKS:
        d = json.load(open(path, encoding='utf8'))
        n = 0
        for q in d:
            segs = lines_of(q.get('fig', ''))
            kind = kind_of(q['q']['en'])
            want = key_number(q)
            if not segs or want is None or kind == 'cubes':
                left += kind == 'cubes'
                continue
            if ' and ' in q['q']['en']:
                c = count(segs)
                en = (f'The figure holds {c["triangles"]} triangles and {c["squares"]} squares; adding the two '
                      f'gives {c["triangles"] + c["squares"]}.')
                as_ = (f'চিত্ৰখনত {c["triangles"]} টা ত্ৰিভুজ আৰু {c["squares"]} টা বৰ্গ আছে; দুয়োটা যোগ কৰিলে '
                       f'{c["triangles"] + c["squares"]} হয়।')
            elif kind == 'triangles':
                ladder = ', '.join(str(k) for k in triangle_ladder(segs))
                en = (f'Every triangle whose three sides are drawn is counted once, including the ones whose sides '
                      f'run through several pieces. Counting by size, smallest first: {ladder} - the total is '
                      f'{want}.')
                as_ = (f'যি ত্ৰিভুজৰ তিনিওটা বাহু অঁকা আছে সেয়া এটাবাৰকৈ গণনা কৰা হয়; বাহু কেবাটাও খণ্ডৰ পৰাও '
                       f'হ\'ব পাৰে। আকাৰ অনুসৰি সৰুৰ পৰা: {ladder} - মুঠ {want} টা।')
            elif kind == 'squares':
                m, n2 = grid_of(segs)
                steps = [(k, (m - k + 1) * (n2 - k + 1)) for k in range(1, min(m, n2) + 1)]
                ladder = '; '.join(f'side {k}: {m - k + 1} × {n2 - k + 1} = {c}' for k, c in steps)
                en = (f'The figure is a grid of {m} columns and {n2} rows of unit squares, so every square side is '
                      f'a whole number of cells. {ladder}. The total is {want}.')
                as_ = (f'চিত্ৰখন {m} স্তম্ভ আৰু {n2} শাৰীৰ একক বৰ্গৰ জাল, গতিকে প্ৰতিটো বৰ্গৰ বাহুই পূৰ্ণ '
                       f'কোঠালিৰ জোখ। {ladder}। মুঠ {want} টা।')
            elif kind == 'rectangles':
                m, n2 = grid_of(segs)
                v, h = m + 1, n2 + 1
                en = (f'The figure has {v} vertical and {h} horizontal lines. Every rectangle is fixed by two '
                      f'vertical and two horizontal lines, so the count is C({v},2) × C({h},2) = '
                      f'{v * (v - 1) // 2} × {h * (h - 1) // 2} = {want}.')
                as_ = (f'চিত্ৰখনত {v} টা উলম্ব আৰু {h} টা অনুভূমিক ৰেখা আছে। প্ৰতিটো আয়ত দুটা উলম্ব আৰু দুটা '
                       f'অনুভূমিক ৰেখাই নিৰ্ধাৰণ কৰে, গতিকে C({v},2) × C({h},2) = {want}।')
            elif kind == 'straight line':
                pieces, lines = len(segs), distinct_lines(segs)
                en = (f'The drawing has {pieces} line pieces, but pieces that lie on the same straight line count '
                      f'as one, so the figure has {lines} straight lines.')
                as_ = (f'চিত্ৰখনত {pieces} টা ৰেখাখণ্ড আছে, কিন্তু একে সৰল ৰেখাত পৰা খণ্ডবোৰ এটাহে, গতিকে '
                       f'চিত্ৰখনত {lines} টা সৰল ৰেখা আছে।')
            else:
                continue
            q['explanation'] = {'en': en, 'as': as_}
            n += 1
        if n:
            json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        total += n
        print(f'{path.split("data/exams/")[-1]}: {n} explanations rebuilt')
    print(f'total {total} explanations; {left} cube rows left for a later pass')


if __name__ == '__main__':
    main()
