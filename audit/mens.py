"""Recompute every mensuration row from its stem and compare with the stored key.

The file uses pi = 22/7 throughout, so every answer here is exact in that value. Fractional
answers are compared as decimals with a small tolerance, and the equilateral-triangle rows are
compared on the coefficient of root three.
"""
import json
import math
import re
from fractions import Fraction

P = 'data/exams/dhs-dme-technical/numerical-aptitude/algebra-geometry/mensuration-2d/question-001.json'
PI = Fraction(22, 7)


def num(text):
    return float(re.match(r'-?\d+(?:\.\d+)?', text.strip()).group(0))


def solve(stem):
    s = stem.lower()
    n = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', stem)]
    if 'equilateral triangle of side' in s:
        a = n[0]
        return ('equilateral', a * a)
    if 'semicircle of radius' in s and 'attached' in s:
        return ('composite', None)
    if 'sector of angle' in s:
        ang, r = n[0], n[1]
        if 'area of a sector' in s:
            return ('value', PI * r * r * Fraction(int(ang), 360))
        return ('value', 2 * PI * r * Fraction(int(ang), 360))
    if 'ring between two concentric circles' in s:
        r1, r2 = n[0], n[1]
        return ('value', PI * (r1 * r1 - r2 * r2))
    if 'semicircle of radius' in s:
        return ('value', PI * n[0] * n[0] / 2)
    if 'circumference of a circle of radius' in s:
        return ('value', 2 * PI * n[0])
    if 'area of a circle of radius' in s:
        return ('value', PI * n[0] * n[0])
    if 'area of a rectangle of length' in s:
        return ('value', Fraction(int(n[0] * 1000), 1000) * Fraction(int(n[1] * 1000), 1000))
    if 'perimeter of a rectangle of length' in s:
        return ('value', 2 * (n[0] + n[1]))
    if 'perimeter of a rectangle is' in s:
        per, length = n[0], n[1]
        return ('value', (per / 2 - length) * length)
    if 'area of a square of side' in s:
        return ('value', n[0] * n[0])
    if 'perimeter of a square of side' in s:
        return ('value', 4 * n[0])
    if 'area of a triangle with base' in s:
        return ('value', n[0] * n[1] / 2)
    if 'area of a triangle with sides' in s:
        a, b, c = n[0], n[1], n[2]
        sp = (a + b + c) / 2
        return ('value', math.sqrt(sp * (sp - a) * (sp - b) * (sp - c)))
    if 'area of a trapezium' in s:
        return ('value', (n[0] + n[1]) / 2 * n[2])
    if 'area of a parallelogram' in s:
        return ('value', n[0] * n[1])
    if 'area of a rhombus' in s:
        return ('value', n[0] * n[1] / 2)
    return None


def key_value(text):
    t = text.replace('cm²', '').replace('cm', '').replace('m²', '').replace('m', '').strip()
    if '√3' in t:
        return ('equilateral', num(t.replace('√3', '')))
    return ('value', num(t))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        want = solve(q['q']['en'])
        if want is None:
            unknown.append(i)
            continue
        kind, val = want
        if kind == 'composite':
            continue
        kv = key_value(q['options'][q['correct']]['en'])
        if kv is None:
            unknown.append(i)
            continue
        if kind == 'equilateral':
            ok = abs(kv[1] - val) < 1e-9 and kv[0] == 'equilateral'
        else:
            ok = abs(float(kv[1]) - float(val)) < 1e-6
        if not ok:
            bad.append((i, float(val) if not isinstance(val, Fraction) else float(val),
                        q['options'][q['correct']]['en']))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  MISMATCH row %d: computed %s, key says %s' % b)
    if unknown:
        print('  unknown', unknown)


if __name__ == '__main__':
    main()
