#!/usr/bin/env python3
"""Batch 1259, RRB NTPC surds and indices: 71 rows explained.

Every row carried a bare line such as '2^5 = 32', which the gate reports as a stem repeat under 35 words.
Each row now states the rule, works it, says what mistake produces each wrong option, and ends with a check
line, in English and Assamese. All 71 keys were recomputed and every one stands, so no key moved.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import reasons_1259a
import reasons_1259b
import reasons_1259c

P = 'data/exams/rrb-ntpc/mathematics/surds-indices/question-001.json'
ROWS = {}
for mod in (reasons_1259a, reasons_1259b, reasons_1259c):
    ROWS.update(mod.ROWS)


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
    print(f'wrote {len(qs)} rows')


if __name__ == '__main__':
    main()
