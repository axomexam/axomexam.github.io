#!/usr/bin/env python3
"""Recompute every mathematical-operations row from its own numbers."""
import json
import re
from fractions import Fraction

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/mathematical-operations/question-001.json'
qs = json.load(open(P, encoding='utf8'))

WORDS = {'multiplied by': '*', 'divided by': '/', 'plus': '+', 'minus': '-', 'multiplied': '*',
         'divided': '/', 'times': '*'}
SIGNS = ['+', '−', '×', '÷']


def mapping(stem):
    """The symbol-to-meaning table printed in the stem."""
    out = {}
    for sym, word in re.findall(r"'([+\-−×÷])'\s*means\s*'([^']+)'", stem):
        out[sym] = WORDS[word.strip().lower()]
    return out


def tokens(expr):
    return re.findall(r'\d+|[+−×÷]', expr.replace(' ', ''))


def evaluate(toks, table):
    """Value of the expression: each sign is replaced by its new meaning, then the usual precedence applies."""
    t = [table[x] if x in table else Fraction(x) for x in toks]
    i = 0
    while i < len(t):
        if t[i] in ('*', '/'):
            t[i - 1:i + 2] = [apply(t[i], t[i - 1], t[i + 1])]
            i = max(i - 2, 0)
        else:
            i += 1
    v = t[0]
    i = 1
    while i < len(t):
        v = apply(t[i], v, t[i + 1])
        i += 2
    return int(v) if v == int(v) else v


def apply(op, a, b):
    a, b = Fraction(a), Fraction(b)
    return {'*': a * b, '/': a / b, '+': a + b, '-': a - b}[op]


def formula(stem):
    m = re.search(r'#\s*b\s*=\s*([^,]+),', stem)
    return m.group(1).strip() if m else None


def fval(f, a, b):
    e = f.replace('²', '**2').replace('×', '*').replace('−', '-').replace('÷', '/')
    e = re.sub(r'(?<![\w)])(\d)(?=[ab])', r'\1*', e)
    e = re.sub(r'([ab])(?=[\d(])', r'\1*', e)
    e = re.sub(r'\)(?=[\d(ab])', ')*', e)
    e = re.sub(r'(\d)(?=\()', r'\1*', e)
    return eval(e, {}, {'a': a, 'b': b})


def solve(q):
    """(value, kind, detail) for one row."""
    stem = q['q']['en']
    if '#' in stem:
        f = formula(stem)
        a, b = map(int, re.search(r'value of (\d+) # (\d+)', stem).groups())
        return fval(f, a, b), 'hash', (f, a, b)
    m = re.search(r'value of ([\d\s+−×÷]+)\.', stem)
    if m:
        tbl = mapping(stem)
        toks = tokens(m.group(1))
        return evaluate(toks, tbl), 'symbol', (tbl, toks)
    m = re.search(r'If (\d+) ([+−×÷]) (\d+) = (\d+), (\d+) ([+−×÷]) (\d+) = (\d+), then (\d+) ([+−×÷]) (\d+)', stem)
    if m:
        a, s1, b, r1, c, s2, d, r2, e, s3, f2 = m.groups()
        a, b, r1, c, d, r2, e, f2 = map(int, (a, b, r1, c, d, r2, e, f2))
        for name, fn in [('a-b', lambda x, y: x - y), ('a*b+2', lambda x, y: x * y + 2),
                         ('a+b-12', lambda x, y: x + y - 12)]:
            if fn(a, b) == r1 and fn(c, d) == r2:
                return fn(e, f2), 'pattern', (name, e, f2)
    raise ValueError(stem)


if __name__ == '__main__':
    wrong = []
    kinds = {}
    for i, q in enumerate(qs):
        v, kind, detail = solve(q)
        kinds[kind] = kinds.get(kind, 0) + 1
        key = q['options'][q['correct']]['en']
        if str(v) != key:
            wrong.append((i, v, key))
    print('rows', len(qs), 'kinds', kinds, 'wrong', len(wrong))
    for w in wrong:
        print('  ', w)
