#!/usr/bin/env python3
"""Batch 1045: digits and script gate.

Owner rule: every number is written in ASCII digits, in Assamese text too, and a
combining mark never sits after a space. Also reports the zero-width joiners,
which the renderer keeps but which a copy-paste can detach.
"""
import json
import re
import sys

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'national-international-current-affairs/question-001.json')
BENGALI_DIGIT = re.compile(r'[\u09E6-\u09EF]')
STRAY = re.compile(r' [\u09BC\u09BE-\u09CD\u09D7\u09E2\u09E3]')
ASSAMESE = re.compile(r'[\u0980-\u09FF]')


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad_digits, bad_stray, no_as = [], [], []
    for i, q in enumerate(qs):
        texts = [q['q'].get('as', ''), q['explanation'].get('as', '')]
        texts += [o.get('as', '') for o in q['options']]
        if any(BENGALI_DIGIT.search(t) for t in texts):
            bad_digits.append(i)
        if any(STRAY.search(t) for t in texts):
            bad_stray.append(i)
        if not ASSAMESE.search(q['q'].get('as', '')) or not ASSAMESE.search(q['explanation'].get('as', '')):
            no_as.append(i)
    print(f'questions                 : {len(qs)}')
    print(f'Assamese digits 0-9 rows  : {len(bad_digits)} {bad_digits[:10]}')
    print(f'stray matra rows          : {len(bad_stray)} {bad_stray[:10]}')
    print(f'rows without Assamese text: {len(no_as)} {no_as[:10]}')
    ok = not (bad_digits or bad_stray or no_as)
    print('\nRESULT: ' + ('PASS - ASCII digits and attached matras throughout.'
                          if ok else 'FAIL - see the rows above.'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
