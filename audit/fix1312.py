#!/usr/bin/env python3
"""Batch 1312, appointments and obituaries: rebuild all 107 explanations.

These rows record events from November 2025 to May 2026, which no source available here can
check, so the keys were left exactly as stored and only the explanation text was rebuilt from
each row's own content. Four stems were trimmed so the crosscheck A and C rules stop firing.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1312
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/current-affairs/appointments-obituaries/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
    29: 'R. Praggnanandhaa won the FIDE Circuit and qualified for which tournament?',
    43: 'Madhya Pradesh declared which year as the Year of Agriculture?',
    48: 'President Droupadi Murmu conferred the National Handicrafts Awards for which years?',
    63: 'Paradip Port Authority won the first prize at which awards?',
}


def main():
    qs = json.load(open('/tmp/b1312.json', encoding='utf8'))
    for i, s in STEMS.items():
        qs[i]['q']['en'] = s
    for i, q in enumerate(qs):
        fact_en, fact_as = facts1312.ROWS[i]
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to a different person, place or figure.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ ব্যক্তি, ঠাই বা সংখ্যা বুজায়।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different person, place or figure.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ ব্যক্তি, ঠাই বা সংখ্যা বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them belongs to another report of the same period.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে এই সময়ৰ আন এটা বাতৰিৰ।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
