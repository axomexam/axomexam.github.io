"""Batch 1140: derive the code from each row's own example and compare with the key."""
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/coding-decoding/question-001.json'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def pos(c):
    return A.index(c) + 1


def shift(word, k):
    return ''.join(A[(A.index(c) + k) % 26] for c in word)


def atbash(word):
    return ''.join(A[25 - A.index(c)] for c in word)


def dash(word):
    return '-'.join(str(pos(c)) for c in word)


def rdash(word):
    """the bank's own reverse numbering: 26 minus the alphabet position"""
    return '-'.join(str(26 - pos(c)) for c in word)


def solve(i, stem, opts, key):
    s = stem
    m = re.search(r"each letter of ([A-Z]+) is moved (\d+) steps? (forward|backward) to get ([A-Z]+), then ([A-Z]+)", s)
    if m:
        w, k, d, ex, target = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
        kk = k if d == 'forward' else -k
        assert shift(w, kk) == ex, (i, w, kk, ex)
        return (shift(target, kk), 'shift', dict(w=w, k=k, d=d, ex=ex, target=target, kk=kk))
    m = re.search(r"reverse-alphabet \(A↔Z\) letter\. If ([A-Z]+) is ([A-Z]+), then ([A-Z]+)", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        assert atbash(w) == ex, (i, w, ex)
        return (atbash(target), 'atbash', dict(w=w, ex=ex, target=target))
    if 'A=26' in s or '26 minus its alphabet position' in s:
        m = re.search(r"([A-Z]+) is coded as ([\d\-]+), then ([A-Z]+) is coded as", s)
        w, ex, target = m.group(1), m.group(2), m.group(3)
        return (rdash(target), 'revpos', dict(w=w, ex=ex, target=target, ok=rdash(w) == ex))
    m = re.search(r"([A-Z]+) is coded as ([\d\-]+), then ([A-Z]+) is coded as", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        assert dash(w) == ex, (i, w, ex)
        return (dash(target), 'poscode', dict(w=w, ex=ex, target=target))
    m = re.search(r"the sum of the alphabet positions of the letters of ([A-Z]+)", s)
    if m:
        w = m.group(1)
        return (str(sum(pos(c) for c in w)), 'sum', dict(w=w))
    m = re.search(r"the difference between the alphabet positions of the first and the last letter of ([A-Z]+)", s)
    if m:
        w = m.group(1)
        return (str(abs(pos(w[0]) - pos(w[-1]))), 'diff', dict(w=w))
    m = re.search(r"If ([A-Z]+) is written as ([A-Z]+) in a code, how is ([A-Z]+) written in the same code", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        shifts = [(A.index(b) - A.index(a)) % 26 for a, b in zip(w, ex)]
        if len(set(shifts)) == 1:
            return (shift(target, shifts[0]), 'shift_word', dict(w=w, ex=ex, target=target, shifts=shifts))
        return (''.join(A[(A.index(c) + k) % 26] for c, k in zip(target, shifts)), 'shift_each',
                dict(w=w, ex=ex, target=target, shifts=shifts))
    m = re.search(r"In a certain code ([A-Z]+) is written as ([A-Z]+)\. How is ([A-Z]+) written in that code", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        shifts = [(A.index(b) - A.index(a)) % 26 for a, b in zip(w, ex)]
        if len(set(shifts)) == 1:
            return (shift(target, shifts[0]), 'shift_word', dict(w=w, ex=ex, target=target, shifts=shifts))
        return (''.join(A[(A.index(c) + k) % 26] for c, k in zip(target, shifts)), 'shift_each',
                dict(w=w, ex=ex, target=target, shifts=shifts))
    m = re.search(r"If ([A-Z]+) is written as ([A-Z]+), how is ([A-Z]+) written in the same code", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        half = len(w) // 2
        if w[:half] == ex[:half][::-1] and w[half:] == ex[half:][::-1]:
            h2 = len(target) // 2
            return (target[:h2][::-1] + target[h2:][::-1], 'split_rev',
                    dict(w=w, ex=ex, target=target, half=half))
        shifts = [(A.index(b) - A.index(a)) % 26 for a, b in zip(w, ex)]
        if len(set(shifts)) == 1:
            return (shift(target, shifts[0]), 'shift_word', dict(w=w, ex=ex, target=target, shifts=shifts))
        return (''.join(A[(A.index(c) + k) % 26] for c, k in zip(target, shifts)), 'shift_each',
                dict(w=w, ex=ex, target=target, shifts=shifts))
    m = re.search(r"If ([A-Z]+) is coded as (\d+), ([A-Z]+) as (\d+) and ([A-Z]+) as (\d+), what is the code for ([A-Z]+)", s)
    if m:
        pairs = {}
        for w, code in ((m.group(1), m.group(2)), (m.group(3), m.group(4)), (m.group(5), m.group(6))):
            for c, d in zip(w, code):
                pairs.setdefault(c, d)
        target = m.group(7)
        return (''.join(pairs[c] for c in target), 'digits',
                dict(pairs=pairs, target=target,
                     words=[(m.group(1), m.group(2)), (m.group(3), m.group(4)), (m.group(5), m.group(6))]))
    m = re.search(r"If ([A-Z]+) is coded by replacing each letter with its opposite", s)
    if m:
        return (atbash(m.group(1)), 'atbash_word', dict(w=m.group(1)))
    m = re.search(r"If ([A-Z]+) is coded as (\d+), what is the code for ([A-Z]+) using the same rule", s)
    if m:
        w, ex, target = m.group(1), int(m.group(2)), m.group(3)
        assert sum(pos(c) for c in w) == ex, (i, w, ex)
        return (str(sum(pos(c) for c in target)), 'sum_word', dict(w=w, ex=ex, target=target))
    m = re.search(r"If ([A-Z]{2})=(\d+) and ([A-Z]{2})=(\d+), then ([A-Z]{2}) is", s)
    if m:
        w1, e1, w2, e2, target = m.group(1), int(m.group(2)), m.group(3), int(m.group(4)), m.group(5)
        assert sum(pos(c) for c in w1) == e1 and sum(pos(c) for c in w2) == e2
        return (str(sum(pos(c) for c in target)), 'sum_pair', dict(w1=w1, e1=e1, w2=w2, e2=e2, target=target))
    if re.search(r"In a code ([A-Z])=\d+, .*Then the code for the word '([A-Z]+)'", s):
        pairs = re.findall(r'([A-Z])=(\d+)', s.split('Then')[0])
        target = re.search(r"the word '([A-Z]+)'", s).group(1)
        return (dash(target), 'poscode_named', dict(pairs=pairs, target=target))
    m = re.search(r"If '([A-Z]+)' = '(\d+)' and '([A-Z]+)' = '(\d+)', then '([A-Z])' is coded as", s)
    if m:
        w1, c1, w2, c2, target = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        common = [c for c in w1 if c in w2]
        shared = [d for c, d in zip(w1, c1) if c in common]
        return (shared[0], 'shared_letter',
                dict(w1=w1, c1=c1, w2=w2, c2=c2, target=target, common=common[0]))
    m = re.search(r"If '([A-Z]+)' is coded as '(\d+)' and '([A-Z]+)' as '(\d+)', then each letter is replaced by its", s)
    if m:
        return ('alphabet position', 'concept_pos',
                dict(w1=m.group(1), c1=m.group(2), w2=m.group(3), c2=m.group(4)))
    m = re.search(r"If the letters of '([A-Z]+)' are arranged in reverse order, it becomes", s)
    if m:
        return (m.group(1)[::-1], 'reverse', dict(w=m.group(1)))
    m = re.search(r"In a certain code, (\d+) is coded as ([A-Z]), (\d+) as ([A-Z]) and (\d+) as ([A-Z])\. Then (\d+) is coded as", s)
    if m:
        pairs = [(int(m.group(1)), m.group(2)), (int(m.group(3)), m.group(4)), (int(m.group(5)), m.group(6))]
        target = int(m.group(7))
        for n, c in pairs:
            assert pos(c) == n, (i, n, c)
        return (A[target - 1], 'num_letter', dict(pairs=pairs, target=target))
    m = re.search(r"If '([A-Z]+)' is written as '([A-Z]+)' in a code, then '([A-Z]+)' is written as", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        assert ex == w[::-1], (i, w, ex)
        return (target[::-1], 'reverse_word', dict(w=w, ex=ex, target=target))
    m = re.search(r"If '([A-Z]+)' = '?(\d+)'? and '([A-Z]+)' = '?(\d+)'?, then '([A-Z]+)' = \?", s)
    if m:
        w1, c1, w2, c2, target = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        assert c1 == ''.join(str(pos(c)) for c in w1) and c2 == ''.join(str(pos(c)) for c in w2)
        return (''.join(str(pos(c)) for c in target), 'concat',
                dict(w1=w1, c1=c1, w2=w2, c2=c2, target=target))
    m = re.search(r"If in a code language '([A-Z]+)' is written as '([A-Z]+)', then '([A-Z]+)' is written as", s)
    if m:
        w, ex, target = m.group(1), m.group(2), m.group(3)
        shifts = [(A.index(b) - A.index(a)) % 26 for a, b in zip(w, ex)]
        assert len(set(shifts)) == 1, (i, w, ex, shifts)
        return (shift(target, shifts[0]), 'shift_word', dict(w=w, ex=ex, target=target, shifts=shifts))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[1]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
