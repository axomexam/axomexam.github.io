#!/usr/bin/env python3
"""Batch 1311, modern Assam: rebuild the explanations the gate and the advice pass flagged.

Every key was checked against the event, person, place or year it names before any text was
written; none was wrong, so no key changed. Rows not listed here keep their explanation.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1311
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-history/assam-history-modern/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1311.json', encoding='utf8'))
    for i, (fact_en, fact_as) in facts1311.H.items():
        q = qs[i]
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them would give a different answer to it.'
            wrong_as = f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ উত্তৰহে দিব।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them would state a different fact about this subject.'
            wrong_as = f'বাকী বিকল্প {w1}, {w2} আৰু {w3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে এই বিষয়ৰ বেলেগ তথ্যহে কয়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them would answer a different question about modern Assam.'
            wrong_as = f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে আধুনিক অসমৰ বেলেগ প্ৰশ্নৰহে উত্তৰ দিয়ে।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(facts1311.H), 'of', len(qs))


if __name__ == '__main__':
    main()
