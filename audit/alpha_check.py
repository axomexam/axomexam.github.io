#!/usr/bin/env python3
"""Check alphabet-test keys by recomputing every answer from the English alphabet.

Every question is one of a few moves on the alphabet: the n-th letter from the left or the right, a step of
k places left or right from such a letter, the count of letters between two positions, the letter midway
between two positions, or the same moves after a stated rearrangement (reversed, first half reversed,
second half reversed, halves interchanged, first ten letters removed). The word questions sort a word,
count its vowels, shift its letters or add their values. Each answer is computed here and compared with the
key, so a row is confirmed only when the arithmetic agrees.

Usage: alpha_check.py <data file>
"""
import json
import re
import sys

AL = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
POS = r'(\d+)(?:st|nd|rd|th)?'


def nth_from(s, n, side):
    return s[n - 1] if side == 'left' else s[len(s) - n]


def base(stem):
    if 'first 10 letters of the alphabet are removed' in stem:
        return AL[10:]
    if 'first 13 letters are written in reverse' in stem or 'first 13 letters are reversed' in stem:
        return AL[:13][::-1] + AL[13:]
    if 'second half of the alphabet' in stem:
        return AL[:13] + AL[13:][::-1]
    if 'two halves of the alphabet are interchanged' in stem:
        return AL[13:] + AL[:13]
    if 'reverse' in stem:
        return AL[::-1]
    return AL


def step(stem, s):
    """k places left or right of the n-th letter from a side"""
    for pat in (rf'{POS} letter to the (left|right) of the {POS} letter from the (left|right)',
                rf'{POS} to the (left|right) of the {POS} letter from the (left|right)',
                rf'{POS} places to the (left|right) of the {POS} letter from the left'):
        m = re.search(pat, stem, re.I)
        if m:
            k, d, n = int(m.group(1)), m.group(2).lower(), int(m.group(3))
            side = m.group(4).lower() if m.lastindex == 4 else 'left'
            i = s.index(nth_from(s, n, side)) + (k if d == 'right' else -k)
            return s[i]
    return None


def word_answer(stem):
    m = re.search(r'(?:letters of the word|word|letters? of) ([A-Z]{3,})', stem)
    if not m:
        return None
    w = m.group(1).upper()
    t = stem.lower()
    if 'how many vowels' in t:
        return str(sum(1 for c in w if c in 'AEIOU'))
    if 'moved two places forward' in t:
        return sorted(chr((ord(c) - 65 + 2) % 26 + 65) for c in w)[0]
    if 'same position as in the alphabet' in t:
        return str(sum(1 for k, c in enumerate(w) if ord(c) - 65 == k))
    if 'first and last letters are interchanged' in t:
        w = w[-1] + w[1:-1] + w[0]
    if 'alphabetical' in t:
        srt = ''.join(sorted(w))
        m2 = re.search(rf'{POS} (?:letter )?from the (left|right)', t)
        if m2:
            return nth_from(srt, int(m2.group(1)), m2.group(2))
        if 'middle' in t:
            return srt[len(srt) // 2]
    m2 = re.search(rf'{POS} to the (left|right) of the {POS} letter from the (left|right)', t)
    if m2:
        k, d, n, side = int(m2.group(1)), m2.group(2), int(m2.group(3)), m2.group(4)
        i = (n - 1 if side == 'left' else len(w) - n) + (k if d == 'right' else -k)
        return w[i]
    m2 = re.search(rf'{POS} (?:letter )?from the (left|right)', t)
    if m2:
        return nth_from(w, int(m2.group(1)), m2.group(2))
    if 'sum of the values' in t:
        return str(sum(ord(c) - 64 for c in w))
    return None


def solve(stem):
    s = base(stem)
    t = stem.lower()

    got = word_answer(stem)
    if got is not None:
        return got

    m = re.search(r'exactly midway between ([a-z]) and ([a-z])', t)
    if m:
        return AL[(ord(m.group(1)) + ord(m.group(2))) // 2 - ord('a')]
    m = re.search(rf'midway between the {POS} letter from the left and the {POS} letter from the right', t)
    if m:
        a = nth_from(s, int(m.group(1)), 'left')
        b = nth_from(s, int(m.group(2)), 'right')
        return AL[(AL.index(a) + AL.index(b)) // 2]

    m = re.search(r'values of ([a-z]) and ([a-z])', t)
    if m:
        a, b = m.group(1).upper(), m.group(2).upper()
        if 'difference' in t:
            return str(abs(ord(a) - ord(b)))
        return str((ord(a) - 64) + (ord(b) - 64))

    m = re.search(rf'how many letters (?:are there |are |lie )?between the {POS} letter from the '
                  rf'(left|right) and the {POS} letter from the (left|right)', t)
    if m:
        a = nth_from(s, int(m.group(1)), m.group(2))
        b = nth_from(s, int(m.group(3)), m.group(4))
        return str(abs(s.index(a) - s.index(b)) - 1)
    m = re.search(rf'between the {POS} letter and the {POS} letter, both counted from the (left|right)', t)
    if m:
        a = nth_from(s, int(m.group(1)), m.group(3))
        b = nth_from(s, int(m.group(2)), m.group(3))
        return str(abs(s.index(a) - s.index(b)) - 1)
    m = re.search(rf'between the {POS} and the {POS} letters from the (left|right)', t)
    if m:
        a = nth_from(s, int(m.group(1)), m.group(3))
        b = nth_from(s, int(m.group(2)), m.group(3))
        return str(abs(s.index(a) - s.index(b)) - 1)
    m = re.search(r'between ([a-z]) and ([a-z])', t)
    if m:
        return str(abs(ord(m.group(1)) - ord(m.group(2))) - 1)

    got = step(stem, s)
    if got:
        return got

    m = re.search(rf'{POS} letter of the remainder', t)
    if m:
        return s[int(m.group(1)) - 1]
    m = re.search(rf'(?:which|what) (?:letter )?is (?:the )?{POS} (?:letter )?from the (left|right)', t)
    if m:
        return nth_from(s, int(m.group(1)), m.group(2))
    return None


def main():
    path = sys.argv[1]
    rows = json.load(open(path, encoding='utf8'))
    good, bad, unknown = 0, [], []
    for i, row in enumerate(rows):
        got = solve(row['q']['en'])
        key = row['options'][row['correct']]['en'].strip()
        if got is None:
            unknown.append(i)
        elif got.upper() == key.upper():
            good += 1
        else:
            bad.append((i, key, got, row['q']['en']))
    print(f'{path}\n  rows {len(rows)}  recomputed answer matches the key: {good}')
    for i, key, got, stem in bad:
        print(f'  row {i}: key {key}, computed {got}  <-- {stem}')
    if unknown:
        print(f'  no rule matched these rows: {unknown}')
    return 0 if not bad and not unknown else 1


if __name__ == '__main__':
    sys.exit(main())
