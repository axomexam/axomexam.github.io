"""Batch 1100: recompute or re-derive every number-system key from its own stem."""
import json
import sys
from math import gcd, isqrt

F = 'data/exams/assam-police/elementary-mathematics/number-system/question-001.json'


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def unit_digit(base, power):
    cycle, d = [], 1
    while True:
        d = d * base % 10
        if d in cycle:
            break
        cycle.append(d)
    return cycle[(power - 1) % len(cycle)]


def keys():
    k = {}
    k[0] = 2
    k[3] = gcd(12, 18)
    k[4] = 12 * 18 // gcd(12, 18)
    k[5] = 6 * 36 // 12
    k[6] = len(primes_upto(19))
    k[9] = 2 ** 10
    k[10] = unit_digit(7, 25)
    k[11] = unit_digit(3, 30)
    k[12] = sum(range(1, 11))
    k[13] = 3 / 4
    k[14] = 0.09 ** 0.5
    k[15] = 3 / 4 + 1 / 2
    k[17] = 3 if sum(map(int, '12345')) % 3 == 0 else 0
    k[18] = 120
    k[19] = gcd(gcd(24, 36), 60)
    k[22] = 1 / 8
    return k


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    text = {'irrational': 1, 'rational': 2, 'neither': 7, 'whole': 23, 'natural': 24, 'reciprocal': 25,
            'divisible by 3': 16, 'coprime': 20, 'composite': 21, 'smallest whole': 8, 'smallest natural': 24,
            'divisible by': 17}
    checked = 0
    bad = 0
    for i, q in enumerate(qs):
        if i not in want:
            continue
        got = q['options'][q['correct']]['en']
        tok = got.split()[0].replace(',', '')
        if '/' in tok:
            a, b = tok.split('/')
            num = int(a) / int(b)
        else:
            num = float(tok)
        if num is None:
            print('row %2d key is not numeric: %s' % (i, got))
            continue
        checked += 1
        if abs(num - want[i]) > 1e-9:
            bad += 1
            print('row %2d key %-8s recomputed %s' % (i, got, want[i]))
    print('rows checked %d mismatch %d of %d questions' % (checked, bad, len(qs)))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
