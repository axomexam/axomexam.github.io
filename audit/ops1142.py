"""Batch 1142: evaluate every mathematical-operations row from its own stem and compare with the key."""
import json
import re
import sys
from fractions import Fraction

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/mathematical-operations/question-001.json'
OPS = '+-×÷'
WORD = {'plus': '+', 'minus': '-', 'times': '×', 'multiplied by': '×', 'divided by': '÷'}


def to_py(expr):
    return expr.replace('×', '*').replace('÷', '/').replace('−', '-')


def evaluate(expr):
    v = eval(to_py(expr), {'__builtins__': {}}, {})
    return Fraction(v).limit_denominator(10 ** 6)


def mapping(stem):
    """the substitutions the stem states"""
    m = {}
    for a, b in re.findall(r"'([^']+)'\s*means\s*'([^']+)'", stem):
        m[a.strip()] = b.strip()
    return m


def expression(stem):
    m = re.search(r'(?:value of|Simplify:)\s*(.+?)\.?$', stem.strip())
    return m.group(1).strip() if m else None


def substitute(expr, m):
    """replace each operator or code by what it means, left to right, without re-substituting"""
    out = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch == ' ':
            out.append(ch)
            i += 1
            continue
        # letter codes are single letters standing alone
        if ch.isalpha():
            j = i
            while j < len(expr) and expr[j].isalpha():
                j += 1
            tok = expr[i:j]
            out.append(m.get(tok, tok))
            i = j
            continue
        if ch in OPS:
            out.append(m.get(ch, ch))
            i += 1
            continue
        j = i
        while j < len(expr) and (expr[j].isdigit() or expr[j] == '.'):
            j += 1
        out.append(expr[i:j])
        i = j
    return ''.join(out)


def solve(i, stem, opts, key):
    if 'missing number' in stem:
        m = re.search(r'(?:number:)\s*(.+?)\s*=\s*(-?\d+)', stem)
        lhs, rhs = m.group(1), int(m.group(2))
        for v in range(0, 101):
            try:
                ok = evaluate(lhs.replace('?', str(v))) == rhs
            except ZeroDivisionError:
                continue
            if ok:
                return (str(v), 'missing', dict(lhs=lhs, rhs=rhs, v=v))
        return None
    expr = expression(stem)
    if expr is None:
        return None
    if 'means' in stem:
        m = mapping(stem)
        new = substitute(expr, m)
        v = evaluate(new)
        return (str(v), 'substitution', dict(expr=expr, m=m, new=new, v=v))
    v = evaluate(expr)
    return (str(v), 'simplify', dict(expr=expr, v=v))


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[1]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
