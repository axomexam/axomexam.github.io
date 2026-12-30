#!/usr/bin/env python3
"""Explanations for the mathematical-operations rows, each computed from its own numbers."""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import verify_mo as V

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/mathematical-operations/question-001.json'
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
NAME = {'*': 'multiplied', '/': 'divided', '+': 'added', '-': 'subtracted'}
SIGN = {'*': '×', '/': '÷', '+': '+', '-': '−'}
AS_NAME = {'*': 'পূৰণ', '/': 'হৰণ', '+': 'যোগ', '-': 'বিয়োগ'}


def num(x):
    x = Fraction(x)
    return str(int(x)) if x == int(x) else str(float(x))


def pretty(toks, table):
    """The expression with the signs already replaced by their meaning."""
    out = []
    for t in toks:
        if t in table:
            out.append({'*': '×', '/': '÷', '+': '+', '-': '−'}[table[t]])
        else:
            out.append(t)
    return ' '.join(out)


def direct(toks):
    """Value with the printed signs kept as they are."""
    return V.evaluate(toks, {s: {'+': '+', '−': '-', '×': '*', '÷': '/'}[s] for s in V.SIGNS})


def prefix(toks, table):
    """Value if the last term were simply dropped."""
    return V.evaluate(toks[:-2], table)


def sumall(toks):
    return sum(Fraction(x) for x in toks if x not in V.SIGNS)


def ltr(toks, table):
    """Value if the substituted signs were worked strictly left to right."""
    t = [table[x] if x in table else Fraction(x) for x in toks]
    v = t[0]
    i = 1
    while i < len(t):
        v = V.apply(t[i], v, t[i + 1])
        i += 2
    return v


HASH_ALTS = [
    ('a² + b²', lambda a, b: a * a + b * b),
    ('(a + b)²', lambda a, b: (a + b) ** 2),
    ('(a − b)²', lambda a, b: (a - b) ** 2),
    ('a + b', lambda a, b: a + b),
    ('a × b', lambda a, b: a * b),
    ('a × b − a', lambda a, b: a * b - a),
    ('a² − b', lambda a, b: a * a - b),
    ('a − b²', lambda a, b: a - b * b),
    ('2a + b', lambda a, b: 2 * a + b),
    ('a + 3b', lambda a, b: a + 3 * b),
    ('3a + 2b', lambda a, b: 3 * a + 2 * b),
    ('(a + b) × 3', lambda a, b: (a + b) * 3),
    ('a × (a − b)', lambda a, b: a * (a - b)),
    ('b × (a + b)', lambda a, b: b * (a + b)),
    ('a² × b', lambda a, b: a * a * b),
]
PAT_NAME = {'a-b': 'the difference of the two numbers', 'a*b+2': 'the product of the two numbers plus 2',
            'a+b-12': 'the sum of the two numbers minus 12'}


def near(a, b):
    """Values the printed rule's own parts give, so an unreachable option can be shown to be one."""
    vals = [('a²', a * a), ('b²', b * b), ('the sum', a + b), ('the difference', a - b), ('the product', a * b)]
    return ', '.join(f'{n} {v}' for n, v in vals)


PAT_ALTS = [('the plain sum a + b', lambda a, b: a + b), ('the plain product a × b', lambda a, b: a * b),
            ('the plain difference a − b', lambda a, b: a - b), ('a × b + 1', lambda a, b: a * b + 1),
            ('a × b + 3', lambda a, b: a * b + 3)]


