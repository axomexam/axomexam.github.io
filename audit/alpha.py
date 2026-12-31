"""Solve the alphabet-test / word-formation file from each stem and check every key.

Families in this file: letter value sums, Nth to the right or left, the middle letter of two
letters, letters between two letters, a reversed alphabet, the Nth from the right end, the
third letter of a word in alphabetical order, letters between a word's first and last letter,
the middle letter of a word, first and last letters swapped, and which option cannot be built
from the letters of a source word.
"""
import json
import re

P = ('data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/'
     'alphabet-test-word-formation/question-001.json')
AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def val(c):
    return AZ.index(c) + 1


def solve(stem):
    """the answer to one stem, as text, or None when the family is not recognised"""
    s = stem.upper()
    m = re.search(r'FROM (\w+)\?', s)
    if 'CANNOT BE FORMED FROM' in s:
        src = m.group(1)
        return ('word', src)
    m = re.search(r'VALUE OF (?:THE WORD )?(\w+)\?', s) or re.search(r'LETTER VALUES OF THE WORD (\w+)\?', s)
    if m:
        w = m.group(1)
        return ('sum', sum(val(c) for c in w))
    m = re.search(r'(\d+)(?:ST|ND|RD|TH) TO THE (RIGHT|LEFT) OF ([A-Z])\b', s)
    if m and 'REVERSE' not in s:
        n, side, c = int(m.group(1)), m.group(2), m.group(3)
        i = AZ.index(c) + (n if side == 'RIGHT' else -n)
        return ('letter', AZ[i] if 0 <= i < 26 else None)
    m = re.search(r'MIDDLE OF ([A-Z]) AND ([A-Z])', s)
    if m:
        a, b = AZ.index(m.group(1)), AZ.index(m.group(2))
        return ('letter', AZ[(a + b) // 2] if (a + b) % 2 == 0 else None)
    m = re.search(r'HOW MANY LETTERS ARE THERE BETWEEN ([A-Z]) AND ([A-Z])', s)
    if m:
        a, b = AZ.index(m.group(1)), AZ.index(m.group(2))
        return ('count', abs(b - a) - 1)
    m = re.search(r'REVERSE ORDER, WHICH LETTER IS (\d+)(?:ST|ND|RD|TH) FROM THE LEFT', s)
    if m:
        return ('letter', AZ[::-1][int(m.group(1)) - 1])
    m = re.search(r'WHICH LETTER IS (\d+)(?:ST|ND|RD|TH) FROM THE RIGHT END', s)
    if m:
        return ('letter', AZ[-int(m.group(1))])
    m = re.search(r'WORD (\w+) ARE ARRANGED IN ALPHABETICAL ORDER, WHICH LETTER COMES THIRD', s)
    if m:
        return ('letter', sorted(m.group(1))[2])
    m = re.search(r'BETWEEN THE FIRST AND LAST LETTERS OF THE WORD (\w+)', s)
    if m:
        w = m.group(1)
        return ('count', abs(val(w[-1]) - val(w[0])) - 1)
    m = re.search(r'MIDDLE OF THE WORD (\w+)', s)
    if m:
        w = m.group(1)
        return ('letter', w[len(w) // 2])
    m = re.search(r'FIRST AND LAST LETTERS OF THE WORD (\w+) ARE INTERCHANGED, WHICH LETTER WILL BE SECOND', s)
    if m:
        w = m.group(1)
        return ('letter', w[1])
    return None


def check_word_formation(src, opts):
    """the options that cannot be built from the letters of src"""
    from collections import Counter
    have = Counter(src)
    bad = []
    for o in opts:
        need = Counter(o.replace(' ', ''))
        if any(need[c] > have[c] for c in need):
            bad.append(o)
    return bad


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        res = solve(stem)
        if res is None:
            unknown.append(i)
            continue
        kind, want = res
        opts = [o['en'] for o in q['options']]
        key = opts[q['correct']]
        if kind == 'word':
            impossible = check_word_formation(want, opts)
            if impossible != [key]:
                bad.append((i, 'word formation of %s' % want, impossible, key))
        elif kind == 'letter':
            if want != key:
                bad.append((i, 'letter %s' % want, key, key))
        elif kind == 'count':
            if str(want) != key.strip():
                bad.append((i, 'count %s' % want, key, key))
        elif kind == 'sum':
            if str(want) != key.strip():
                bad.append((i, 'sum %s' % want, key, key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  MISMATCH row %d: %s -> %s' % (b[0], b[1], b[2]))
    if unknown:
        print('  unknown rows', unknown)


if __name__ == '__main__':
    main()
