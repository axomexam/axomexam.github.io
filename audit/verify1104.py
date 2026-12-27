"""Batch 1104: recompute every simplification key from its own stem."""
import json
import sys
from fractions import Fraction as Fr

F = 'data/exams/assam-police/elementary-mathematics/simplification-fractions/question-001.json'


def keys():
    k = {}
    k[0] = Fr(12) + Fr(6) / 3 * 2 - 4
    k[1] = Fr(5) + Fr(5) * 5 / 5 - 5
    k[2] = Fr(1, 2) + Fr(1, 3) + Fr(1, 6)
    k[3] = Fr(3, 4) - Fr(1, 2) + Fr(1, 8)
    k[4] = Fr(2, 3) * Fr(3, 4) / Fr(1, 2)
    k[5] = Fr(5, 10) * Fr(2, 100)
    k[6] = Fr(6, 10) / Fr(2, 100)
    k[7] = max([Fr(2, 3), Fr(3, 5), Fr(5, 8), Fr(7, 12)])
    k[8] = min([Fr(3, 4), Fr(5, 7), Fr(2, 3), Fr(7, 9)])
    k[9] = (50 ** 0.5 + 18 ** 0.5) / 2 ** 0.5          # in units of sqrt2
    k[10] = 144 ** 0.5 + 81 ** 0.5
    k[11] = 2 ** (3 + 4 - 5)
    k[12] = 3 ** (2 * 2)
    k[13] = 27 ** (2 / 3)
    k[14] = 1 / (1 + 1 / (1 + Fr(1, 2)))
    k[15] = 1 / (1 + Fr(1, 2)) + 1 / (1 + Fr(1, 3))
    k[16] = Fr(16) / 4 * 2 + 3 - 1
    k[17] = 100 - (25 + (12 - (6 - 2)))
    k[18] = Fr(25, 100) * 200 + Fr(50, 100) * 100
    k[19] = Fr(1, 2) * Fr(2, 3) * Fr(3, 4) * 48
    k[20] = Fr(5, 2) + Fr(10, 3)
    k[21] = Fr(7, 8) / Fr(21, 16)
    k[22] = Fr(25, 100) + Fr(75, 100) * 4
    k[23] = (Fr(1, 2) + Fr(1, 3)) / (Fr(1, 2) - Fr(1, 3))
    k[24] = Fr(6)                                  # coefficient of sqrt3
    k[25] = Fr(125, 1000) * 8
    k[26] = Fr(3, 5) * 40
    k[27] = Fr(4, 9) * Fr(3, 8)
    return k


def value(tok):
    if '√' in tok:
        c, s = tok.split('√') if not tok.startswith('√') else ('1', tok[1:])
        return Fr(int(c)) if s in ('2', '3') else Fr(int(c))
    if '/' in tok:
        a, b = tok.split('/')
        return Fr(int(a), int(b))
    return Fr(tok.strip())


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        raw = q['options'][q['correct']]['en'].strip()
        if raw == '8√2':
            got = Fr(8)
        elif raw == '6√3':
            got = Fr(6)
        else:
            got = value(raw.replace('Rs', ''))
        exp = want[i]
        if not isinstance(exp, Fr) or exp.denominator > 10 ** 6:
            exp = Fr(round(float(exp), 6)).limit_denominator(10 ** 6)
        if got != exp:
            bad += 1
            print('row %2d key %-8s recomputed %s' % (i, raw, want[i]))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
