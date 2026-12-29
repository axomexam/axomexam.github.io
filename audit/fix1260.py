#!/usr/bin/env python3
"""Batch 1260, RRB NTPC blood relations: 72 rows explained.

Every row carried one short sentence that repeated the stem, which the gate reports as a stem repeat under
35 words. Each row now states the rule that chains the relations, names what mistake produces each wrong
option, and ends with a check line, in English and Assamese. The key repairs sit in patch1260.py.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import reasons_1260a
import reasons_1260b
import reasons_1260c

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/blood-relations/question-001.json'
ROWS = {}
for mod in (reasons_1260a, reasons_1260b, reasons_1260c):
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
