"""Batch 1098: recompute every average from its own stem and compare with the stored key."""
import json
import sys

F = 'data/exams/assam-police/elementary-mathematics/average/question-001.json'


def avg(xs):
    return sum(xs) / len(xs)


def keys():
    first_n = lambda n: list(range(1, n + 1))
    evens = lambda n: [2 * i for i in range(1, n + 1)]
    odds = lambda n: [2 * i - 1 for i in range(1, n + 1)]
    k = {}
    k[0] = avg([5, 10, 15, 20, 25])
    k[1] = avg(first_n(10))
    k[2] = avg(evens(5))
    k[3] = avg(odds(5))
    k[4] = 2 * 15 - 1
    k[5] = avg([i * i for i in first_n(10)])
    k[6] = avg(first_n(20))
    k[7] = avg(evens(10))
    k[8] = 11 * 15.5 - 10 * 15
    k[9] = (11 * 30 - 40) / 10
    k[10] = (10 * 45 + 67) / 11
    k[11] = 11 * 35 - 10 * 30
    k[12] = 5 * 18 - 4 * 16
    k[13] = (20 * 60 + 30 * 70) / 50
    k[14] = 120 / (60 / 30 + 60 / 60)
    k[15] = 25 + 5
    k[16] = 12 * 3
    k[17] = 20 + 1
    k[18] = 24 + 4
    k[19] = 6 * 28 + 6 * 32 - 11 * 30
    k[20] = 9 * 57 - 8 * 56
    k[21] = (20 * 12 - 10 * 10) / 10
    k[22] = (5 * 72 + 84) / 6
    k[23] = 4 * 35 + 4 * 45 - 7 * 40
    k[24] = (10 * 15 - 53 + 35) / 10
    k[25] = avg(first_n(100))
    k[26] = 5 * 27 - 4 * 25
    k[27] = avg(first_n(20))
    return k


def num(s):
    return float(s.replace(',', '').replace('%', '').split()[0])


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        got = num(q['options'][q['correct']]['en'])
        exp = want[i]
        if abs(got - exp) > 1e-9:
            bad += 1
            print('row %2d key %-6s recomputed %s' % (i, got, exp))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
