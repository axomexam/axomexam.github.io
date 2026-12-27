"""Batch 1102: recompute every ratio and proportion key from its own stem."""
import json
import sys
from fractions import Fraction

F = 'data/exams/assam-police/elementary-mathematics/ratio-proportion/question-001.json'


def mean_prop(a, b):
    return (a * b) ** 0.5


def keys():
    k = {}
    k[0] = '3 : 5'
    k[1] = 1200 * 3 // 5
    k[2] = 5 * 12 // 4
    k[3] = 8 * 9 // 3
    k[4] = 8 * 8 // 4
    k[5] = mean_prop(9, 16)
    k[6] = '8 : 15'
    k[7] = '9 : 16'
    k[8] = 48 * 5 // 12
    k[9] = 63 * 4 // 7
    k[10] = 6 * 15 // 18
    k[11] = '5 : 4'
    k[12] = 5000 * 5 // 10
    k[13] = 27 * 5 // 3
    k[14] = mean_prop(4, 25)
    k[15] = 12 * 12 // 9
    k[16] = 7 * 15 // 5
    k[17] = '8 : 15'
    k[18] = (3 * 7 - 5 * 5) / (5 - 7)          # 7(3+x) = 5(5+x)
    k[19] = 45 * 4 // 9
    k[20] = '6 : 1'
    k[21] = 2 * ((3 * 9 - 4 * 9) / (4 * 2 - 3 * 3))
    k[22] = '9 : 7'
    k[23] = 40 * 3 // 5
    k[24] = mean_prop(0.4, 0.9)
    k[25] = '17 : 11'
    k[26] = 810 * 3 // 9
    k[27] = 12 * 12 // 8
    return k


def parse(tok):
    tok = tok.replace('rupees', '').replace('litres', '').replace('years', '').replace('%', '').strip()
    if ':' in tok:
        a, b = [x.strip() for x in tok.split(':')]
        return str(Fraction(int(a), int(b)))
    return float(tok)


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        raw = q['options'][q['correct']]['en']
        tok = raw
        for w in ('rupees', 'litres', 'years'):
            tok = tok.replace(w, '')
        if ':' in tok:
            a, b = [x.strip() for x in tok.split(':')[:2]]
            got = str(Fraction(int(a), int(b)))
        else:
            got = float(tok.strip())
        exp = want[i]
        if isinstance(exp, str) and ':' in exp:
            a, b = [x.strip() for x in exp.split(':')]
            ok = got == str(Fraction(int(a), int(b)))
        else:
            ok = abs(float(got) - float(exp)) < 1e-6
        if not ok:
            bad += 1
            print('row %2d key %-10s recomputed %s' % (i, raw, exp))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
