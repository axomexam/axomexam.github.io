#!/usr/bin/env python3
"""Verify a word-formation / dictionary row.

Three shapes live here. "From the word X, which can be formed?" is a letter count: a word can be built from X only if X
has at least as many of every letter the word uses, so the row is decided by comparing counts, and a row is only sound
when exactly one option passes. "Which comes first in the dictionary?" is the alphabetically smallest of the four.
"Which word is second?" is the second of the four when sorted.
"""
import re
from collections import Counter


def counts(word):
    return Counter(re.sub(r'[^A-Za-z]', '', word).upper())


def formable(word, source):
    have, need = counts(source), counts(word)
    return all(have[ch] >= n for ch, n in need.items())


def missing_letters(word, source):
    have, need = counts(source), counts(word)
    return sorted({ch for ch, n in need.items() if have[ch] < n})


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    m = re.search(r'From the word ([A-Z]+),', s)
    if m:
        source = m.group(1)
        good = [o['en'] for o in q['options'] if formable(o['en'], source)]
        if len(good) != 1:
            return False, (f'{len(good)} of the four can be built from {source} ({", ".join(good) or "none"}), so the '
                           f'row has no single answer; the key says {said}')
        return said == good[0], f'only {good[0]} can be built from {source}, answer says {said}'
    m = re.search(r'comes first in the dictionary: (.+?)\?', s)
    if m:
        words = [w.strip() for w in m.group(1).split(',')]
        want = sorted(words)[0]
        return said == want, f'sorted they run {", ".join(sorted(words))}, so the first is {want}, answer says {said}'
    m = re.search(r'Arrange in alphabetical order: (.+?)\. Which word is second', s)
    if m:
        words = [w.strip() for w in m.group(1).split(',')]
        order = sorted(words)
        want = order[1]
        return said == want, (f'sorted they run {", ".join(order)}, so the second is {want}, answer says {said}')
    return None, 'row not recognised'


def main():
    import json
    import sys
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            bad += 1
            print(f'[{i}] UNRECOGNISED: {why}')
        elif ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
