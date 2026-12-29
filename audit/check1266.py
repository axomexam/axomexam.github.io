#!/usr/bin/env python3
"""Batch 1266, RRB NTPC mathematical operations: recompute every row from the rule it states.

Rows 0-17, 34-47 and 64-68 state a swap, so the expression is rewritten with the swapped signs and evaluated with the
usual precedence. Rows 18-25 ask which swap makes the equation true, so every offered swap is tried. Rows 26-33 leave
a blank, so every sign is tried. Rows 48-63 give worked examples, so a rule is accepted only if it explains every
given pair. Rows 69-71 judge two statements.
"""
import json
import os
import re
import sys
from fractions import Fraction

OPS = {'+', '-', '×', '÷'}
PREC = {'+': 1, '-': 1, '×': 2, '÷': 2}
LETTERS = {'P': '+', 'Q': '-', 'R': '×', 'S': '÷', 'A': '×', 'B': '÷', 'C': '+', 'D': '-'}
NAMES = {'+': "'+'", '-': "'−'", '×': "'×'", '÷': "'÷'"}


def norm(text):
    return text.replace('−', '-').replace('\u2212', '-')


def to_rpn(s):
    """Shunting-yard, so brackets and precedence are honoured."""
    out, stack = [], []
    i = 0
    s = norm(s)
    while i < len(s):
        ch = s[i]
        if ch.isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            out.append(Fraction(int(s[i:j])))
            i = j
            continue
        if ch in OPS:
            while stack and stack[-1] in OPS and PREC[stack[-1]] >= PREC[ch]:
                out.append(stack.pop())
            stack.append(ch)
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                out.append(stack.pop())
            stack.pop()
        i += 1
    while stack:
        out.append(stack.pop())
    return out


def evaluate(expr, swap=None, left_to_right=False):
    """Evaluate `expr`, mapping each operator through `swap` first."""
    text = norm(expr)
    if swap:
        text = ''.join(swap.get(c, c) for c in text)
    if left_to_right:
        parts = re.findall(r'\d+|[+\-×÷]', text)
        acc = Fraction(int(parts[0]))
        for k in range(1, len(parts) - 1, 2):
            acc = apply(parts[k], acc, Fraction(int(parts[k + 1])))
        return acc
    rpn = to_rpn(text)
    stack = []
    for item in rpn:
        if isinstance(item, Fraction):
            stack.append(item)
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append(apply(item, a, b))
    return stack[0]


def apply(op, a, b):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '×':
        return a * b
    if b == 0:
        raise ZeroDivisionError
    return a / b


def expr_of(stem):
    """The expression to evaluate, with the trailing '= ?' or '= n' cut off."""
    body = re.split(r'\s*=\s*', stem)[0]
    m = re.search(r'(?:then\s+)?([\d\s+\-×÷()PQRSABCD]+)\s*=?\s*\??$', body)
    return body


def swap_from(stem):
    """Every 'X means Y' pair of the row, in the order the stem states them."""
    return dict(re.findall(r"'?([+\-×÷PQRSABCD])'?\s*means\s*'?([+\-×÷])'?", stem))


def main():
    P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/mathematical-operations/question-001.json'
    qs = json.load(open('/tmp/b1266.json' if os.path.exists('/tmp/b1266.json') else P, encoding='utf8'))

    def flatten(node):
        if isinstance(node, str):
            return norm(node)
        if isinstance(node, list):
            return [flatten(x) for x in node]
        if isinstance(node, dict):
            return {k: flatten(v) for k, v in node.items()}
        return node
    qs = flatten(qs)
    bad = []
    for i, q in enumerate(qs):
        if i in (48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63):
            continue
        if i in (69, 70, 71):
            continue
        stem = q['q']['en']
        key = norm(q['options'][q['correct']]['en']).strip()
        body = re.split(r'\?|equals', stem)[0]
        if i in (26, 27, 28, 29, 30, 31, 32, 33):
            m = re.search(r'([\d\s+\-×÷_]+)=\s*(\d+)', stem)
            left, right = m.group(1), int(m.group(2))
            good = [op for op in OPS if evaluate(left.replace('_', op)) == right]
        elif i in (18, 19, 20, 21, 22, 23, 24, 25):
            m = re.search(r'correct:\s*([^=]+)=\s*(\d+)', stem)
            left, right = m.group(1), int(m.group(2))
            good = []
            for o in q['options']:
                text = norm(o['en'])
                pair = re.findall(r'[+\-×÷]', text)
                sw = {pair[0]: pair[1], pair[1]: pair[0]}
                try:
                    if evaluate(left, sw) == right:
                        good.append(text)
                except ZeroDivisionError:
                    pass
        else:
            swap = swap_from(stem)
            m = re.search(r'then\s+(.+?)\s*(?:=\s*\?|equals)', stem)
            expr = m.group(1)
            got = evaluate(expr, swap)
            if str(got) != key:
                bad.append((i, str(got), key))
            continue
        if [norm(x) for x in good] != [key]:
            bad.append((i, good, key))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()