def blame(val, q, kind, detail):
    """The mistake that would produce this wrong value, in words, or None."""
    val = Fraction(val)
    if kind == 'symbol':
        table, toks = detail
        if direct(toks) == val:
            return 'keeps the printed signs and ignores the substitution'
        if ltr(toks, table) == val:
            return 'substitutes correctly but then works strictly left to right, ignoring which operation binds first'
        if prefix(toks, table) == val:
            return 'stops before the last term and never applies its sign'
        if sumall(toks) == val:
            return 'adds all four numbers and ignores the signs altogether'
        for s in table:
            if table[s] != {'+': '+', '−': '-', '×': '*', '÷': '/'}[s]:
                part = dict(table)
                part[s] = {'+': '+', '−': '-', '×': '*', '÷': '/'}[s]
                if V.evaluate(toks, part) == val:
                    return f'leaves the {s} sign unchanged while replacing the other three'
        return None
    if kind == 'hash':
        f, a, b = detail
        for name, fn in HASH_ALTS:
            if Fraction(fn(a, b)) == val:
                return f'uses {name} instead of the printed rule'
        return None
    name, a, b = detail
    for nm, fn in PAT_ALTS:
        if Fraction(fn(a, b)) == val:
            return f'uses {nm} instead of the rule the two examples show'
    return None


OUT = {}
AS_PAT = {'a-b': 'দুয়োটা সংখ্যাৰ বিয়োগফল', 'a*b+2': 'দুই সংখ্যাৰ পূৰণফলৰ লগত 2 যোগ',
          'a+b-12': 'দুই সংখ্যাৰ যোগফলৰ পৰা 12 বিয়োগ'}
