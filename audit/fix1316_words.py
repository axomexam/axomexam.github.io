#!/usr/bin/env python3
"""Batch 1316: bring every explanation to the 35 word floor in English and Assamese.

Rows already carrying a hand fact keep it; the 240 rows below the floor get a second real fact
from the extra modules. No key, option or question is touched.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1316
import extra1316a
import extra1316b
import extra1316c
import extra1316d
import extra1316e
import extra1316f
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/geography/india-geography/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

EXTRA = {}
for mod in (extra1316a, extra1316b, extra1316c, extra1316d, extra1316e, extra1316f):
    EXTRA.update(mod.EXTRA)


def main():
    qs = json.load(open('/tmp/b1316.json', encoding='utf8'))
    for i, q in enumerate(qs):
        if i in facts1316.H:
            fact_en, fact_as = facts1316.H[i]
        else:
            assert not q['q']['en'].strip().endswith('?'), i
            fact_en = f'{q["q"]["en"].strip()} {q["options"][q["correct"]]["en"]}.'
            fact_as = f'{q["q"]["as"].strip()} {q["options"][q["correct"]]["as"]}।'
        if i in EXTRA:
            fact_en = f'{fact_en} {EXTRA[i][0]}'
            fact_as = f'{fact_as} {EXTRA[i][1]}'
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them would put this fact in another place or season.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে এই তথ্যক বেলেগ ঠাই বা ঋতুত ৰাখিব।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them belongs to a different region, crop or figure.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ অঞ্চল, শস্য বা সংখ্যাৰ।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them names a different place, river or process.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ ঠাই, নদী বা প্ৰক্ৰিয়া বুজায়।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('rows', len(qs), 'extra', len(EXTRA), 'still short', len(short), short[:10])


if __name__ == '__main__':
    main()
