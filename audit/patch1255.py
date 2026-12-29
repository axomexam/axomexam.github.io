#!/usr/bin/env python3
"""Batch 1255 repair: row 18 had no correct option.

The row asks for (4a + 5b) : (4a - 5b) with a : b = 3 : 4. Taking a = 3k and b = 4k gives 32k and -8k,
so the ratio is 32 : 8 = 4 : 1, but the option set was 1 : 8, 8 : 1, 8 : 3 and 3 : 8, none of which is
4 : 1. The keyed 8 : 1 is wrong. The option set is rebuilt around the true value, keeping the old key
text as a distractor and keeping the key in the same position so the answer spread does not change.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/mathematics/ratio-proportion/question-001.json'
OPTIONS = ['8 : 1', '4 : 1', '1 : 4', '3 : 4']
KEY = 1


def main():
    qs = json.load(open(P, encoding='utf8'))
    q = qs[18]
    for opt, text in zip(q['options'], OPTIONS):
        opt['en'] = text
        opt['as'] = text
    q['correct'] = KEY
    render.save(P, qs)
    print(f'row 18 options rebuilt, key now {q["options"][KEY]["en"]}')


if __name__ == '__main__':
    main()
