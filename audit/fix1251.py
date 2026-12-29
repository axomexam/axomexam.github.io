#!/usr/bin/env python3
"""Batch 1251, RRB NTPC LCM and HCF: 71 rows reasoned and one key corrected.

Every row carried a bare one-line working such as '12 = 2² × 3 and 18 = 2 × 3², so 36', which the
gate reports as a stem repeat under 35 words. Each row now states the method, works it, says what
error would produce each of the three wrong options, and closes with a check line.

One key was wrong and is moved: at row 61 the LCM of 0.25, 0.5 and 0.75 is 1.5, because 1.5 is the
first number that all three divide (1.5 ÷ 0.25 = 6, 1.5 ÷ 0.5 = 3, 1.5 ÷ 0.75 = 2). The key sat on
0.75, which 0.5 does not divide.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
from reasons_1251 import ROWS

P = 'data/exams/rrb-ntpc/mathematics/lcm-hcf/question-001.json'

# row -> (old correct index, new correct index)
KEY_FIX = {61: (3, 0)}

UNITS = (' minutes', ' seconds', ' cm', ' rupees')


def reason(why, text):
    """options carry units, the reason table keys on the bare number"""
    if text in why:
        return why[text]
    for unit in UNITS:
        if text.endswith(unit) and text[: -len(unit)] in why:
            return why[text[: -len(unit)]]
    raise KeyError(f'no reason for option {text!r}')


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in KEY_FIX.items():
        if qs[i]['correct'] == old:
            qs[i]['correct'] = new
        elif qs[i]['correct'] != new:
            raise SystemExit(f'row {i}: key is {qs[i]["correct"]}, expected {old} or {new}')

    for i, q in enumerate(qs):
        rule_en, rule_as, why, check_en, check_as = ROWS[i]
        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en = [rule_en]
        as_ = [rule_as]
        for w in wrong:
            w_en, w_as = reason(why, w)
            en.append(f"'{w}' is not the answer: {w_en}.")
            as_.append(f"'{w}' উত্তৰ নহয়: {w_as}।")
        en.append(check_en)
        as_.append(check_as)
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
    render.save(P, qs)
    print(f'wrote {len(qs)} rows, moved {len(KEY_FIX)} key')


if __name__ == '__main__':
    main()
