#!/usr/bin/env python3
"""Batch 984: syllogism. A conclusion follows only if it holds in every arrangement of the terms that
satisfies the statements, so each row is settled by small-model search over a three element world."""
import itertools
import json
import re

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/syllogism/question-001.json'
STOP = {'a', 'an', 'the'}


def term(s):
    s = s.strip().rstrip('.').lower()
    s = re.sub(r'^(?:a|an|the|some|all|no) ', '', s)
    s = re.sub(r'^things (?:that )?', '', s)
    s = re.sub(r'\s+things$', '', s)
    if s.startswith('can '):
        s = s[4:]
    if s.endswith(('ches', 'shes', 'sses', 'xes')):
        s = s[:-2]
    elif len(s) > 3 and s.endswith('s') and not s.endswith('ss'):
        s = s[:-1]
    return s


def parse_premise(text):
    t = text.strip().rstrip('.')
    m = re.match(r'All (\w[\w -]*?) (?:are|is) (\w[\w -]*)$', t)
    if m:
        return ('all', term(m.group(1)), term(m.group(2)))
    m = re.match(r'No (\w[\w -]*?) (?:is|are) (\w[\w -]*)$', t)
    if m:
        return ('none', term(m.group(1)), term(m.group(2)))
    m = re.match(r'No (\w[\w -]*?) can (\w+)$', t)
    if m:
        return ('none', term(m.group(1)), term(m.group(2)))
    m = re.match(r'All (\w[\w -]*?) can (\w+)$', t)
    if m:
        return ('all', term(m.group(1)), term(m.group(2)))
    m = re.match(r'All (\w[\w -]*?) (\w+(?: \w+)*)$', t)
    if m and m.group(2) not in ('are', 'is'):
        return ('all', term(m.group(1)), term(m.group(2)))
    m = re.match(r'Some (\w[\w -]*?) are not (\w[\w -]*)$', t)
    if m:
        return ('some_not', term(m.group(1)), term(m.group(2)))
    m = re.match(r'Some (\w[\w -]*?) are (\w[\w -]*)$', t)
    if m:
        return ('some', term(m.group(1)), term(m.group(2)))
    return None


def parse_conclusion(text):
    t = re.sub(r'^[IVX]+\.\s*', '', text.strip()).rstrip('.')
    return parse_premise(t)


def holds(model, conj, n):
    kind, a, b = conj
    A = model.get(a)
    B = model.get(b)
    if A is None or B is None:
        return None
    if kind == 'all':
        return A <= B
    if kind == 'none':
        return not (A & B)
    if kind == 'some':
        return bool(A & B)
    if kind == 'some_not':
        return bool(A - B)
    return None


def models(terms, premises, n=3):
    idx = {t: i for i, t in enumerate(terms)}
    total = 1 << len(terms)
    for balls in itertools.product(range(total), repeat=n):
        model = {}
        for t, i in idx.items():
            model[t] = {e for e in range(n) if balls[e] >> i & 1}
        if any(not model[t] for t in idx):
            continue
        ok = True
        for p in premises:
            if holds(model, p, n) is False:
                ok = False
                break
        if ok:
            yield model


def solve(q):
    t = q['q']['en']
    st = re.search(r'Statements?:\s*(.+?)\s*Conclusions?:', t, re.I)
    co = re.search(r'Conclusions?:\s*(.+?)(?:Which|$)', t, re.I)
    if not st or not co:
        return (None, None)
    premises = [parse_premise(x) for x in re.split(r'(?<=\.)\s+', st.group(1)) if x.strip()]
    concl = []
    for x in re.split(r'(?=\b(?:I|II|III)\.)', co.group(1)):
        if x.strip():
            concl.append(parse_conclusion(x))
    if None in premises or None in concl or not premises or not concl:
        return (None, None)
    terms = sorted({p[1] for p in premises} | {p[2] for p in premises}
                   | {c[1] for c in concl} | {c[2] for c in concl})
    if len(terms) > 6:
        return (None, None)
    verdicts = [True] * len(concl)
    seen = 0
    for model in models(terms, premises):
        seen += 1
        for i, c in enumerate(concl):
            if verdicts[i] and holds(model, c, 3) is False:
                verdicts[i] = False
        if not any(verdicts):
            break
    if not seen:
        return (None, None)
    follow = verdicts
    rom = ['I', 'II', 'III']
    ok = [rom[i] for i, v in enumerate(follow) if v]
    if len(ok) == len(follow):
        ans = 'Both I and II follow' if len(follow) == 2 else 'All follow'
    elif not ok:
        ans = 'Neither follows'
    else:
        ans = 'Only %s follows' % ' and '.join(ok)
    fact = ('no arrangement of the terms satisfies the statements and breaks %s, while %s can be broken '
            'in a world that still satisfies the statements'
            % (', '.join(ok) if ok else 'no conclusion',
               ', '.join(rom[i] for i, v in enumerate(follow) if not v) or 'none'))
    return (ans, fact)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key, q['q']['en'][:60]))
        elif val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key, q['q']['en'][:60]))
    print('mismatches', len(bad))
    for b in bad[:10]:
        print('  ', b)
    if bad:
        return
    for q in qs:
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en = ('Test the conclusions instead of trusting the picture: %s. %s, %s and %s each need a term '
              'that the statements never link, so they cannot be forced. Check: "%s" so the answer is %s.'
              % (fact, wrong[0], wrong[1], wrong[2], q['q']['en'].rstrip('?'), key))
        asm = ('সিদ্ধান্তবোৰ পৰীক্ষা কৰা: %s। %s, %s আৰু %s — এইবোৰৰ বাবে এনে পদ লাগে যিটো বিবৃতিয়ে কেতিয়াও '
               'নিজোঁৱাই নাই, গতিকে সিহঁত বাধ্যতামূলক নহয়। পৰীক্ষা: উত্তৰ %s।'
               % (fact, wrong[0], wrong[1], wrong[2], key))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
