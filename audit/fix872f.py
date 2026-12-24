#!/usr/bin/env python3
"""Batch 872 part six: the repeated questions inside a single bank.

Three banks hold the same counting question twice - same stem, same figure, same key - so one of the pair tests
nothing new. The later copy is given a different figure that holds the same number of shapes, keeping its stem,
options and key, so the bank keeps its length and both questions stay answerable.
"""
import collections
import json
import sys

sys.path.insert(0, 'audit')
from figcount import count, key_number, kind_of, lines_of
from fix872 import candidates, explanation_triangles, svg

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
            seen[(q['q']['en'], q.get('fig', ''))].append(i)
        used = {q.get('fig', '') for q in d}
        fixed = 0
        for (stem, _fig), idx in seen.items():
            if len(idx) < 2:
                continue
            kind = kind_of(stem)
            if kind not in ('triangles', 'squares', 'rectangles'):
                continue
            target = key_number(d[idx[0]])
            for i in idx[1:]:
                for name, lines in candidates():
                    if count(lines)[kind] != target:
                        continue
                    fig = svg(lines)
                    if fig in used:
                        continue
                    d[i]['fig'] = fig
                    used.add(fig)
                    if kind == 'triangles':
                        en, as_ = explanation_triangles(lines_of(fig), target)
                        d[i]['explanation'] = {'en': en, 'as': as_}
                    fixed += 1
                    break
        json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        print(f'{path.split("data/exams/")[-1]}: {fixed} repeated questions given a fresh figure')


if __name__ == '__main__':
    main()
