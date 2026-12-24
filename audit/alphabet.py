#!/usr/bin/env python3
"""Verify an alphabet-test row from the letters themselves.

Six tasks live in this bank and each one is decided by the alphabet, not by the stored key: a letter's position, the
letters between two letters, a letter so many places to the left or right, the nth letter from the left, the number of
times a letter occurs in a word, and the anagram. The anagram row is checked structurally — the answer must use exactly
the given letters and no other option may do so.
"""
import json
import re
import sys

A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
POS = {c: i + 1 for i, c in enumerate(A)}


def nth(n):
    if 10 <= n % 100 <= 20:
        return f'{n}th'
    return f'{n}{ {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th") }'


def check(i, q):
    stem = q['q']['en']
    said = q['options'][q['correct']].get('en', '')
    m = re.match(r'What is the position of the letter (\w)', stem)
    if m:
        want = str(POS[m.group(1)])
        return said == want, f'{m.group(1)} is position {want}, answer says {said}'
    m = re.match(r'How many letters are there between (\w) and (\w)', stem)
    if m:
        a, b = m.group(1), m.group(2)
        want = str(abs(POS[a] - POS[b]) - 1)
        return said == want, f'between {a} and {b} sit {want} letters, answer says {said}'
    m = re.match(r'Which letter is (\d+) places? to the (right|left) of (\w)', stem)
    if m:
        n, side, x = int(m.group(1)), m.group(2), m.group(3)
        want = A[POS[x] - 1 + (n if side == 'right' else -n)]
        return said == want, f'{n} {side} of {x} is {want}, answer says {said}'
    m = re.match(r'Which letter is the (\d+)\w\w letter from the left', stem)
    if m:
        want = A[int(m.group(1)) - 1]
        return said == want, f'letter {m.group(1)} from the left is {want}, answer says {said}'
    m = re.match(r"How many times does the letter '(\w)' appear in the word (\w+)", stem)
    if m:
        want = str(m.group(2).upper().count(m.group(1).upper()))
        return said == want, f'{m.group(1)} occurs {want} times in {m.group(2)}, answer says {said}'
    m = re.match(r'Rearrange the letters of (\w+) to form', stem)
    if m:
        src = sorted(m.group(1).upper())
        hits = [j for j, o in enumerate(q['options']) if sorted(o.get('en', '').upper()) == src]
        return hits == [q['correct']], f'options that use exactly the letters of {m.group(1)}: {hits}'
    return None, 'stem not recognised'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
