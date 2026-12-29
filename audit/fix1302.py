#!/usr/bin/env python3
"""Batch 1302, English vocabulary: rebuild all 80 explanations.

Each key was settled first (the meaning of the word, the idiom, the spelling or the
one-word definition) and the explanation then states that meaning, names what the wrong
words would mean and closes with the finished statement.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1302
import render

P = 'data/exams/dhs-dme/general-english/vocabulary/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
# The two misspelling and expansion items keep the English form under test and gloss it.
WORDS = {'separate': 'separate (শুদ্ধ বানান)',
         'seperate': 'seperate (ভুল বানান)', 'seprate': 'seprate (ভুল বানান)',
         'separrate': 'separrate (ভুল বানান)',
         'Automated Teller Machine': 'Automated Teller Machine (স্বয়ংক্ৰিয় টেলাৰ যন্ত্ৰ)',
         'Automatic Transfer Machine': 'Automatic Transfer Machine (ভুল পূৰ্ণ ৰূপ)',
         'Automatic Teller Mechanism': 'Automatic Teller Mechanism (ভুল পূৰ্ণ ৰূপ)',
         'Automated Transaction Machine': 'Automated Transaction Machine (ভুল পূৰ্ণ ৰূপ)'}


def main():
    qs = json.load(open('/tmp/b1302.json', encoding='utf8'))
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en'] and o['en'] in WORDS:
                o['as'] = WORDS[o['en']]
        fact_en, fact_as, wrong_en, wrong_as = facts1302.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
