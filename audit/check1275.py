#!/usr/bin/env python3
"""Batch 1275, RRB NTPC work and wages: recompute every key from the row's own numbers.

Wages are shared in the ratio of the work each man does. That is the ratio of the efficiencies when the row states
efficiencies, the ratio of 1/days when it states the days each man needs alone, and the ratio of the days each man
actually worked when it states equal daily wages.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/work-wages/question-001.json'


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    return Fraction(str(text).replace(',', '').strip())


def total_of(s):
    return num(re.findall(r'₹([\d,]+(?:\.\d+)?)', s)[0].replace(',', ''))


def share(shares, who, total):
    """The share of one man, or the gap between the largest and smallest, or between two."""
    if who == 'diff':
        return abs(shares[0] - shares[1])
    if who == 'gap':
        return max(shares) - min(shares)
    return shares[who]


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)
    total = total_of(s)
    suffix = ''
    if 'The difference between the largest and smallest shares' in s:
        suffix = 'gap'
    elif 'The difference between their shares' in s:
        suffix = 'diff'
    who = None
    for letter in ('A', 'B', 'C'):
        if re.search(rf"{letter}'s share", s):
            who = ord(letter) - 65

    # ---- equal daily wages: the share follows the days worked --------------
    m = rx(r'works? for (\d+) days,? and B for (\d+) days (?:with|at) (?:the same daily wage|equal daily wages)', s)
    if m:
        d1, d2 = num(m.group(1)), num(m.group(2))
        shares = [total * d1 / (d1 + d2), total * d2 / (d1 + d2)]
        return share(shares, who if who is not None else 'gap', total), 'equal_wage', \
            dict(days=[d1, d2], total=total, shares=shares, who=who)
    m = rx(r'works for (\d+) days, B for (\d+) days and C for (\d+) days with equal daily wages', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * d / sum(days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'equal_wage', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A works (\d+) days, B (\d+) days and C (\d+) days at the same daily wage', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * d / sum(days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'equal_wage', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A works for (\d+) days and B for (\d+) days with equal daily wages', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * d / sum(days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'equal_wage', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A works twice as many days as B, and B twice as many as C, all at the same daily wage', s)
    if m:
        days = [num(4), num(2), num(1)]
        parts = [total * d / sum(days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'equal_wage_chain', \
            dict(days=days, total=total, shares=parts, who=who)

    # ---- an efficiency ratio ------------------------------------------------
    m = rx(r'efficiencies are in the ratio (\d+) : (\d+) : (\d+)', s)
    if m:
        parts_ratio = [num(x) for x in m.groups()]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_ratio', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r'efficiencies are in the ratio (\d+) : (\d+)[,.]', s)
    if m:
        parts_ratio = [num(x) for x in m.groups()]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_ratio', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r'Their efficiencies are in the ratio (\d+) : (\d+) : (\d+)', s)
    if m:
        parts_ratio = [num(x) for x in m.groups()]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_ratio', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)

    # ---- efficiency described in words --------------------------------------
    m = rx(r'A and B have equal efficiencies and C is twice as efficient as A', s)
    if m:
        parts_ratio = [num(1), num(1), num(2)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r'A and B have equal efficiencies and C is half as efficient as A', s)
    if m:
        parts_ratio = [num(2), num(2), num(1)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r"A's efficiency is (\d+)% more than B's", s)
    if m:
        p = num(m.group(1))
        parts_ratio = [100 + p, num(100)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_pct', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who, p=p)
    m = rx(r"A's efficiency is (\w+) B's", s)
    if m:
        word = m.group(1)
        k = {'twice': 2, 'thrice': 3, 'half': Fraction(1, 2)}.get(word)
        if k is None:
            raise ValueError(f'unread efficiency word {word}')
        parts_ratio = [num(k) if k.denominator == 1 else num(1), num(1) if k.denominator == 1 else num(2)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r'A is (\w+) as efficient as B', s)
    if m or re.search(r'A is twice as efficient as B', s):
        k = 2 if 'twice' in s else (3 if 'thrice' in s else None)
        if k is None:
            raise ValueError('unread efficiency multiple')
        parts_ratio = [num(k), num(1)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r"A's efficiency is (\d+) times B's", s)
    if m:
        k = num(m.group(1))
        parts_ratio = [k, num(1)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)
    m = rx(r'A works twice as fast as B', s)
    if m:
        parts_ratio = [num(2), num(1)]
        parts = [total * r / sum(parts_ratio) for r in parts_ratio]
        return share(parts, who if who is not None else 'gap', total), 'eff_words', \
            dict(ratio=parts_ratio, total=total, shares=parts, who=who)

    # ---- days each man needs alone -----------------------------------------
    m = rx(r'A(?:, B and C)? (?:can do a work|alone can do it|can do it alone) in (\d+)(?: days)?, (?:B in )?(\d+) and '
           r'(?:C in )?(\d+) days', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'can do a work in (\d+), (\d+) and (\d+) days respectively', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A and B can do a work in (\d+) and (\d+) days respectively', s)
    if m:
        days = [num(m.group(1)), num(m.group(2))]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A(?: alone)? can do (?:a work|it alone|it) in (\d+) days, B in (\d+) days and C in (\d+) days', s)
    if m:
        days = [num(x) for x in m.groups()]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A(?: alone)? can do (?:a work|it alone|it) in (\d+) days and B (?:alone )?in (\d+) days', s)
    if m:
        days = [num(m.group(1)), num(m.group(2))]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)
    m = rx(r'A (?:can do a work|alone) in (\d+) days and B (?:alone )?in (\d+) days', s)
    if m:
        days = [num(m.group(1)), num(m.group(2))]
        parts = [total * (1 / d) / sum(1 / x for x in days) for d in days]
        return share(parts, who if who is not None else 'gap', total), 'days', \
            dict(days=days, total=total, shares=parts, who=who)

    # ---- a pair total with one man's own days -------------------------------
    m = rx(r'A and B together can do a work in (\d+) days(?:,)? and A alone in (\d+) days', s)
    if m:
        both, a = num(m.group(1)), num(m.group(2))
        b = 1 / (1 / both - 1 / a)
        parts = [total * (1 / a) / (1 / a + 1 / b), total * (1 / b) / (1 / a + 1 / b)]
        return share(parts, who if who is not None else 'gap', total), 'pair_total', \
            dict(both=both, a=a, b=b, total=total, shares=parts, who=who)
    m = rx(r'A and B together can do a work in (\d+) days\. A alone can do it in (\d+) days', s)
    if m:
        both, a = num(m.group(1)), num(m.group(2))
        b = 1 / (1 / both - 1 / a)
        parts = [total * (1 / a) / (1 / a + 1 / b), total * (1 / b) / (1 / a + 1 / b)]
        return share(parts, who if who is not None else 'gap', total), 'pair_total', \
            dict(both=both, a=a, b=b, total=total, shares=parts, who=who)
    m = rx(r'A and B together can do a work in (\d+) days\. They earn ₹[\d,]+ and A alone can do the work in (\d+) days', s)
    if m:
        both, a = num(m.group(1)), num(m.group(2))
        b = 1 / (1 / both - 1 / a)
        parts = [total * (1 / a) / (1 / a + 1 / b), total * (1 / b) / (1 / a + 1 / b)]
        return share(parts, who if who is not None else 'gap', total), 'pair_total', \
            dict(both=both, a=a, b=b, total=total, shares=parts, who=who)

    raise ValueError('unclassified stem')


def value_of(text):
    text = ' '.join(text.split()).replace(',', '')
    m = re.match(r'^₹?([\d.]+)$', text)
    if m:
        return Fraction(m.group(1))
    return None


def main():
    qs = json.load(open('/tmp/b1275.json' if os.path.exists('/tmp/b1275.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        want = value_of(key)
        if want is None:
            bad.append((i, 'key', key))
            continue
        if abs(got - want) > Fraction(1, 2):
            bad.append((i, float(got), key, tag))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()
