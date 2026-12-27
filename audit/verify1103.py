"""Batch 1103: recompute every interest key from its own stem."""
import json
import sys

F = 'data/exams/assam-police/elementary-mathematics/simple-compound-interest/question-001.json'


def si(p, r, t):
    return p * r * t / 100


def amount(p, r, t):
    return p * (1 + r / 100) ** t


def keys():
    k = {}
    k[0] = si(5000, 8, 2)
    k[1] = si(12000, 5, 3)
    k[2] = 1600 * 100 / (8000 * 10)
    k[3] = 1200 * 100 / (10000 * 3)
    k[4] = 1500 * 100 / (6 * 5)
    k[5] = 6000 + si(6000, 10, 2)
    k[6] = si(2000, 12, 0.5)
    k[7] = 400 * 100 / (5 * 2)
    k[8] = si(5000, 4, 3) + si(3000, 5, 3)
    k[9] = amount(10000, 10, 2) - 10000
    k[10] = amount(8000, 5, 2) - 8000
    k[11] = amount(1000, 10, 3) - 1000
    k[12] = amount(20000, 6, 2) - 20000
    k[13] = (amount(5000, 10, 2) - 5000) - si(5000, 10, 2)
    k[14] = (amount(10000, 5, 2) - 10000) - si(10000, 5, 2)
    k[15] = 40 / (0.10 ** 2)
    k[16] = amount(10000, 5, 2) - 10000
    k[17] = amount(8000, 10, 2) - 8000
    k[18] = amount(15000, 10, 2)
    k[19] = ((12100 / 10000) ** 0.5 - 1) * 100
    k[20] = 20 / (0.10 ** 2)
    k[21] = 100 / 10
    k[22] = 200 / 10
    k[23] = 100 / 12.5
    k[24] = amount(4000, 10, 2) - 4000
    k[25] = amount(25000, 12, 2) - 25000
    k[26] = (amount(16000, 5, 2) - 16000) - si(16000, 5, 2)
    k[27] = amount(15000, 4, 2) - 15000
    return k


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        words = q['options'][q['correct']]['en'].split()
        tok = next(w for w in words if any(c.isdigit() for c in w))
        got = float(tok.replace('Rs', '').replace('%', '').replace(',', ''))
        if abs(got - round(want[i], 2)) > 0.01:
            bad += 1
            print('row %2d key %-8s recomputed %.2f' % (i, got, want[i]))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
