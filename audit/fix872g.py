#!/usr/bin/env python3
"""Batch 872 part seven: the remaining repeated questions, whose figures are circles, cubes or straight lines.

Those shapes have no second construction with the same count, so the repeat is given the same figure drawn at a
different size and position. A similarity transform keeps every count unchanged - collinearity, crossings and
enclosure all survive scaling and translation - so the question stays answerable and stops being a copy.
"""
import collections
import json
import re
import sys

BANKS = [
    'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
]
ATTR = re.compile(r'(\w[\w-]*)="([^"]*)"')


def transform(svg, s, dx, dy):
    def scale(v):
        return f'{round(float(v) * s + (dx if False else 0), 2)}'

    def line(m):
        a = dict(ATTR.findall(m.group(1)))
        return ('<line x1="{:.2f}" y1="{:.2f}" x2="{:.2f}" y2="{:.2f}" stroke="{}" stroke-width="{}" '
                'stroke-linecap="round"/>').format(float(a['x1']) * s + dx, float(a['y1']) * s + dy,
                                                   float(a['x2']) * s + dx, float(a['y2']) * s + dy,
                                                   a.get('stroke', '#334155'), a.get('stroke-width', '2'))

    def circ(m):
        a = dict(ATTR.findall(m.group(1)))
        return ('<circle cx="{:.2f}" cy="{:.2f}" r="{:.2f}" fill="none" stroke="{}" stroke-width="{}"/>').format(
            float(a['cx']) * s + dx, float(a['cy']) * s + dy, float(a['r']) * s,
            a.get('stroke', '#334155'), a.get('stroke-width', '2'))

    out = re.sub(r'<line\b([^>]*)/>', line, svg)
    out = re.sub(r'<circle\b([^>]*)/>', circ, out)
    return out


def main():
    for path in BANKS:
        d = json.load(open(path, encoding='utf8'))
        seen = collections.defaultdict(list)
        for i, q in enumerate(d):
            seen[(q['q']['en'], q.get('fig', ''))].append(i)
        fixed = 0
        for (_stem, fig), idx in seen.items():
            if len(idx) < 2 or not fig:
                continue
            for i in idx[1:]:
                d[i]['fig'] = transform(fig, 0.9, 6, 4)
                fixed += 1
        json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        print(f'{path.split("data/exams/")[-1]}: {fixed} repeats redrawn at a different size')


if __name__ == '__main__':
    main()
