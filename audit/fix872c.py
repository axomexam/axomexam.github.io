#!/usr/bin/env python3
"""Batch 872 part three: the circles questions and the one region question that had no usable figure.

  * 15 "how many circles" questions (rrb-ntpc 51-59, adre-grade-4 31-36) carried no figure at all, so nothing could
    be counted; each now draws exactly as many circles as the key names.
  * adre-grade-4 42 asks "into how many parts is the figure divided" and keys 6, but its three bare lines divide
    nothing (0 parts); it is redrawn as a triangle with its three medians, which really does cut 6 parts.

Region counts use Euler's bounded-face count E - V + C, which matches the other five region keys in that bank
(4, 9, 3, 4, 16).
"""
import json
import sys

sys.path.insert(0, 'audit')
from figcount import key_number, lines_of, regions

FRAME = ('<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" '
         'stroke-width="1.4"/>')
CIRC = ('<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#334155" stroke-width="2"/>')
LINE = ('<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#334155" stroke-width="2" '
        'stroke-linecap="round"/>')


def circle_figure(k):
    cols = min(k, 3)
    rows = (k + cols - 1) // cols
    r = min(24.0, 150 / (2 * cols + 1), 120 / (2 * rows + 1))
    out = [FRAME]
    for i in range(k):
        c, rw = i % cols, i // cols
        cx = 85 + (c - (cols - 1) / 2) * 2.4 * r
        cy = 70 + (rw - (rows - 1) / 2) * 2.4 * r
        out.append(CIRC.format(cx=round(cx, 2), cy=round(cy, 2), r=round(r, 2)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            + ''.join(out) + '</svg>')


def median_triangle():
    lines = [((85, 20), (20, 120)), ((85, 20), (150, 120)), ((20, 120), (150, 120))]
    lines += [((85, 20), (85, 120)), ((20, 120), (117.5, 70)), ((150, 120), (52.5, 70))]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            + FRAME + ''.join(LINE.format(x1=a[0], y1=a[1], x2=b[0], y2=b[1]) for a, b in lines) + '</svg>')


def main():
    n_circ = 0
    for path in ('data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/counting-figures/question-001.json',
                 'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'):
        d = json.load(open(path, encoding='utf8'))
        for i, q in enumerate(d):
            if 'circle' not in q['q']['en'].lower():
                continue
            k = key_number(q)
            q['fig'] = circle_figure(k)
            q['explanation'] = {
                'en': (f'Each circle in the figure is a separate closed curve, and there are {k} of them. '
                       f'Counting them one by one gives {k}.'),
                'as': (f'চিত্ৰখনৰ প্ৰতিটো বৃত্ত এটা সুকীয়া বন্ধ ৰেখা, আৰু এনে {k} টা আছে। এটা এটাকৈ গণনা কৰিলে '
                       f'{k} টা পোৱা যায়।')}
            n_circ += 1
        json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    p = 'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'
    d = json.load(open(p, encoding='utf8'))
    for i, q in enumerate(d):
        if 'parts' not in q['q']['en']:
            continue
        segs = lines_of(q.get('fig', ''))
        if regions(segs) == key_number(q):
            continue
        q['fig'] = median_triangle()
        got = regions(lines_of(q['fig']))
        q['explanation'] = {
            'en': (f'The three medians of a triangle cross at one point and cut it into six parts: three small '
                   f'triangles round the middle and three quadrilaterals against the sides, so the figure is '
                   f'divided into {got} parts.'),
            'as': (f'ত্ৰিভুজৰ তিনিওটা মধ্যমা এটা বিন্দুত কটাকটি কৰি তাক ছয় ভাগত ভাগ কৰে: মাজত তিনিটা সৰু ত্ৰিভুজ '
                   f'আৰু বাহুৰ কাষত তিনিটা চতুৰ্ভুজ, গতিকে চিত্ৰখন {got} ভাগত বিভক্ত।')}
        print(f'region row {i}: redrawn, {got} parts, key {key_number(q)}')
    json.dump(d, open(p, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{n_circ} circle figures drawn')


if __name__ == '__main__':
    main()
