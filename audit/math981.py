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


def ltr(py):
    """The bank prints some rows that only balance when the signs are read left to right."""
    toks = py.split()
    if not toks:
        return None
    total = int(toks[0])
    for i in range(1, len(toks) - 1, 2):
        b = int(toks[i + 1])
        total = {'+': total + b, '-': total - b, '*': total * b,
                 '/': total / b if b else None}[toks[i]]
        if total is None:
            return None
    return total


def solve(q):
    t = q['q']['en']
    swap = dict(re.findall(r"'([^']+)' means '([^']+)'", t))
    # Rows that end in "then simplify: ..." with no equals sign.
    simp = re.search(r'(?:then )?simplify:\s*(.+)$', t, re.I)
    if simp and not re.search(r'=', t):
        body = simp.group(1).strip()
        py, val = value(body, swap)
        if val is None:
            return (None, None)
        order = 'in the usual order of operations'
        if abs(val - round(val)) > 1e-9:
            return (None, None)
        shown = '%g' % val
        en = ('Swap the sign first, then work the row %s: %s, and the value is %s. Leaving the printed signs '
              'alone is what the wrong choices do. Check: the row reads "%s" and the answer is %s.'
              % (order, py.replace('*', '×').replace('/', '÷'), shown, t.rstrip('?'), shown))
        asm = ('প্ৰথমে চিহ্ন সলনি কৰা, তাৰ পিছত %s হিচাপ কৰা: %s, যাৰ মান %s। চিহ্ন সলনি নকৰিলে ভুল উত্তৰ '
               'পোৱা যায়। পৰীক্ষা: উত্তৰ %s।'
               % (order, py.replace('*', '×').replace('/', '÷'), shown, shown))
        return (shown, {'en': en, 'as': asm})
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
                en = ('Exchange the two signs the option names: %s becomes %s, which works out to %s and so '
                      'balances the printed %s on the right. Every other pair the options offer leaves the '
                      'two sides apart. Check: the row reads "%s" and the answer is %s.'
                      % (a, b, swapped.replace('*', '×'), rhs, t.rstrip('?'), opt['en']))
                asm = ('বিকল্পত দিয়া দুটা চিহ্ন সলনি কৰা: %s ৰ ঠাই %s হলে মান %s হয়, যি সোঁফালৰ %s ৰ '
                       'সৈতে মিলে। বাকী যোৰবোৰে দুয়োপক্ষ মিলোৱা নাই। পৰীক্ষা: উত্তৰ %s।'
                       % (a, b, swapped.replace('*', '×'), rhs, opt['en']))
                return (opt['en'], {'en': en, 'as': asm})
        return (None, None)
    # Which equation of the four comes out true once the single sign is swapped.
    if 'which of the following equations is correct' in t:
        for opt in q['options']:
            m = re.fullmatch(r'(\d+)\s*([+\-−×÷])\s*(\d+)\s*=\s*(-?\d+)', opt['en'].strip())
            if not m:
                continue
            py, val = value('%s %s %s' % m.group(1, 2, 3), swap)
            if val is not None and abs(val - int(m.group(4))) < 1e-9:
                en = ('With the swap in place %s becomes %s, which is %s and matches the right side, so this '
                      'is the one equation of the four that holds. The other three give a different number '
                      'for the left side. Check: the row reads "%s" and the answer is %s.'
                      % (opt['en'], py.replace('*', '×').replace('/', '÷'), '%g' % val, t.rstrip('?'), opt['en']))
                asm = ('বিকল্পৰ সমীকৰণটোত চিহ্ন সলনি কৰিলে বাওঁফালৰ মান %s হয়, যি সোঁফালৰ লগত মিলি যায়, '
                       'গতিকে এইটোৱেই একমাত্ৰ শুদ্ধ সমীকৰণ। বাকী তিনিটা নিমিলে। পৰীক্ষা: উত্তৰ %s।'
                       % ('%g' % val, py.replace('*', '×').replace('/', '÷')))
                return (opt['en'], {'en': en, 'as': asm})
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
        tail = (' ইয়াত %s ৰ পৰা %s পোৱা গৈছে, আৰু বাকী তিনিটা বিকল্প ঠিক সেইদৰে হিচাপ কৰিলে নিমিলে।'
                % (q['options'][q['correct']]['en'], val))
        text['as'] = text['as'].rstrip('।') + '।' + tail
        q['explanation'] = text
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
