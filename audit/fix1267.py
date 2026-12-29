#!/usr/bin/env python3
"""Batch 1267, DHS/DME science, technology and environment: rewrite all 73 explanations and repair one option.

Row 37 offered both "28 February" and "The last day of February", and in a year that is not a leap year those are the
same day, so two options were true (R33). The distractor is now "29 February", which is the last day only in a leap
year, so the key is the only answer that holds every year.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data1267a
import data1267b
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/current-affairs/science-tech-environment/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
ROWS = dict(data1267a.ROWS)
ROWS.update(data1267b.ROWS)


def main():
    base = '/tmp/b1267.json' if os.path.exists('/tmp/b1267.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 73 or sorted(ROWS) != list(range(73)):
        raise SystemExit(f'row table does not cover the file: {len(qs)} rows, {len(ROWS)} entries')

    # row 37: two options described the same day, so the distractor moves to the leap-year date
    qs[37]['options'][1]['en'] = '29 February'
    qs[37]['options'][1]['as'] = '29 ফেব্ৰুৱাৰী'

    for i, q in enumerate(qs):
        row = ROWS[i]
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options, the row table has 3 reasons')

        en = [row['stmt'][0], row['why'][0]]
        as_ = [row['stmt'][1], row['why'][1]]
        for o, (why_en, why_as) in zip(wrong, row['wrong']):
            en.append(f"'{o}' is not the answer: {why_en}.")
            as_.append(f"'{o}' উত্তৰ নহয়: {why_as}।")
        en.append(f"Check: {row['stmt'][0]}")
        as_.append(f"পৰীক্ষা: {row['stmt'][1]}")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
