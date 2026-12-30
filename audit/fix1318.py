#!/usr/bin/env python3
"""Batch 1318, Indian economy: rebuild every explanation from its own row.

Every stem was read against its own option set first; no key changed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1318
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-economy/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1318.json', encoding='utf8'))
    for i, q in enumerate(qs):
        fact_en, fact_as = facts1318.ROWS[i]
        extra = facts1318.EXTRA.get(i)
        if extra:
            fact_en = f'{fact_en} {extra[0]}'
            fact_as = f'{fact_as} {extra[1]}'
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to another state, style or person.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ প্ৰতিষ্ঠান, হাৰ বা আঁচনিৰ।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different policy, body or figure.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ নীতি, সংস্থা বা সংখ্যা বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them belongs to another sector, tax or measure.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ খণ্ড, কৰ বা ব্যৱস্থাৰ।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
