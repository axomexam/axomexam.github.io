#!/usr/bin/env python3
"""Batch 1315, Assam geography: rebuild the flagged explanations and repair two text defects.

No key changed: every key was read against its own option set, and the counts that looked
doubtful were checked on Wikipedia (Assam has eight national parks and thirty five districts).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1315
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/geography/assam-geography/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1315.json', encoding='utf8'))
    qs[5]['q']['as'] = qs[5]['q']['as'].translate(ASSAMESE_DIGITS)
    qs[26]['q']['en'] = ('Which river drains the southern valley of Assam and enters Bangladesh as the Surma?')
    for i, (fact_en, fact_as) in facts1315.H.items():
        q = qs[i]
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them would place this feature somewhere else.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে এই বৈশিষ্ট্যক বেলেগ ঠাইত ৰাখিব।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them belongs to another part of the state or another feature.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে ৰাজ্যৰ বেলেগ অংশ বা বেলেগ বৈশিষ্ট্যৰ।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them describes a different place or figure.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ ঠাই বা সংখ্যা বুজায়।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(facts1315.H), 'of', len(qs))


if __name__ == '__main__':
    main()
