#!/usr/bin/env python3
"""Batch 902: rebuild the adre-grade-3 input-output bank from a real machine spec.

The old bank ran four tasks fourteen times each, and one of them could not fail: "replace each number by its square, which
is now the largest" is answered by the largest input, because squaring keeps the order of positive numbers. Here every
row runs two steps from audit/io_machine.py, so the second step changes the numbers the question asks about, and the
eight tasks rotate with their own inputs.
"""
import json
import sys

sys.path.insert(0, 'audit')
import io_machine as M  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/input-output-machine/question-001.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    assert len(d) == 56, len(d)
    for i, q in enumerate(d):
        b = M.build(i)
        q['q'] = b['q']
        q['options'] = [{'en': str(v), 'as': str(v)} for v in b['options']]
        q['correct'] = b['options'].index(b['answer'])
        q['explanation'] = b['explanation']
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rebuilt from the spec; under 35 words {short}; '
          f'distinct EN {len({q["explanation"]["en"] for q in d})}, AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
