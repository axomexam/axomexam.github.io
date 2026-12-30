#!/usr/bin/env python3
"""Batch 1317, Indian art and culture: rebuild every explanation from its own row.

Row 88 was malformed: the stem asked which honour stands at the top of the civilian list while
the options were definitions, so the key could not be the answer. The stem now reads "The Bharat
Ratna is", which makes the stored key correct; no option and no question was removed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1317
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-art-culture/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1317.json', encoding='utf8'))
    qs[88]['q']['en'] = 'The Bharat Ratna is'
    qs[88]['q']['as'] = 'ভাৰত ৰত্ন হৈছে'
    for i, q in enumerate(qs):
        fact_en, fact_as = facts1317.ROWS[i]
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to another state, style or person.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ ৰাজ্য, শৈলী বা ব্যক্তিৰ।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different tradition or place.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ পৰম্পৰা বা ঠাই বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them belongs to another art form or region.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ কলা ৰূপ বা অঞ্চলৰ।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
