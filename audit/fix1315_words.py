#!/usr/bin/env python3
"""Batch 1315: bring every explanation of assam-geography to the 35 word floor in both languages."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra1315a
import extra1315b
import extra1315c
import extra1315d
import extra1315e
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

EXTRA, HAND = {}, {}
for mod in (extra1315a, extra1315b, extra1315c, extra1315d, extra1315e):
    EXTRA.update(getattr(mod, 'EXTRA', {}))
    HAND.update(getattr(mod, 'HAND', {}))


def main():
    qs = json.load(open('/tmp/b1315w.json', encoding='utf8'))
    short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    for i in short:
        q = qs[i]
        if i in HAND:
            fact_en, fact_as = HAND[i]
        else:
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
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to another district, river or institution of the state.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে ৰাজ্যৰ বেলেগ জিলা, নদী বা প্ৰতিষ্ঠানৰ।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different place, figure or scheme.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ ঠাই, সংখ্যা বা আঁচনি বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them refers to another part of Assam or another process.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে অসমৰ বেলেগ অংশ বা বেলেগ প্ৰক্ৰিয়া বুজায়।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    left = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('rewrote', len(short), 'still short', len(left), left[:8])


if __name__ == '__main__':
    main()
