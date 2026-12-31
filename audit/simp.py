"""Recompute every simplification row from its stem, then write its explanation."""
import json
import math
import re
import sys
from fractions import Fraction as Fr

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/simplification-bodmas/question-001.json'
LETTER = 'ABCD'


def fmt(v):
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return '%d/%d' % (v.numerator, v.denominator)


def body_of(stem):
    b = stem.split('Simplify:', 1)[-1].split('Find the value of', 1)[-1]
    b = re.sub(r'^The value of ', '', b).strip().rstrip('.')
    return re.sub(r'\s+is$', '', b).strip()


def to_python(expr):
    e = expr.replace('×', '*').replace('÷', '/').replace('−', '-').replace('²', '**2').replace('³', '**3')
    e = re.sub(r'(?<![\d/])(\d+)\s+(\d+)/(\d+)(?![\d/])', r'(\1+\2/\3)', e)     # mixed numbers
    e = re.sub(r'√([\d.]+)', r'SQRT(\1)', e)
    e = re.sub(r'(?<![\d.])(\d+)/(\d+)(?!\.\d)', r'FR(\1,\2)', e)                    # exact fractions
    return e


def eval_expr(expr):
    return Fr(eval(to_python(expr), {'__builtins__': {}},
                   {'SQRT': lambda x: math.sqrt(x), 'FR': lambda a, b: Fr(int(a), int(b))}))


def solve(stem):
    b = body_of(stem)
    if re.fullmatch(r'√[\d.]+', b):
        return ('sqrt-dec', Fr(round(math.sqrt(float(b[1:])), 6)).limit_denominator(10 ** 4))
    if '% of' in b:
        pct, num = b.split('% of')
        pct = pct.strip()
        p = Fr(pct) if re.fullmatch(r'[\d.]+', pct) else eval_expr(pct)
        return ('percent', Fr(p, 100) * Fr(num.strip()))
    if '²' in b or '³' in b:
        return ('power', eval_expr(b))
    if re.match(r'^\d+ \+ 1/\(', b):
        return ('continued', eval_expr(b))
    if '÷' in b and '/' in b:
        return ('fraction-divide', eval_expr(b))
    if '/' in b:
        return ('fraction-sum', eval_expr(b))
    return ('bodmas', eval_expr(b))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        try:
            w = solve(q['q']['en'])
        except Exception as exc:
            unknown.append((i, str(exc)[:70]))
            continue
        key = q['options'][q['correct']]['en'].strip()
        try:
            got = Fr(key)
        except Exception:
            got = Fr(float(key)).limit_denominator(10 ** 6)
        if got != w[1]:
            bad.append((i, w[0], fmt(w[1]), key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  row %d (%s): computed %s, key says %s' % b)
    for u in unknown:
        print('  unknown row %d: %s' % u)


if __name__ == '__main__':
    main()
