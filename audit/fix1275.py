#!/usr/bin/env python3
"""Batch 1275, RRB NTPC work and wages: recompute all 75 keys and rebuild every explanation.

All 75 keys stood: wages are shared in the ratio of the work each man does, which is the ratio of the efficiencies when
the row states them, the ratio of 1/days when it states the days needed alone, and the ratio of the days worked when it
states equal daily wages. Row 36 carried a mangled stem ("... their efficiencies are equal") and is written out plainly.
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1275 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/work-wages/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        text = f'{float(value):.2f}'
        return text.rstrip('0').rstrip('.')
    whole = value.numerator // value.denominator
    rest_v = value - whole
    if whole:
        return f'{whole} {rest_v.numerator}/{rest_v.denominator}'
    return f'{rest_v.numerator}/{rest_v.denominator}'


def money(value):
    value = Fraction(value)
    if value.denominator == 1:
        return '₹{:,}'.format(value.numerator)
    return '₹{:,.2f}'.format(float(value))


NAME = {'0': 'A', '1': 'B', '2': 'C'}


def working(tag, x, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    who = x.get('who')
    who_name = NAME[str(who)] if who is not None else None
    total = x['total']
    if tag in ('eff_ratio', 'eff_words'):
        ratio = x['ratio']
        if len(ratio) == 2:
            left = f"{n(ratio[0])} : {n(ratio[1])}"
        else:
            left = f"{n(ratio[0])} : {n(ratio[1])} : {n(ratio[2])}"
        shares = ', '.join(money(s) for s in x['shares'])
        return ((f"The efficiencies stand at {left}, so the wages split in that same ratio: {shares}."),
                (f"কাৰ্যক্ষমতা {left}, গতিকে মজুৰি সেই অনুপাততে ভাগ হয়: {shares}।"))
    if tag == 'eff_pct':
        shares = ', '.join(money(s) for s in x['shares'])
        return ((f"A does {n(100 + x['p'])} parts for every 100 of B, so the ratio is {n(100 + x['p'])} : 100 and the "
                 f"shares are {shares}."),
                (f"B ৰ ১০০ অংশৰ বিপৰীতে A ৱে {n(100 + x['p'])} অংশ কৰে, গতিকে অনুপাত {n(100 + x['p'])} : 100 আৰু ভাগ "
                 f"{shares}।"))
    if tag == 'days':
        days = x['days']
        if len(days) == 2:
            rates = f"1/{n(days[0])} : 1/{n(days[1])} = {n(days[1])} : {n(days[0])}"
        else:
            parts = [f'1/{n(d)}' for d in days]
            lcm = 1
            for d in days:
                lcm = lcm * d.numerator // _gcd(lcm, d.numerator)
            scaled = [lcm / d for d in days]
            rates = f"{' : '.join(p for p in parts)} = {' : '.join(n(s) for s in scaled)}"
        shares = ', '.join(money(s) for s in x['shares'])
        return ((f"Faster work earns more, so the shares follow 1/days: {rates}, which splits {money(total)} as {shares}."),
                (f"বেগী কামে বেছি মজুৰি পায়, গতিকে ভাগ 1/দিনৰ অনুপাতত: {rates}, আৰু {money(total)} ভাগ হয় {shares}।"))
    if tag == 'pair_total':
        return ((f"A and B together need {n(x['both'])} days and A alone {n(x['a'])}, so B alone needs "
                 f"1/(1/{n(x['both'])} − 1/{n(x['a'])}) = {n(x['b'])} days and the shares follow "
                 f"{n(x['b'])} : {n(x['a'])}."),
                (f"A আৰু B ৰ একেলগে {n(x['both'])} দিন, A অকলেই {n(x['a'])} দিন, গতিকে B অকলেই {n(x['b'])} দিন লয় আৰু ভাগ "
                 f"{n(x['b'])} : {n(x['a'])} অনুপাতত হয়।"))
    if tag in ('equal_wage', 'equal_wage_chain'):
        days = x['days']
        shares = ', '.join(money(s) for s in x['shares'])
        return ((f"With the same daily wage the share follows the days worked, {' : '.join(n(d) for d in days)}, so "
                 f"{money(total)} splits as {shares}."),
                (f"একে দৈনিক মজুৰিত ভাগ কাম কৰা দিনৰ অনুপাতত, {' : '.join(n(d) for d in days)}, গতিকে {money(total)} ভাগ "
                 f"হয় {shares}।"))
    raise SystemExit(f'no working for tag {tag}')


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    base = '/tmp/b1275.json' if os.path.exists('/tmp/b1275.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # row 36's stem was mangled ("... their efficiencies are equal") and is written out plainly
    qs[36]['q']['en'] = ('A and B work together and earn ₹1,400. A works for 6 days and B for 8 days at the same daily wage. '
                         "A's share is:")
    qs[36]['q']['as'] = ('A আৰু B একেলগে কাম কৰি ₹1,400 উপাৰ্জন কৰে। A এ 6 দিন আৰু B এ 8 দিন একে দৈনিক মজুৰিত কাম কৰে। '
                         'A ৰ ভাগ:')

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value)
        rule_en = ('Wages are shared in the ratio of the work each man does, never in the ratio of their days, unless the '
                   'daily wage is the same for all and only the days differ.')
        rule_as = ('মজুৰি প্ৰত্যেকে কৰা কামৰ অনুপাতত ভাগ হয়, তেওঁলোকৰ দিনৰ অনুপাতত নহয়, যদিহে দৈনিক মজুৰি সকলেৰে বাবে '
                   'একে আৰু মাথোঁ দিন বেলেগ।')
        if tag == 'days' or tag == 'pair_total':
            rule_en = ('A man who needs fewer days does more work in the same time, so the shares follow 1/days, which is the '
                       'reverse of the day ratio.')
            rule_as = ('কম দিনত কাম কৰা জনে একে সময়তে বেছি কাম কৰে, গতিকে ভাগ 1/দিনৰ অনুপাতত হয়, অৰ্থাৎ দিনৰ অনুপাতৰ '
                       'ওলোটা।')
        if tag in ('eff_ratio', 'eff_words', 'eff_pct'):
            rule_en = ('Efficiency is work per day, so two men working the same number of days divide the wages in the ratio '
                       'of their efficiencies.')
            rule_as = ('কাৰ্যক্ষমতা মানে দিনে কৰা কাম, গতিকে একে দিন কাম কৰা দুজনে কাৰ্যক্ষমতাৰ অনুপাতত মজুৰি ভাগ কৰে।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {money(value)}, not {money(amount)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {money(value)} দিয়ে, {money(amount)} নহয়।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
