#!/usr/bin/env python3
"""Batch 1309, ancient Assam: rewrite the explanations the gate and the advice pass flagged.

Rows 2 to 19 restated the key and rows 38 to 237 carried off topic advice, so those rows
were rebuilt from hand facts; the other rows keep the explanation they already had.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1309
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-history/assam-history-ancient/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1309.json', encoding='utf8'))
    for i, (fact_en, fact_as, wrong_en, wrong_as) in facts1309.ROWS.items():
        qs[i]['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('rewrote', len(facts1309.ROWS), 'of', len(qs))


if __name__ == '__main__':
    main()