AS_BLAME = {
    'keeps the printed signs and ignores the substitution': 'ছপা চিহ্নবোৰকে ৰাখি সলনি নকৰে',
    'substitutes correctly but then works strictly left to right, ignoring which operation binds first':
        'সলনি কৰিও ক্ৰমে বাওঁৰ পৰা সোঁলৈ কৰে, কোনটো আগতে কৰিব লাগে নাচায়',
}
for i, q in enumerate(qs):
    val, kind, detail = V.solve(q)
    key = q['options'][q['correct']]['en']
    wrongs = [(j, q['options'][j]['en']) for j in range(4) if j != q['correct']]
    hit, miss = [], []
    for j, o in wrongs:
        b = blame(o, q, kind, detail)
        (hit if b else miss).append((j, o, b))
    if kind == 'symbol':
        table, toks = detail
        expr = ' '.join(toks)
        table_en = ', '.join(f'{s} becomes {NAME[table[s]]}' for s in V.SIGNS if s in table)
        table_as = ', '.join(f'{s} = {AS_NAME[table[s]]}' for s in V.SIGNS if s in table)
        en = (f'The stem redefines the four signs: {table_en}. Writing each sign out turns {expr} into '
              f'{pretty(toks, table)} = {num(val)}, because multiplication and division in that line are done before '
              f'addition and subtraction. ')
        as_ = (f'প্ৰশ্নত চাৰিটা চিহ্নৰ অৰ্থ সলনি কৰা হৈছে: {table_as}। প্ৰতিটো চিহ্ন সলনি কৰিলে {expr} হয় '
               f'{pretty(toks, table)} = {num(val)}, কাৰণ সেই শাৰীত পূৰণ-হৰণ আগতে আৰু যোগ-বিয়োগ পিছত কৰা হয়। ')
        if hit:
            en += 'The near misses show the trap: ' + '; '.join(
                f'option {L[j]}, {o}, {b}' for j, o, b in hit) + '. '
            as_ += 'ওচৰা-উচৰি ভুলবোৰে ফান্দটো দেখুৱায়: ' + '; '.join(
                f'বিকল্প {L[j]} ({o}) — ' + AS_BLAME.get(b, b) for j, o, b in hit) + '। '
        if miss:
            en += ('The rest — ' + ', '.join(f'option {L[j]} ({o})' for j, o, _ in miss)
                   + ' — follow from no ordering of the four new signs. ')
            as_ += ('বাকীবোৰ — ' + ', '.join(f'বিকল্প {L[j]} ({o})' for j, o, _ in miss)
                    + ' — চিহ্ন সলনি কৰি কোনো ক্ৰমতে নিমিলে। ')
        en += f'Check: {expr} with the printed meanings is {pretty(toks, table)} = {num(val)}.'
        as_ += f'পৰীক্ষা: {expr} ক ছপা অৰ্থমতে লিখিলে {pretty(toks, table)} = {num(val)}।'
    elif kind == 'hash':
        f, a, b = detail
        steps = f.replace('a', str(a)).replace('b', str(b))
        en = (f'The row defines a new operation: a # b = {f}. Putting a = {a} and b = {b} gives {steps} = {num(val)}, '
              f'and that is the whole rule — nothing else is added or taken away. ')
        as_ = (f'শাৰীত এটা নতুন ক্ৰিয়া দিয়া আছে: a # b = {f}। a = {a} আৰু b = {b} বহুৱালে {steps} = {num(val)}, '
               f'তাত বাদে আন একো নাই। ')
        if hit:
            en += 'The wrong choices come from other formulas: ' + '; '.join(
                f'option {L[j]}, {o}, {b}' for j, o, b in hit) + '. '
            as_ += 'ভুল বাছনিবোৰ আন সূত্ৰৰ পৰা আহে: ' + '; '.join(
                f'বিকল্প {L[j]} ({o}) — ' + b.replace('uses', 'ব্যৱহাৰ কৰে') for j, o, b in hit) + '। '
        if miss:
            en += ('The rest — ' + ', '.join(f'option {L[j]} ({o})' for j, o, _ in miss)
                   + f' — match no reading of the rule; its own parts give {near(a, b)}, and none of those is one of '
                     f'them. ')
            as_ += ('বাকীবোৰ — ' + ', '.join(f'বিকল্প {L[j]} ({o})' for j, o, _ in miss)
                    + ' — দিয়া নিয়মৰ কোনো অংশৰ সৈতে নিমিলে। ')
        en += f'Check: {a} # {b} means {f} with a = {a}, b = {b}, which is {num(val)}.'
        as_ += f'পৰীক্ষা: {a} # {b} ৰ অৰ্থ {f}, a = {a}, b = {b} বহুৱালে {num(val)}।'
    else:
        name, a, b = detail
        ex1 = q['q']['en'].split(',')[0].replace('If ', '')
        en = (f'The two examples fix the rule: {ex1} and the next one both come out only if the pair is worked as '
              f'{PAT_NAME[name]}, so the same rule on the asked pair gives {num(val)}. ')
        as_ = (f'দুটাকৈ উদাহৰণে নিয়মটো নিৰ্ধাৰণ কৰে: যোৰটোত {AS_PAT[name]} কৰিলেহে দুয়োটা মিলে, গতিকে সোধা যোৰতো '
               f'একেই নিয়মে {num(val)} দিয়ে। ')
        if hit:
            en += 'The other choices break that rule: ' + '; '.join(
                f'option {L[j]}, {o}, {b}' for j, o, b in hit) + '. '
            as_ += 'বাকী বাছনিবোৰে নিয়মটো ভাঙে: ' + '; '.join(
                f'বিকল্প {L[j]} ({o}) — ' + b.replace('uses', 'ব্যৱহাৰ কৰে') for j, o, b in hit) + '। '
        if miss:
            en += ('The rest — ' + ', '.join(f'option {L[j]} ({o})' for j, o, _ in miss)
                   + ' — do not follow from the two examples at all. ')
            as_ += ('বাকীবোৰ — ' + ', '.join(f'বিকল্প {L[j]} ({o})' for j, o, _ in miss)
                    + ' — দুয়োটা উদাহৰণৰ পৰা নাহে। ')
        en += f'Check: the rule that turns {ex1.split(" = ")[0]} into {ex1.split(" = ")[1]} turns {a} and {b} into {num(val)}.'
        as_ += f'পৰীক্ষা: {ex1.split(" = ")[0]} ক {ex1.split(" = ")[1]} কৰা নিয়মেই {a} আৰু {b} ক {num(val)} কৰে।'
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-mo-1367.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), len({v[1] for v in OUT.values()}))
for i in (0, 1, 2, 7, 14, 53, 61, 69):
    print(i, '|', OUT[str(i)][0][:330])
    print('   AS:', OUT[str(i)][1][:170])
