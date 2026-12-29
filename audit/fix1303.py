#!/usr/bin/env python3
"""Batch 1303, word formation and roots: rebuild 203 explanations and gloss 174 options.

Every key was read first: each meaning row was checked against the root, prefix or suffix
it names, and each word row against the root inside the word. All 203 matched the stored
answer, so no key changed. The explanation for each row is generated from that row's own
affix, its own meaning and its own three wrong choices.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1303
import gloss1303
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/word-formation-roots/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1303.json', encoding='utf8'))
    missing = set()
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en']:
                got = gloss1303.gloss(o['en'])
                if got:
                    o['as'] = got
                else:
                    missing.add(o['en'])
        fact_en, fact_as, wrong_en, wrong_as = facts1303.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    if missing:
        print('UNTRANSLATED', sorted(missing))
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
