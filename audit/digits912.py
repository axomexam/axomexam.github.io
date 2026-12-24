#!/usr/bin/env python3
"""Batch 910: put Assamese text on the same digits as the rest of the site (0-9, not ০-৯)."""
import json
import sys

P = 'data/exams/adre-grade-3/social-studies/polity-constitution/constitution-preamble-rights/question-001.json'
BENGALI = '০১২৩৪৫৬৭৮৯'
MAP = {ord(b): str(i) for i, b in enumerate(BENGALI)}


def fix(s):
    return s.translate(MAP) if isinstance(s, str) else s


def main():
    d = json.load(open(P, encoding='utf8'))
    changed = 0
    for q in d:
        for key in ('q', 'explanation'):
            if key in q and 'as' in q[key]:
                new = fix(q[key]['as'])
                if new != q[key]['as']:
                    q[key]['as'] = new
                    changed += 1
        for o in q['options']:
            if 'as' in o:
                new = fix(o['as'])
                if new != o['as']:
                    o['as'] = new
                    changed += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{changed} Assamese strings moved to ASCII digits')


if __name__ == '__main__':
    main()
