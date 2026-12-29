#!/usr/bin/env python3
"""Batch 1305, Assam current affairs: rebuild all 113 explanations.

Each key was checked against the scheme, portal, policy or office it names before any text
was written, and the explanation then states the completed sentence and names what the
three wrong heads would be.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1305
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-gk/assam-current-affairs/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1305.json', encoding='utf8'))
    for i, q in enumerate(qs):
        fact_en, fact_as, wrong_en, wrong_as = facts1305.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
