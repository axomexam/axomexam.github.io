#!/usr/bin/env python3
"""Batch 1255, RRB NTPC ratio and proportion: 71 rows reasoned, one wrong key repaired.

Every row carried a bare one-line working such as '2/3 x 4/5 = 8/15' or '735/9 x 3 = 245', which the
gate reports as a stem repeat under 35 words. Each row now states the rule, works it, says what error
would produce each of the three wrong options, and closes with a check line.

All 71 keys were recomputed. Seventy stand; row 18 did not, because (4a + 5b) : (4a - 5b) with
a : b = 3 : 4 is 32k : 8k = 4 : 1 and the option set held no such value, so audit/patch1255.py rebuilt
its options with 4 : 1 as the key and the old 8 : 1 kept as a distractor.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
from reasons_1255 import ROWS

P = 'data/exams/rrb-ntpc/mathematics/ratio-proportion/question-001.json'


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(qs):
        rule_en, rule_as, why, check_en, check_as = ROWS[i]
        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en = [rule_en]
        as_ = [rule_as]
        for w in wrong:
            w_en, w_as = why[w]
            en.append(f"'{w}' is not the answer: {w_en}.")
            as_.append(f"'{w}' উত্তৰ নহয়: {w_as}।")
        en.append(check_en)
        as_.append(check_as)
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
    render.save(P, qs)
    print(f'wrote {len(qs)} rows, row 18 key repaired')


if __name__ == '__main__':
    main()
