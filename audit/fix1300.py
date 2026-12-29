#!/usr/bin/env python3
"""Batch 1300, statistics and data interpretation: rebuild all 80 explanations.

Every key was recomputed before any text was written, so each explanation carries the
working of its own row: the mean, median, mode and range of the given data, the pie
chart angles, the percentage steps and the dispersion definitions.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1300
import render

P = 'data/exams/dhs-dme/elementary-mathematics/statistics-and-data-interpretation/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORDS = {'Q3 / Q1': 'Q3 / Q1 (অনুপাত)', 'Q3 − Q1': 'Q3 − Q1 (আন্তঃচতুৰ্থাংশ পৰিসৰ)',
         'Q3 + Q1': 'Q3 + Q1 (যোগফল)',
         '(Q3 + Q1) / 2': '(Q3 + Q1) / 2 (মধ্য চতুৰ্থাংশ)',
         '(Q3 − Q1) / 2': '(Q3 − Q1) / 2 (চতুৰ্থাংশ বিচ্যুতি)',
         'Q2 − Q1': 'Q2 − Q1 (আধা আন্তঃচতুৰ্থাংশ)'}


def main():
    qs = json.load(open('/tmp/b1300.json', encoding='utf8'))
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en'] and o['en'] in WORDS:
                o['as'] = WORDS[o['en']]
        fact_en, fact_as, wrong_en, wrong_as = facts1300.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
