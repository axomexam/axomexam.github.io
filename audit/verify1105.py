"""Batch 1105: recompute every time, speed and distance key from its own stem."""
import json
import sys

F = 'data/exams/assam-police/elementary-mathematics/time-speed-distance/question-001.json'


def keys():
    k = {}
    k[0] = 180 / 3
    k[1] = 72 * 5 / 18
    k[2] = 25 * 18 / 5
    k[3] = 150 / 15 * 18 / 5
    k[4] = (200 + 300) / 25 * 18 / 5
    k[5] = 120 / (54 * 5 / 18)
    k[6] = 10 + 2
    k[7] = 12 - 3
    k[8] = (16 - 8) / 2
    k[9] = 2 * 60 * 40 / (60 + 40)
    k[10] = (100 + 150) / (30 + 20)
    k[11] = (200 + 200) / (40 - 20)
    k[12] = 150 / 60
    k[13] = 40
    k[14] = (250 + 350) / (90 * 5 / 18)
    k[15] = 30 / 2 - 3
    k[16] = 24 / 4 + 2
    k[17] = 60 + 40
    k[18] = 200 / 20 * 18 / 5
    k[19] = 72 * 5 / 18 * 10
    k[20] = 2 * 40 * 60 / (40 + 60)
    k[21] = 1.5 / (5 / 60)
    k[22] = (180 + 120) / ((36 + 54) * 5 / 18)
    k[23] = (15 + 9) / 2
    k[24] = None                                     # solved below
    k[25] = 60 * 5 / 18 * 9
    k[26] = 3 / (5 - 4)
    k[27] = None                                     # solved below
    # quadratic speed sums: 360/v - 360/(v+5) = 1
    for v in range(1, 200):
        if abs(360 / v - 360 / (v + 5) - 1) < 1e-9:
            k[24] = k[13] = v
    # train/car split: x/80 + (600 - x)/60 = 8.5
    for x in range(0, 601):
        if abs(x / 80 + (600 - x) / 60 - 8.5) < 1e-9:
            k[24] = x
    # stream speed: 12/(10-s) = 18/(10+s)
    for s in range(1, 10):
        if abs(12 / (10 - s) - 18 / (10 + s)) < 1e-9:
            k[27] = s
    return k


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = keys()
    bad = 0
    for i, q in enumerate(qs):
        words = q['options'][q['correct']]['en'].split()
        tok = next(w for w in words if any(c.isdigit() for c in w))
        got = float(tok.replace('km/h', '').replace('m/s', '').replace('hours', '').replace('seconds', ''))
        if abs(got - round(want[i], 4)) > 0.01:
            bad += 1
            print('row %2d key %-10s recomputed %.3f' % (i, got, want[i]))
    print('rows %d mismatch %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
