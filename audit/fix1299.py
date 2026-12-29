#!/usr/bin/env python3
"""Batch 1299, arithmetic: rebuild all 80 explanations from the working.

Each key was computed by hand first, so every explanation carries the arithmetic of
its own row. One option field still held English in the Assamese slot.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1299
import render

P = 'data/exams/dhs-dme/elementary-mathematics/arithmetic/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORDS = {'A = P(1 + R/100)ⁿ': 'A = P(1 + R/100)ⁿ (চক্ৰবৃদ্ধিৰ সূত্ৰ)',
         'A = PRT/100': 'A = PRT/100 (কেৱল সুতৰ সূত্ৰ)',
         'A = P + PRT': 'A = P + PRT (একক নিমিলা যোগ)',
         'A = P(1 − R/100)ⁿ': 'A = P(1 − R/100)ⁿ (ধন কমোৱা ৰূপ)'}


def main():
    qs = json.load(open('/tmp/b1299.json', encoding='utf8'))
    filled = 0
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en'] and o['en'] in WORDS:
                o['as'] = WORDS[o['en']]
                filled += 1
        fact_en, fact_as, wrong_en, wrong_as = facts1299.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('wrote', len(qs), 'rows, filled', filled)


if __name__ == '__main__':
    main()
