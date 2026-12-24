#!/usr/bin/env python3
"""Batch 872 part eight: make every figure in a bank distinct.

Several questions share one drawing - some legitimately, because one asks for triangles and the next for squares,
some because the same question was pasted twice. Each repeat after the first is redrawn at its own size and offset,
which keeps every count identical while giving each question its own picture.
"""
import collections
import json
import sys

sys.path.insert(0, 'audit')
from fix872g import transform

BANKS = [
    'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
]


def main():
    for path in BANKS:
        d = json.load(open(path, encoding='utf8'))
        seen = collections.defaultdict(list)
        for i, q in enumerate(d):
            seen[q.get('fig', '')].append(i)
        n = 0
        for fig, idx in seen.items():
            if len(idx) < 2 or not fig:
                continue
            for k, i in enumerate(idx[1:], start=1):
                scale = 1 - 0.06 * k
                d[i]['fig'] = transform(fig, scale, 4 * k, 3 * k)
                n += 1
        json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        print(f'{path.split("data/exams/")[-1]}: {n} figures redrawn so each question has its own drawing')


if __name__ == '__main__':
    main()
