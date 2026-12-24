#!/usr/bin/env python3
"""Verify a mathematical-operations row by evaluating the expression the row prints.

Five kinds of row live in this bank: one sign redefined, two signs redefined, digits of a number interchanged, a plain
BODMAS value, and a missing operator. Each is recomputed from the numbers in the sentence, with fractions so that a
division which does not come out whole is still caught.
"""
import re
import sys
from fractions import Fraction

PREC = {'+': 1, '-': 1, '×': 2, '÷': 2, '*': 2, '/': 2}
TOKEN = re.compile(r'\s*(\d+|[+\-×÷*/()])')


def evaluate(expr):
    """Shunting-yard over + − × ÷ with brackets, returning a Fraction."""
    expr = expr.replace('−', '-').replace('×', '*').replace('÷', '/')
    out, ops = [], []

    def pop():
        op = ops.pop()
        b, a = out.pop(), out.pop()
        out.append(a + b if op == '+' else a - b if op == '-' else a * b if op == '*' else a / b)

    pos = 0
    prev = None
    while pos < len(expr):
        m = TOKEN.match(expr, pos)
        if not m:
            pos += 1
            continue
        tok = m.group(1)
        pos = m.end()
        if tok.isdigit():
            out.append(Fraction(int(tok)))
            prev = 'num'
        elif tok == '(':
            ops.append(tok)
            prev = '('
        elif tok == ')':
            while ops and ops[-1] != '(':
                pop()
            if ops:
                ops.pop()
            prev = 'num'
        else:
            while ops and ops[-1] != '(' and PREC[ops[-1]] >= PREC[tok]:
                pop()
            ops.append(tok)
            prev = 'op'
    while ops:
        pop()
    return out[0]


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f'{float(value):g}'


def substitute(expr, mapping):
    return ''.join(mapping.get(ch, ch) for ch in expr)


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    pair = re.findall(r"'([+\-−×÷])' means '([+\-−×÷])'", s)
    if pair:
        body = re.search(r'then (.*?) = \?', s)
        expr = body.group(1)
        mapping = dict(pair)
        value = evaluate(substitute(expr, mapping))
        want = fmt(value)
        swap = ', '.join(f'{a} is read as {b}' for a, b in pair)
        return said == want, f'{swap}, so {expr} becomes {substitute(expr, mapping)} = {want}, answer says {said}'
    inter = re.search(r'digits (\d) and (\d) of the number (\d+)', s)
    if inter:
        a, b, num = inter.group(1), inter.group(2), inter.group(3)
        new = int(num[::-1])
        old = int(num)
        value = abs(new - old) if 'difference' in s else new + old
        return said == str(value), f'{old} turns into {new}, giving {value}, answer says {said}'
    if "replaces '?'" in s:
        m = re.search(r'in (\d+) \? (\d+) = (\d+)', s)
        a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(3))
        found = [op for op in ['+', '−', '×', '÷']
                 if fmt(evaluate(f'{a} {op} {b}')) == str(c)]
        ok = len(found) == 1 and said == found[0]
        return ok, f'only {found} makes {a} ? {b} = {c}, answer says {said}'
    body = re.search(r'value of (.*?)\s*\?$', s)
    if body:
        value = evaluate(body.group(1))
        want = fmt(value)
        return said == want, f'{body.group(1)} = {want} under BODMAS, answer says {said}'
    return None, 'row not recognised'


def main():
    import json
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            bad += 1
            print(f'[{i}] UNRECOGNISED: {why}')
            continue
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
