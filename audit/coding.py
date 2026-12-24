#!/usr/bin/env python3
"""Verify a coding row by applying the rule the row itself states.

Seven rules share this bank: a letter shift (given as an example pair, or stated as "each letter is moved 2 steps
forward"), the reversed alphabet, the sum of positions, the sum of reversed positions, a chain of word substitutions, the
swapping of adjacent letter pairs, and the number of letters in the word. Each is applied to the word the question asks
about, and the result must be the keyed option.
"""
import json
import re
import sys

A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
POS = {c: i + 1 for i, c in enumerate(A)}


def shift(word, n):
    return ''.join(A[(POS[c] - 1 + n) % 26] for c in word.upper())


def reverse_alpha(word):
    return ''.join(A[25 - (POS[c] - 1)] for c in word.upper())


def pairs(word):
    out = []
    for i in range(0, len(word), 2):
        chunk = word[i:i + 2]
        out.append(chunk[::-1])
    return ''.join(out)


def sums(word):
    return str(sum(POS[c] for c in word.upper()))


def rev_sums(word):
    return str(sum(27 - POS[c] for c in word.upper()))


REAL = {
    'sky': 'blue', 'shines at night': 'moon', 'breathe': 'air', 'write': 'paper',
    'sun rise': 'east',
}


def subs_answer(stem):
    """The real-world fact the question names, mapped through the substitution chain."""
    chain = dict(re.findall(r"'(\w+)' (?:means|is called) '(\w+)'", stem))
    q = re.sub(r"'[^']*'", '', stem).lower()
    if 'which flower is called' in q:
        name = re.search(r"called '(\w+)'", stem).group(1)
        for real, coded in chain.items():
            if coded == name:
                return real
        return None
    for clue, real in REAL.items():
        if clue in q:
            return chain.get(real, real)
    return None


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    m = re.match(r"If (\w+) is coded as (\w+), then \2 is coded as", s)
    if m:
        src, coded = m.group(1), m.group(2)
        steps = {(POS[b] - POS[a]) % 26 for a, b in zip(src, coded)}
        if len(steps) != 1:
            return False, f'the example {src} -> {coded} is not one steady shift'
        want = shift(coded, steps.pop())
        return said == want, f'{src} -> {coded} is a shift, so {coded} -> {want}, answer says {said}'
    m = re.match(r"In a code, (\w+) is written as (\w+)\. How is \2 written", s)
    if m:
        src, coded = m.group(1), m.group(2)
        steps = {(POS[b] - POS[a]) % 26 for a, b in zip(src, coded)}
        if len(steps) != 1:
            return False, f'the example {src} -> {coded} is not one steady shift'
        want = shift(coded, steps.pop())
        return said == want, f'{src} -> {coded} is a shift, so {coded} -> {want}, answer says {said}'
    m = re.search(r'reversed \(A.Z, B.Y \.\.\.\), how is (\w+) coded', s)
    if m:
        want = reverse_alpha(m.group(1))
        return said == want, f'{m.group(1)} under the reversed alphabet is {want}, answer says {said}'
    m = re.search(r'If A=1, B=2, C=3 and so on, what is the code of the word (\w+)', s)
    if m:
        want = sums(m.group(1))
        return said == want, f'the positions of {m.group(1)} add to {want}, answer says {said}'
    m = re.search(r'If A=26, B=25, \.\.\. Z=1, what is the code of (\w+)', s)
    if m:
        want = rev_sums(m.group(1))
        return said == want, f'the reversed positions of {m.group(1)} add to {want}, answer says {said}'
    if 'each pair of letters is interchanged' in s:
        m = re.search(r'How is (\w+) coded', s)
        want = pairs(m.group(1))
        return said == want, f'{m.group(1)} with each pair swapped is {want}, answer says {said}'
    if 'number of its letters' in s:
        m = re.search(r'code of (\w+)', s)
        want = str(len(m.group(1)))
        return said == want, f'{m.group(1)} has {want} letters, answer says {said}'
    m = re.search(r'Each letter is moved (\d+) step\(?s?\)? forward\. What is the code of (\w+)', s)
    if m:
        want = shift(m.group(2), int(m.group(1)))
        return said == want, f'{m.group(2)} moved {m.group(1)} forward is {want}, answer says {said}'
    if 'means' in s or 'is called' in s:
        want = subs_answer(s)
        if want is None:
            return None, 'substitution chain not read'
        return said == want, f'the real answer {want} is what the code calls it, answer says {said}'
    return None, 'row not recognised'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            print(f'[{i}] {why}')
            continue
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
