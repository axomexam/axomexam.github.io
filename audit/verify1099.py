"""Batch 1099: recompute every LCM and HCF from its own stem and compare with the stored key."""
import json
import sys
from math import gcd

from fractions import Fraction

F = 'data/exams/assam-police/elementary-mathematics/lcm-hcf/question-001.json'


def lcm(*xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out


def hcf(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = gcd(out, x)
    return out


def keys():
    k = {}
    k[0] = lcm(12, 18)
    k[1] = hcf(24, 36)
    k[2] = lcm(15, 20, 30)
    k[3] = hcf(48, 60)
    k[4] = 6 * 72 // 18
    k[5] = lcm(6, 8, 12)
    k[6] = lcm(12, 15, 20)
    k[7] = hcf(91 - 43, 183 - 91, 183 - 43)
    k[8] = hcf(132 - 62, 237 - 132, 237 - 62)
    k[9] = Fraction(lcm(2, 4, 5), hcf(3, 9, 6))
    k[10] = Fraction(hcf(3, 5, 7), lcm(4, 6, 8))
    k[11] = lcm(12, 15, 18) + 5
    k[12] = hcf(125 - 5, 200 - 5)
    k[13] = sum(1 for a in range(1, 4) if gcd(a, 7 - a) == 1)
    k[14] = lcm(8, 9, 12, 15)
    k[15] = hcf(84, 126)
    k[16] = lcm(3 * 5, 4 * 5)
    k[17] = lcm(5, 6, 7, 8) + 3
    k[18] = (9999 // lcm(12, 15, 18)) * lcm(12, 15, 18)
    k[19] = -(-100 // lcm(8, 12, 16)) * lcm(8, 12, 16)
    k[20] = hcf(96, 404)
    k[21] = lcm(21, 28, 36)
    k[22] = lcm(63, 70, 77)
    k[23] = 9 * 108 // 27
    k[24] = lcm(48, 72, 108)
    k[25] = (999 // lcm(8, 10, 12)) * lcm(8, 10, 12)
    k[26] = hcf(245 - 5, 1029 - 5)
    k[27] = 180 * 6 // 30
    return k


def num(s):
    s = s.replace(',', '').split()[0]
    if '/' in s:
        a, b = s.split('/')
        return Fraction(int(a), int(b))
    return Fraction(s)


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        got = num(q['options'][q['correct']]['en'])
        if got != want[i]:
            bad += 1
            print('row %2d key %-8s recomputed %s' % (i, got, want[i]))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
