#!/usr/bin/env python3
"""Batch 872 part five: the last explanations that only restated their answer."""
import json
import sys

sys.path.insert(0, 'audit')
from figcount import key_number, lines_of, regions

P = 'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'
D = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    for q in d:
        if 'parts' not in q['q']['en']:
            continue
        segs = lines_of(q.get('fig', ''))
        xs = sorted({round(p[0], 3) for s in segs for p in s})
        ys = sorted({round(p[1], 3) for s in segs for p in s})
        m, n = len(xs) - 1, len(ys) - 1
        r = regions(segs)
        if r != key_number(q):
            continue
        if m * n == r and m > 1 and n > 1:
            q['explanation'] = {
                'en': (f'The lines run right across the figure, so it is a grid of {m} columns and {n} rows of '
                       f'pieces. Counting the pieces row by row gives {m} × {n} = {r}.'),
                'as': (f'ৰেখাবোৰ চিত্ৰখনৰ মাজেৰে গৈছে, গতিকে ই {m} স্তম্ভ আৰু {n} শাৰীৰ জাল। শাৰী শাৰীকৈ '
                       f'গণনা কৰিলে {m} × {n} = {r} টা টুকুৰা পোৱা যায়।')}
        else:
            q['explanation'] = {
                'en': (f'The lines meet at {len({p for s in segs for p in s})} points and cut the figure into '
                       f'separate closed pieces. Counting each piece once, the figure is divided into {r} parts.'),
                'as': (f'ৰেখাবোৰে {len({p for s in segs for p in s})} টা বিন্দুত লগ লাগি চিত্ৰখনক সুকীয়া '
                       f'বন্ধ টুকুৰাত ভাগ কৰিছে। প্ৰতিটো টুকুৰা এটাবাৰকৈ গণিলে চিত্ৰখন {r} ভাগত বিভক্ত।')}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)

    d = json.load(open(D, encoding='utf8'))
    for q in d:
        if 'rectangle' in q['q']['en'].lower() and 'grid' in q['q']['en'].lower():
            q['explanation'] = {
                'en': ('A 2 by 3 grid has 3 vertical and 4 horizontal lines. Every rectangle is fixed by two '
                       'vertical and two horizontal lines, so the count is C(3,2) × C(4,2) = 3 × 6 = 18.'),
                'as': ('2×3 জাল এখনত 3 টা উলম্ব আৰু 4 টা অনুভূমিক ৰেখা থাকে। প্ৰতিটো আয়তৰ বাবে দুটা উলম্ব আৰু '
                       'দুটা অনুভূমিক ৰেখা বাছি ল\'ব লাগে, গতিকে C(3,2) × C(4,2) = 3 × 6 = 18 টা আয়ত।')}
    json.dump(d, open(D, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print('last explanations rewritten')


if __name__ == '__main__':
    main()
