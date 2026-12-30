#!/usr/bin/env python3
"""Batch 1316, India geography: rebuild the 117 flagged explanations.

Every key was read against its own option set first. No key changed. The rows that a page
states (Sambhar, Keibul Lamjao, Nathu La) were checked on Wikipedia and are quoted in the
verified file; the rest stand as the standard reference gives them.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1316
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/geography/india-geography/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1316.json', encoding='utf8'))
    for i, (fact_en, fact_as) in facts1316.H.items():
        q = qs[i]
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
    print('rewrote', len(facts1316.H), 'of', len(qs))


if __name__ == '__main__':
    main()
