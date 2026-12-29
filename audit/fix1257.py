#!/usr/bin/env python3
"""Batch 1257, RRB NTPC average: 75 rows reasoned, two wrong keys repaired.

Every row carried a bare one-line working such as '(5 + 10 + 15)/3 = 10', which the gate reports as a stem
repeat under 35 words. Each row now states the rule it uses, works it, says what mistake would produce
each of the three wrong options, and closes with a check line.

Two keys were wrong and are repaired by audit/patch1257.py:
  row 11 asked for the teacher's age: 31 x 16 - 30 x 15 = 46, but 56 was keyed;
  row 50 asked for the average of the factors of 28: 56 / 6 = 9.33, which no option held.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import reasons_1257a
import reasons_1257b
import reasons_1257c

P = 'data/exams/rrb-ntpc/mathematics/average/question-001.json'
ROWS = {}
for mod in (reasons_1257a, reasons_1257b, reasons_1257c):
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
    print(f'wrote {len(qs)} rows, rows 11 and 50 repaired')


if __name__ == '__main__':
    main()
