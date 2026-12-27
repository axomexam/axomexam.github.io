"""Batch 1106: recompute every time and work key from its own stem."""
import json
import sys
from fractions import Fraction as Fr

F = 'data/exams/assam-police/elementary-mathematics/time-work/question-001.json'


def keys():
    k = {}
    k[0] = 1 / (Fr(1, 10) + Fr(1, 15))
    k[1] = 1 / (Fr(1, 12) + Fr(1, 18))
    k[2] = 1 / (Fr(1, 6) - Fr(1, 10))
    k[3] = 1 - 6 * (Fr(1, 20) + Fr(1, 30))
    k[4] = Fr(15 * 20, 20)
    k[5] = Fr(12 * 15, 10)
    k[6] = 1 / (2 * (Fr(1, 12) / 3))                # A = 2 parts of 3
    k[7] = 1 / (2 * (Fr(1, 10) / 5))                # B = 2 parts of 5
    k[8] = 1 / (Fr(1, 6) + Fr(1, 4))                # hours
    k[9] = 1 / (Fr(1, 10) - Fr(1, 15))
    k[10] = 5 * 3
    k[11] = 1 / ((Fr(1, 12) + Fr(1, 15) + Fr(1, 20)) / 2)
    k[12] = 1 / (Fr(1, 12) + Fr(1, 15) + Fr(1, 20))
    k[13] = Fr(2, 5) * 750                          # B's share of 3:2
    k[14] = Fr(24 * 16 - 24 * 4, 16)
    k[15] = 1 / ((Fr(2, 3)) / 6 - Fr(1, 15))
    k[16] = 1 / (Fr(1, 12) + Fr(1, 15) - Fr(1, 20))
    k[17] = (1 - 5 * (Fr(1, 25) + Fr(1, 20))) / Fr(1, 20)
    k[18] = Fr(25) / Fr(125, 100)
    k[19] = 15                                      # 7 pairs = 35/36, day 15 completes
    k[20] = 1 / (Fr(1, 6) - Fr(1, 8))
    k[21] = Fr(20 * 30, 12)
    k[22] = 1 / (Fr(1, 12) - Fr(1, 20))
    k[23] = (1 - 6 * (Fr(1, 20) + Fr(1, 30))) / Fr(1, 30)
    k[24] = (1 - 4 * Fr(1, 10)) / (Fr(1, 10) - Fr(1, 15))
    k[25] = Fr(8) / Fr(2, 5)
    k[26] = Fr(8 * 12, 6)
    k[27] = (1 - 2 * (Fr(1, 12) + Fr(1, 24))) / (Fr(1, 12) + Fr(1, 24) + Fr(1, 8))
    return k


def option_value(raw):
    if 'min' in raw and 'h' in raw:                  # "2 h 24 min"
        part = raw.replace('min', '').strip()
        h, m = part.split('h')
        return Fr(int(h.strip())) + Fr(int(m.strip()), 60)
    tok = (raw.replace('days', '').replace('day', '').replace('men', '')
              .replace('Rs', '').replace('minutes', '').replace('hours', '')
              .replace('hour', '').strip())
    if '/' in tok:
        a, b = tok.split('/')
        return Fr(int(a), int(b))
    return Fr(tok)


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        got = option_value(q['options'][q['correct']]['en'])
        exp = want[i]
        if not isinstance(exp, Fr):
            exp = Fr(round(float(exp), 4)).limit_denominator(10 ** 4)
        if got != exp:
            bad += 1
            print('row %2d key %-12s recomputed %s' % (i, q['options'][q['correct']]['en'], exp))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
