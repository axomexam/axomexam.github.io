#!/usr/bin/env python3
"""Batch 1290, DHS/DME assertion-reason: rewrite the Assamese explanation of all 80 rows.

The English explanations already passed every gate and are left untouched. The Assamese text of 40
rows was a one-clause stub of the English, so each row now carries its own verdict sentence, the
group's reasoned paragraph and a check line. Keys, stems and options were read and stood, so the
writer only asserts the verdict each key states and never moves it.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1290
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/assertion-reason/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

VERDICT = {
    'Both A and R are true and R is the correct explanation of A': 0,
    'Both A and R are true but R is not the correct explanation of A': 1,
    'A is true but R is false': 2,
    'A is false but R is true': 3,
}


def main():
    base = '/tmp/b1290.json' if os.path.exists('/tmp/b1290.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        key = ' '.join(q['options'][q['correct']]['en'].split())
        v = VERDICT.get(key)
        if v is None:
            raise SystemExit(f'row {i}: unknown key text {key!r}')
        if v != i % 4:
            raise SystemExit(f'row {i}: key is type {v} but sits at slot {i % 4}')
        g = facts1290.GROUPS[i // 4]
        as_ = f"{facts1290.OPEN[v]} {g['core']} পৰীক্ষা: {g['chk']}।"
        q['explanation']['as'] = as_.translate(ASSAMESE_DIGITS)

    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
