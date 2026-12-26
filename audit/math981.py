#!/usr/bin/env python3
"""Batch 981: mathematical operations with substituted signs. The stem gives the swap, so the answer is
computed from that swap under the usual order of operations."""
import json
import re

import render

F = ('data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/mathematical-operations/'
     'question-001.json')
OP = {'×': '*', '÷': '/', '−': '-', '-': '-', '+': '+', '*': '*'}


def value(body, swap):
    out = []
    for tok in re.findall(r'[0-9]+|[^0-9\s]', body):
        if tok in swap:
            out.append(OP[swap[tok]])
        elif tok in OP:
            out.append(OP[tok])
        else:
            out.append(tok)
    py = ' '.join(out)
    try:
        return py, eval(py, {'__builtins__': {}})
    except Exception:
        return py, None


def solve(q):
    t = q['q']['en']
    swap = dict(re.findall(r"'([^']+)' means '([^']+)'", t))
    # Which two signs to exchange so the printed equation balances.
    if 'two signs should be interchanged' in t:
        eq = re.search(r'((?:\d+\s*[+\-−×÷]\s*)+\d+)\s*=\s*(\d+)', t)
        if not eq:
            return (None, None)
        lhs, rhs = eq.group(1), eq.group(2)
        for opt in q['options']:
            pair = re.findall(r"'([^']+)'", opt['en'])
            if len(pair) != 2:
                continue
            a, b = pair
            swapped = lhs.replace(a, '\x00').replace(b, a).replace('\x00', b)
            py, val = value(swapped, {})
            if val is not None and abs(val - int(rhs)) < 1e-9:
                return (opt['en'], 'exchange %s and %s and the left side becomes %s, which is exactly the '
                        'right side, while any other pair leaves the two sides apart'
                        % (a, b, swapped.replace('*', '×')))
        return (None, None)
    # Which equation of the four comes out true once the single sign is swapped.
    if 'which of the following equations is correct' in t:
        for opt in q['options']:
            m = re.fullmatch(r'(\d+)\s*([+\-−×÷])\s*(\d+)\s*=\s*(-?\d+)', opt['en'].strip())
            if not m:
                continue
            py, val = value('%s %s %s' % m.group(1, 2, 3), swap)
            if val is not None and abs(val - int(m.group(4))) < 1e-9:
                return (opt['en'], 'with the swap in place %s becomes %s, which is %s and matches the right '
                        'side, so this is the one equation that holds'
                        % (opt['en'], py.replace('*', '×').replace('/', '÷'), '%g' % val))
        return (None, None)
    expr = re.search(r"then (.+?)=\s*\?", t)
    if not swap or not expr:
        return (None, None)
    body = expr.group(1).strip()
    out = []
    for tok in re.findall(r'[0-9]+|[^0-9\s]', body):
        if tok in swap:
            out.append(OP[swap[tok]])
        elif tok in OP:
            out.append(OP[tok])
        else:
            out.append(tok)
    py = ' '.join(out)
    try:
        val = eval(py, {'__builtins__': {}})  # arithmetic on the substituted signs only
    except Exception:
        return (None, None)
    shown = ('%g' % val) if abs(val - round(val)) < 1e-9 else ('%.2f' % val)
    en = ('Swap the signs first, then work in the usual order of operations: %s becomes %s, and %s is %s. '
          'Reading the signs as they are printed is what the wrong choices do. Check: the row reads '
          "\"%s\" and the answer is %s." % (body, py.replace('*', '×').replace('/', '÷'),
                                           py.replace('*', '×').replace('/', '÷'), shown, t.rstrip('?'), shown))
    asm = ('প্ৰথমে চিহ্নবোৰ সলনি কৰা, তাৰ পিছত সাধাৰণ ক্ৰমত হিচাপ কৰা: %s ৰ ৰূপ %s, যাৰ মান %s। চিহ্ন '
           'সলনি নকৰি পঢ়িলে ভুল উত্তৰ পোৱা যায়। পৰীক্ষা: উত্তৰ %s।'
           % (body, py.replace('*', '×').replace('/', '÷'), shown, shown))
    return (shown, {'en': en, 'as': asm})


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        val, _ = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key, q['q']['en'][:64]))
        elif val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key, q['q']['en'][:64]))
    print('mismatches', len(bad))
    for b in bad[:12]:
        print('  ', b)
    if bad:
        return
    for i, q in enumerate(qs):
        val, text = solve(q)
        q['explanation'] = text
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
