#!/usr/bin/env python3
"""Batch 1252, RRB NTPC number system: 71 rows reasoned, no key moved.

Every row carried a bare one-line working such as '3 ÷ 4 = 0.75' or '60 = 2² × 3 × 5', which the gate
reports as a stem repeat under 35 words. Each row now states the rule or fact, works it, says what
error would produce each of the three wrong options, and closes with a check line.

All 71 keys were recomputed (primality, factor counts, place value, divisibility, unit digits, trailing
zeros, Roman numerals, standard sums, squares and cubes, fraction and decimal conversions, multiples in
a range, sign rules, successor and predecessor) and every one stands; no key moved.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
from reasons_1252 import ROWS

P = 'data/exams/rrb-ntpc/mathematics/number-system/question-001.json'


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
    print(f'wrote {len(qs)} rows, no key moved')


if __name__ == '__main__':
    main()
