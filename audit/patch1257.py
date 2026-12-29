#!/usr/bin/env python3
"""Batch 1257 repairs.

Row 11: the 30 students hold 30 x 15 = 450 years and the 31 people hold 31 x 16 = 496, so the teacher is
46 years old. The key stood at "56 years", which is a slip of ten, while the right value 46 was already an
option. The option texts are rotated so that the key sits on 46 and 56 stays on as a distractor, which
keeps the keyed position and the answer spread unchanged.

Row 50: the factors of 28 are 1, 2, 4, 7, 14 and 28, which total 56 over six, so the average is 9.33. No
option held that value: 7, 9, 10 and 8 were offered and the key stood at 8. The keyed slot takes 9.33 and
8 stays as a distractor.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/mathematics/average/question-001.json'


def main():
    qs = json.load(open(P, encoding='utf8'))

    q = qs[11]
    texts = [('56 years', '56 বছৰ'), ('50 years', '50 বছৰ'), ('46 years', '46 বছৰ'), ('60 years', '60 বছৰ')]
    for opt, (en, as_) in zip(q['options'], texts):
        opt['en'] = en
        opt['as'] = as_
    assert q['options'][q['correct']]['en'] == '46 years'

    q = qs[50]
    q['options'][q['correct']]['en'] = '9.33'
    q['options'][q['correct']]['as'] = '9.33'

    render.save(P, qs)
    print('row 11 key now 46 years, row 50 key now 9.33')


if __name__ == '__main__':
    main()
