#!/usr/bin/env python3
"""Batch 1250, RRB NTPC decimals and fractions: 71 rows reasoned and one key corrected.

Every row carried a bare one-line working such as '3 ÷ 4 = 0.75', which the gate reports as a
stem repeat under 35 words. Each row now states the method, works it, says what error would
produce each of the three wrong options, and closes with a check line.

One key was wrong and is moved: at row 13 the least of 5/6, 7/9 and 11/15 is 11/15, because
11/15 = 0.7333 is below 7/9 = 0.7778 and 5/6 = 0.8333. The key sat on 7/9.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
from reasons_1250 import ROWS

P = 'data/exams/rrb-ntpc/mathematics/decimals-fractions/question-001.json'

# row -> (old correct index, new correct index)
KEY_FIX = {13: (3, 1)}

# rows 11 to 13 printed their candidates in the stem; the candidates move into the options
STEM_FIX = {
    11: ('Which of the following fractions is greater than 3/5?',
         'তলৰ কোনটো ভগ্নাংশ 3/5 তকৈ ডাঙৰ?'),
    12: ('Which of the following fractions is the greatest?',
         'তলৰ কোনটো ভগ্নাংশ আটাইতকৈ ডাঙৰ?'),
    13: ('Which of the following fractions is the least?',
         'তলৰ কোনটো ভগ্নাংশ আটাইতকৈ সৰু?'),
}
OPT_SWAP = {
    11: {'3/5': '1/2', 'both equal': '1/4', 'cannot be compared': '9/20'},
    12: {'all equal': '1/2'},
    13: {'all equal': '3/4'},
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in KEY_FIX.items():
        if qs[i]['correct'] == old:
            qs[i]['correct'] = new
        elif qs[i]['correct'] != new:
            raise SystemExit(f'row {i}: key is {qs[i]["correct"]}, expected {old} or {new}')

    for i, (en, as_) in STEM_FIX.items():
        qs[i]['q'] = {'en': en, 'as': as_}
    for i, swaps in OPT_SWAP.items():
        for o in qs[i]['options']:
            text = o['en'].strip()
            if text in swaps:
                new = swaps[text]
                o['en'] = new
                o['as'] = new

    for i, q in enumerate(qs):
        rule_en, rule_as, why, check_en, check_as = ROWS[i]
        key = q['options'][q['correct']]['en'].strip()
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
    print(f'wrote {len(qs)} rows, moved {len(KEY_FIX)} key')


if __name__ == '__main__':
    main()
