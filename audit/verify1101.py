"""Batch 1101: recompute every profit, loss and discount key from its own stem."""
import json
import sys

F = 'data/exams/assam-police/elementary-mathematics/profit-loss/question-001.json'


def keys():
    k = {}
    k[0] = (500 - 400) / 400 * 100
    k[1] = (250 - 200) / 250 * 100
    k[2] = 600 * 100 / 120
    k[3] = 720 * 90 / 100
    k[4] = 1200 * 75 / 100
    k[5] = 100 - (100 - 20) * (100 - 10) / 100
    k[6] = 25 / 75 * 100
    k[7] = 200 / 800 * 100
    k[8] = -(20 * 20) / 100
    k[9] = (15 - 12) / 12 * 100
    k[10] = 720 * 100 / 90
    k[11] = (950 * 100 / 95) * 105 / 100
    k[12] = ((500 * 80 / 100) - 320) / 320 * 100
    k[13] = 800 * 0.90 * 0.95
    k[14] = (140 * 75 / 100 - 100) / 100 * 100
    k[15] = 2000 * 112.5 / 100
    k[16] = 5000 * 92 / 100
    k[17] = 1120 * 100 / 112
    k[18] = (110 - 90) / 90 * 100
    k[19] = (5 - 4) / 4 * 100
    k[20] = -(25 * 25) / 100
    k[21] = 11 / 22 * 100
    k[22] = 375 * 120 / 100
    k[23] = 40 / 2
    k[24] = (6 - 5) / 5 * 100
    k[25] = ((11 / 10) - (10 / 11)) / (10 / 11) * 100
    k[26] = (600 * 90 / 100) * 100 / 120
    k[27] = 100 / 0.25
    return k


def parse(tok):
    tok = tok.replace('Rs', '').replace('%', '').replace(',', '').strip()
    if '/' in tok:
        a, b = tok.split('/')
        return int(a) / int(b)
    return float(tok)


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        words = q['options'][q['correct']]['en'].split()
        tok = next(w for w in words if any(c.isdigit() for c in w))
        got = parse(tok)
        exp = want[i]
        if abs(abs(got) - abs(exp)) > 0.02:
            bad += 1
            print('row %2d key %-8s recomputed %.4f  (%s)' % (i, got, exp, q['q']['en'][:60]))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
