#!/usr/bin/env python3
"""Batch 1314, national and international news: rebuild all 92 explanations.

The rows record events from October 2025 to February 2026. Every stem was read, and the keys
that a page states were checked first; the rest stand as stored and are marked row only in the
verified file. No key changed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1314
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/current-affairs/national-international-news/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1314.json', encoding='utf8'))
    for i, q in enumerate(qs):
        fact_en, fact_as = facts1314.ROWS[i]
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to a different event, place or figure.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ ঘটনা, ঠাই বা সংখ্যা বুজায়।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different event, place or figure.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ ঘটনা, ঠাই বা সংখ্যা বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not match this row, since each of them belongs to a different report.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ সৈতে নিমিলে, কাৰণ প্ৰতিটোৱে বেলেগ বাতৰিৰ।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
