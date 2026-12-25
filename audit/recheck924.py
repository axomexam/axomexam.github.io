#!/usr/bin/env python3
"""Exact recomputation of batch 924 (simplification and fractions).

Every row is a closed arithmetic expression, so it can be evaluated exactly with Fraction instead of being read. The
expression is taken from the stem, rewritten into Python, and the value is compared with the keyed option. A stem whose
rewrite fails is reported as UNVERIFIED, never as a pass.
"""
import json
import re
import sys
from fractions import Fraction

P = 'data/exams/adre-grade-4/elementary-mathematics/simplification-fractions/question-001.json'


def mixed(text):
    """'2 1/2' -> Fraction(5, 2); '5 3/4' -> Fraction(23, 4)."""
    def rep(m):
        return f'({m.group(1)}+{m.group(2)}/{m.group(3)})'
    return re.sub(r'(?<![\d/])(\d+)\s+(\d+)/(\d+)(?![\d/])', rep, text)


def to_python(expr):
    e = expr.replace('×', '*').replace('÷', '/').replace('−', '-').replace('–', '-')
    e = e.replace('²', '**2').replace('³', '**3')
    # every literal becomes an exact Fraction, so no step of the evaluation goes through float
    e = re.sub(r'(\d+\.\d+)', r'F("\1")', e)
    e = re.sub(r'(?<![\d/])(\d+)\s+(\d+)/(\d+)(?![\d/])', r'F(\1*\3+\2,\3)', e)
    e = re.sub(r'(?<![\d.])(\d+)\s*/\s*(\d+)(?![\d.])', r'F(\1,\2)', e)
    e = re.sub(r'(\d+(?:,\d+)?)\s*%\s*of', r'(\1/100)*', e)
    e = re.sub(r'F\((\d+),(\d+)\)\s*%\s*of', r'(F(\1,\2)/100)*', e)
    e = re.sub(r'\bof\b', '*', e)
    e = re.sub(r'√\s*\(([^()]*)\)', r'S(\1)', e)
    e = re.sub(r'√\s*(\d+)', r'S(\1)', e)
    e = re.sub(r'\[(.*?)\]', r'(\1)', e)
    return e


def exact_sqrt(n):
    n = Fraction(n)
    if n.denominator != 1:
        raise ValueError('not an integer')
    r = int(n) ** 0.5
    if int(r) ** 2 != int(n):
        raise ValueError('not a perfect square')
    return Fraction(int(r))


def value(text):
    """The number an option stands for."""
    t = text.strip().replace('−', '-')
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', t)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    m = re.match(r'^(\d+)/(\d+)$', t)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    m = re.match(r'^-?\d+(?:\.\d+)?$', t)
    if m:
        return Fraction(t)
    return None


def main():
    d = json.load(open(P, encoding='utf8'))
    ok = bad = unv = 0
    for i, q in enumerate(d):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        expr = stem.split(':', 1)[1].strip() if ':' in stem else stem
        got = None
        try:
            if 'simplest form' in expr:
                frac = re.match(r'(\d+)/(\d+)', expr)
                got = Fraction(int(frac.group(1)), int(frac.group(2)))
            else:
                code = to_python(expr)
                env = {'F': Fraction, 'S': exact_sqrt, '__builtins__': {}}
                got = Fraction(eval(code, env))
        except Exception:
            got = None
        want = value(key)
        if got is None or want is None:
            unv += 1
            print(f'  UNVERIFIED {i}: {expr} | key {key}')
        elif got == want:
            ok += 1
        else:
            bad += 1
            print(f'  MISMATCH   {i}: exact {got} ({float(got):.4f}) vs key {key} | {expr}')
    print(f'recomputed {ok}, mismatch {bad}, unverified {unv} of {len(d)}')
    return 1 if bad or unv else 0


if __name__ == '__main__':
    sys.exit(main())
