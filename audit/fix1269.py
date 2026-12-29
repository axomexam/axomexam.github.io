#!/usr/bin/env python3
"""Batch 1269, RRB NTPC simple interest: recompute all 75 keys, repair two broken rows, rewrite every explanation.

Two rows were broken and are repaired here:

  row 33 said a sum amounts to ₹4,480 in two years at 12%, but ₹4,480 ÷ 1.24 is ₹3,612.90 while the key said ₹3,500;
  ₹3,500 at 12% for two years amounts to ₹4,340, so the stem now carries ₹4,340 and the key stands;
  row 49 said a sum becomes ₹1,760 in three years at 8%, but ₹1,760 ÷ 1.24 is ₹1,419.35 while the key said ₹1,400;
  ₹1,400 at 8% for three years becomes ₹1,736, so the stem now carries ₹1,736 and the key stands.

Every other key was recomputed from its own numbers and stands.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1269 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/simple-interest/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def indian(text):
    whole, _, frac = text.partition('.')
    sign = ''
    if whole.startswith('-'):
        sign, whole = '-', whole[1:]
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ','.join(parts) + ',' + tail
    return sign + whole + ('.' + frac if frac else '')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return indian(str(value.numerator))
    return indian(f'{float(value):.2f}')


def rs(value):
    return f'₹{n(value)}'


def ratio(value):
    """A ratio as the reader expects it: 5 : 4, not 1.25."""
    f = Fraction(value).limit_denominator(1000)
    return f'{f.numerator} : {f.denominator}'


def yr(value):
    return f'{n(value)} year' + ('' if Fraction(value) == 1 else 's')


def working(tag, d, value):
    """(English, Assamese) sentences that show the arithmetic this row needs."""
    if tag == 'interest':
        return ((f"Simple interest is ₹{n(d['principal'])} × {n(d['r'])} × {n(d['t'])} / 100 = {rs(value)}."),
                (f"সৰল সুত = ₹{n(d['principal'])} × {n(d['r'])} × {n(d['t'])} / 100 = {rs(value)}, কাৰণ গোটেই সময়ৰ "
                 f"বাবে মূলধনৰ ওপৰতহে হাৰ ধৰা হয়।"))
    if tag == 'amount':
        interest = C.si(d['principal'], d['r'], d['t'])
        return ((f"The interest on {rs(d['principal'])} at {n(d['r'])}% for {n(d['t'])} years is {rs(interest)}, so the "
                 f"amount to repay is {rs(d['principal'])} + {rs(interest)} = {rs(value)}."),
                (f"{rs(d['principal'])} ৰ ওপৰত {n(d['r'])}% হাৰে {n(d['t'])} বছৰৰ সুত {rs(interest)}, গতিকে ঘূৰাই দিব "
                 f"লগা মুঠ ধন {rs(d['principal'])} + {rs(interest)} = {rs(value)}।"))
    if tag == 'sum_from_amount':
        return ((f"{rs(d['final'])} is the sum plus {n(d['t'])} years of interest at {n(d['r'])}%, that is "
                 f"P(1 + {n(d['r'])} × {n(d['t'])} / 100), so P = {rs(d['final'])} ÷ "
                 f"{n(1 + d['r'] * d['t'] / 100)} = {rs(value)}."),
                (f"{rs(d['final'])} হ'ল ধন আৰু {n(d['t'])} বছৰৰ {n(d['r'])}% সুতৰ যোগফল, অৰ্থাৎ "
                 f"P(1 + {n(d['r'])} × {n(d['t'])} / 100), গতিকে P = {rs(d['final'])} ÷ "
                 f"{n(1 + d['r'] * d['t'] / 100)} = {rs(value)}।"))
    if tag == 'sum_from_interest':
        return ((f"{rs(d['i'])} is the interest on the sum at {n(d['r'])}% for {n(d['t'])} years, so the sum is "
                 f"{rs(d['i'])} × 100 / ({n(d['r'])} × {n(d['t'])}) = {rs(value)}."),
                (f"{rs(d['i'])} হ'ল {n(d['r'])}% হাৰে {n(d['t'])} বছৰৰ সুত, গতিকে ধন "
                 f"{rs(d['i'])} × 100 / ({n(d['r'])} × {n(d['t'])}) = {rs(value)}।"))
    if tag == 'rate_from_amount':
        interest = d['final'] - d['principal']
        return ((f"The interest is {rs(d['final'])} − {rs(d['principal'])} = {rs(interest)}, so the rate is "
                 f"{rs(interest)} × 100 / ({rs(d['principal'])} × {n(d['t'])}) = {n(value)}% a year."),
                (f"সুত {rs(d['final'])} − {rs(d['principal'])} = {rs(interest)}, গতিকে হাৰ "
                 f"{rs(interest)} × 100 / ({rs(d['principal'])} × {n(d['t'])}) = বছৰি {n(value)}%।"))
    if tag == 'rate_from_interest':
        return ((f"The rate is {rs(d['i'])} × 100 / ({rs(d['principal'])} × {n(d['t'])}) = {n(value)}% a year."),
                (f"হাৰ {rs(d['i'])} × 100 / ({rs(d['principal'])} × {n(d['t'])}) = বছৰি {n(value)}%।"))
    if tag == 'time_from_amount':
        interest = d['final'] - d['principal']
        return ((f"The interest needed is {rs(d['final'])} − {rs(d['principal'])} = {rs(interest)}, so the time is "
                 f"{rs(interest)} × 100 / ({rs(d['principal'])} × {n(d['r'])}) = {n(value)} years."),
                (f"প্ৰয়োজনীয় সুত {rs(d['final'])} − {rs(d['principal'])} = {rs(interest)}, গতিকে সময় "
                 f"{rs(interest)} × 100 / ({rs(d['principal'])} × {n(d['r'])}) = {n(value)} বছৰ।"))
    if tag == 'time_from_interest':
        return ((f"The time is {rs(d['i'])} × 100 / ({rs(d['principal'])} × {n(d['r'])}) = {n(value)} years."),
                (f"সময় {rs(d['i'])} × 100 / ({rs(d['principal'])} × {n(d['r'])}) = {n(value)} বছৰ।"))
    if tag == 'rate_ktimes':
        return ((f"Becoming {n(d['k'])} times means the interest equals {n(d['k'] - 1)} times the sum, so the rate is "
                 f"{n(d['k'] - 1)} × 100 / {n(d['t'])} = {n(value)}% a year."),
                (f"{n(d['k'])} গুণ হ'বলৈ সুত ধনৰ {n(d['k'] - 1)} গুণ হ'ব লাগে, গতিকে হাৰ "
                 f"{n(d['k'] - 1)} × 100 / {n(d['t'])} = বছৰি {n(value)}%।"))
    if tag == 'time_ktimes_target':
        return ((f"{n(d['k'])} times in {yr(d['t'])} means the interest reaches {n(d['k'] - 1)} × the sum in "
                 f"{yr(d['t'])}, and {n(d['want'])} times needs {n(d['want'] - 1)} × the sum, so the time is "
                 f"{n(d['t'])} × {n(d['want'] - 1)} / {n(d['k'] - 1)} = {n(value)} years."),
                (f"{n(d['t'])} বছৰত {n(d['k'])} গুণ মানে সিমান সময়ত ধনৰ {n(d['k'] - 1)} গুণ সুত হয়, আৰু "
                 f"{n(d['want'])} গুণ হ'বলৈ ধনৰ {n(d['want'] - 1)} গুণ সুত লাগে, গতিকে সময় "
                 f"{n(d['t'])} × {n(d['want'] - 1)} / {n(d['k'] - 1)} = {n(value)} বছৰ।"))
    if tag == 'time_ktimes_rate':
        return ((f"Becoming {n(d['k'])} times needs the interest to equal {n(d['k'] - 1)} times the sum, so the time is "
                 f"{n(d['k'] - 1)} × 100 / {n(d['r'])} = {n(value)} years."),
                (f"{n(d['k'])} গুণ হ'বলৈ সুত ধনৰ {n(d['k'] - 1)} গুণ হ'ব লাগে, গতিকে সময় "
                 f"{n(d['k'] - 1)} × 100 / {n(d['r'])} = {n(value)} বছৰ।"))
    if tag == 'rate_fraction':
        return ((f"An interest of {n(d['frac'])} of the sum in {n(d['t'])} years gives the rate "
                 f"{n(d['frac'])} × 100 / {n(d['t'])} = {n(value)}% a year."),
                (f"{n(d['t'])} বছৰত ধনৰ {n(d['frac'])} অংশ সুত হ'লে হাৰ {n(d['frac'])} × 100 / {n(d['t'])} = "
                 f"বছৰি {n(value)}%।"))
    if tag == 'time_fraction':
        return ((f"An interest of {n(d['frac'])} of the sum at {n(d['r'])}% takes {n(d['frac'])} × 100 / {n(d['r'])} = "
                 f"{n(value)} years."),
                (f"{n(d['r'])}% হাৰে ধনৰ {n(d['frac'])} অংশ সুত হ'বলৈ {n(d['frac'])} × 100 / {n(d['r'])} = "
                 f"{n(value)} বছৰ লাগে।"))
    if tag == 'two_part':
        return ((f"The two parts add up to {rs(d['total'])}: x at {n(d['r1'])}% and the rest at {n(d['r2'])}% for "
                 f"{yr(d['t'])} give {rs(d['interest'])}, so x = {rs(d['x'])} and the other part is "
                 f"{rs(d['total'] - d['x'])}; the part at {n(d['asked'])}% is {rs(value)}."),
                (f"দুয়ো অংশৰ যোগফল {rs(d['total'])}: x ৰ ওপৰত {n(d['r1'])}% আৰু বাকী অংশৰ ওপৰত {n(d['r2'])}% হাৰে "
                 f"{n(d['t'])} বছৰত {rs(d['interest'])} হয়, গতিকে x = {rs(d['x'])} আৰু আনটো অংশ "
                 f"{rs(d['total'] - d['x'])}; {n(d['asked'])}% ত থকা অংশ {rs(value)}।"))
    if tag == 'two_part_times':
        return ((f"The first part x earns at {n(d['r1'])}% for {n(d['t1'])} years and the rest at {n(d['r2'])}% for "
                 f"{n(d['t2'])} years, and together they give {rs(d['interest'])}, so x = {rs(d['x'])}."),
                (f"প্ৰথম অংশ x এ {n(d['r1'])}% হাৰে {n(d['t1'])} বছৰ আৰু বাকী অংশই {n(d['r2'])}% হাৰে {n(d['t2'])} বছৰত "
                 f"মুঠ {rs(d['interest'])} দিয়ে, গতিকে x = {rs(d['x'])}।"))
    if tag == 'ratio_sums':
        return ((f"At the same rate and time the interest is proportional to the sum, so the sums are in the ratio "
                 f"{n(d['a'])} : {n(d['b'])} and the second sum is {rs(d['first'])} × {n(d['b'])} / {n(d['a'])} = "
                 f"{rs(value)}."),
                (f"একে হাৰ আৰু সময়ত সুত ধনৰ অনুপাতত থাকে, গতিকে ধনৰ অনুপাত {n(d['a'])} : {n(d['b'])} আৰু দ্বিতীয় ধন "
                 f"{rs(d['first'])} × {n(d['b'])} / {n(d['a'])} = {rs(value)}।"))
    if tag == 'ratio_interest':
        return ((f"The interests are in the ratio {n(d['a'])} × {n(d['r1'])} × {n(d['t1'])} : {n(d['b'])} × "
                 f"{n(d['r2'])} × {n(d['t2'])}, which reduces to {ratio(value)}."),
                (f"সুতৰ অনুপাত {n(d['a'])} × {n(d['r1'])} × {n(d['t1'])} : {n(d['b'])} × {n(d['r2'])} × {n(d['t2'])}, "
                 f"যি {ratio(value)} হয়।"))
    if tag == 'ratio_time':
        return ((f"Equal sums at the same rate earn interest in proportion to the time, so the ratio is "
                 f"{n(d['t1'])} : {n(d['t2'])} = {ratio(value)}."),
                (f"একে হাৰত সমান ধনে সময়ৰ অনুপাতত সুত দিয়ে, গতিকে অনুপাত {n(d['t1'])} : {n(d['t2'])} = {ratio(value)}।"))
    if tag == 'sum_two_amounts':
        return ((f"From {rs(d['a1'])} to {rs(d['a2'])} in {n(d['t2'] - d['t1'])} more years is {rs(d['per_year'])} a "
                 f"year, so the sum is {rs(d['a1'])} − {n(d['t1'])} × {rs(d['per_year'])} = {rs(value)}."),
                (f"{n(d['t2'] - d['t1'])} বছৰ বেছি সময়ত {rs(d['a1'])} ৰ পৰা {rs(d['a2'])} লৈ বছৰি {rs(d['per_year'])} "
                 f"বাঢ়ে, গতিকে ধন {rs(d['a1'])} − {n(d['t1'])} × {rs(d['per_year'])} = {rs(value)}।"))
    if tag == 'rate_two_amounts':
        base = d['a1'] - d['per_year'] * d['t1']
        return ((f"Each year adds {rs(d['per_year'])}, so the sum is {rs(base)}, and the rate is "
                 f"{rs(d['per_year'])} × 100 / {rs(base)} = {n(value)}% a year."),
                (f"প্ৰতি বছৰে {rs(d['per_year'])} যোগ হয়, গতিকে ধন {rs(base)}, আৰু হাৰ "
                 f"{rs(d['per_year'])} × 100 / {rs(base)} = বছৰি {n(value)}%।"))
    if tag == 'sum_same_interest':
        return ((f"The two interests are equal, so P × {n(d['r1'])} × {n(d['t1'])} = {rs(d['p2'])} × {n(d['r2'])} × "
                 f"{n(d['t2'])}, which gives the sum {rs(value)}."),
                (f"দুয়ো সুত সমান, গতিকে P × {n(d['r1'])} × {n(d['t1'])} = {rs(d['p2'])} × {n(d['r2'])} × {n(d['t2'])}, "
                 f"ইয়াৰ পৰা ধন {rs(value)}।"))
    if tag == 'sum_interest_gap':
        return ((f"The gap between the two interests is P × ({n(d['r2'])} × {n(d['t2'])} − {n(d['r1'])} × "
                 f"{n(d['t1'])}) / 100 = {rs(d['less'])}, so P = {rs(value)}."),
                (f"দুয়ো সুতৰ ব্যৱধান P × ({n(d['r2'])} × {n(d['t2'])} − {n(d['r1'])} × {n(d['t1'])}) / 100 = "
                 f"{rs(d['less'])}, গতিকে P = {rs(value)}।"))
    if tag == 'same_sum_new':
        return ((f"The first lending gives the sum {rs(d['principal'])} = {rs(d['principal'])}, and the same sum at "
                 f"{n(d['r2'])}% for {n(d['t2'])} years earns {rs(value)}."),
                (f"প্ৰথম ঋণৰ পৰা ধন {rs(d['principal'])} পোৱা যায়, আৰু সেই ধনেই {n(d['r2'])}% হাৰে {n(d['t2'])} বছৰত "
                 f"{rs(value)} সুত দিয়ে।"))
    if tag == 'time_same_rate':
        return ((f"The first lending gives the rate {n(d['r'])}%, and at that rate {rs(d['p2'])} earns "
                 f"{rs(d['i2'])} in {n(value)} years."),
                (f"প্ৰথম ঋণৰ পৰা হাৰ {n(d['r'])}% পোৱা যায়, সেই হাৰে {rs(d['p2'])} এ {n(value)} বছৰত {rs(d['i2'])} "
                 f"সুত দিয়ে।"))
    if tag == 'interest_span':
        return ((f"For the same sum and rate the interest is proportional to the time, so {n(d['t2'])} years earn "
                 f"{rs(d['i1'])} × {n(d['t2'])} / {n(d['t1'])} = {rs(value)}."),
                (f"একে ধন আৰু হাৰত সুত সময়ৰ অনুপাতত থাকে, গতিকে {n(d['t2'])} বছৰত "
                 f"{rs(d['i1'])} × {n(d['t2'])} / {n(d['t1'])} = {rs(value)}।"))
    if tag == 'si_ci_gap':
        base = C.si(d['principal'], d['r'], d['t'])
        return ((f"Compound interest for two years is {rs(d['ci'])} while simple interest is {rs(base)}, so the gap "
                 f"is {rs(d['ci'])} − {rs(base)} = {rs(value)}, which is also P × ({n(d['r'])}/100)²."),
                (f"দুবছৰৰ চক্ৰবৃদ্ধি সুত {rs(d['ci'])} আৰু সৰল সুত {rs(base)}, গতিকে ব্যৱধান "
                 f"{rs(d['ci'])} − {rs(base)} = {rs(value)}, যি P × ({n(d['r'])}/100)² ৰ সমান।"))
    if tag == 'rate_increase':
        return ((f"One per cent more on {rs(d['principal'])} for {n(d['t'])} years adds "
                 f"{rs(d['principal'])} × 1 × {n(d['t'])} / 100 = {rs(value)}."),
                (f"{rs(d['principal'])} ৰ ওপৰত {n(d['t'])} বছৰলৈ ১ শতাংশ বেছি হ'লে "
                 f"{rs(d['principal'])} × 1 × {n(d['t'])} / 100 = {rs(value)} বেছি হয়।"))
    if tag == 'rate_raised':
        return ((f"The given interest shows the rate is {n(d['base'])}%, so at {n(d['base'] + d['extra'])}% the "
                 f"interest is {rs(value)}."),
                (f"দিয়া সুতৰ পৰা হাৰ {n(d['base'])}% হয়, গতিকে {n(d['base'] + d['extra'])}% হাৰে সুত {rs(value)}।"))
    if tag == 'two_rates':
        first = C.si(d['principal'], d['r1'], 1)
        second = C.si(d['principal'], d['r2'], 1)
        return ((f"The first year earns {rs(first)} and the second {rs(second)}, so the total is {rs(value)}."),
                (f"প্ৰথম বছৰত {rs(first)} আৰু দ্বিতীয় বছৰত {rs(second)}, গতিকে মুঠ {rs(value)}।"))
    if tag == 'rate_changed':
        first = C.si(d['principal'], d['r1'], d['t1'])
        second = C.si(d['principal'], d['r2'], d['t2'] - d['t1'])
        return ((f"The first {n(d['t1'])} years earn {rs(first)} at {n(d['r1'])}% and the next "
                 f"{n(d['t2'] - d['t1'])} years earn {rs(second)} at {n(d['r2'])}%, so the total is {rs(value)}."),
                (f"প্ৰথম {n(d['t1'])} বছৰত {n(d['r1'])}% হাৰে {rs(first)} আৰু পৰৱৰ্তী {n(d['t2'] - d['t1'])} বছৰত "
                 f"{n(d['r2'])}% হাৰে {rs(second)}, গতিকে মুঠ {rs(value)}।"))
    if tag == 'two_lendings':
        first = C.si(d['p1'], d['r1'], d['t1'])
        second = C.si(d['p2'], d['r2'], d['t2'])
        return ((f"The first lending earns {rs(first)} and the second {rs(second)}, so the total interest is "
                 f"{rs(value)}."),
                (f"প্ৰথম ঋণে {rs(first)} আৰু দ্বিতীয় ঋণে {rs(second)} সুত দিয়ে, গতিকে মুঠ সুত {rs(value)}।"))
    raise SystemExit(f'no working for tag {tag}')


def slips(tag, d, value):
    """The figures a student reaches by making the usual mistake, so each wrong option can be named."""
    out = {}
    p = d.get('principal') or d.get('total')
    r = d.get('r') or d.get('r1')
    t = d.get('t') or d.get('t1')
    if p is not None and r is not None and t is not None:
        out[p] = ('the sum itself, with no interest added', 'ধন নিজেই, সুত যোগ নকৰাকৈ')
        out[p + C.si(p, r, t)] = ('the amount, which adds the interest to the sum',
                                  'মুঠ ধন, যি ধনত সুত যোগ কৰে')
        out[C.si(p, r, t)] = ('the interest, not the amount', 'সুত, মুঠ ধন নহয়')
        out[C.si(p, r, t + 1)] = ('the interest for one year more', 'এটা বছৰ বেছিৰ সুত')
        out[C.si(p, r, max(t - 1, Fraction(1)))] = ('the interest for one year less', 'এটা বছৰ কমৰ সুত')
    if tag in ('rate_ktimes', 'time_ktimes_rate', 'rate_fraction', 'time_fraction', 'rate_from_amount',
               'rate_from_interest'):
        base = d.get('principal') or d.get('i')
        if base is not None:
            out[100 * d.get('k', 2) / d.get('t', 1) if tag == 'rate_ktimes' else None] = None
    return {float(k): v for k, v in out.items() if k is not None and v is not None}


def main():
    base = '/tmp/b1269.json' if os.path.exists('/tmp/b1269.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # row 33: ₹3,500 at 12% for two years amounts to ₹4,340
    qs[33]['q']['en'] = qs[33]['q']['en'].replace('₹4,480', '₹4,340')
    qs[33]['q']['as'] = qs[33]['q']['as'].replace('₹4,480', '₹4,340')
    # row 49: ₹1,400 at 8% for three years becomes ₹1,736
    qs[49]['q']['en'] = qs[49]['q']['en'].replace('₹1,760', '₹1,736')
    qs[49]['q']['as'] = qs[49]['q']['as'].replace('₹1,760', '₹1,736')

    for i, q in enumerate(qs):
        value, tag, d = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, d, value)
        rule_en = ('Simple interest is charged on the principal alone, so every year adds the same amount and the '
                   'interest never earns interest of its own.')
        rule_as = ('সৰল সুত কেৱল মূলধনৰ ওপৰত ধৰা হয়, গতিকে প্ৰতি বছৰে একেই পৰিমাণ যোগ হয় আৰু সুতে নিজে সুত নানে।')
        if tag in ('ratio_sums', 'ratio_interest', 'ratio_time', 'interest_span'):
            rule_en = ('For the same sum and rate the interest is proportional to the time, and for the same rate and '
                       'time it is proportional to the sum, which is why a ratio can be read straight off.')
            rule_as = ('একে ধন আৰু হাৰত সুত সময়ৰ অনুপাতত থাকে, আৰু একে হাৰ আৰু সময়ত সুত ধনৰ অনুপাতত থাকে, সেয়ে '
                       'অনুপাতটো পোনে পোনে পঢ়িব পৰা যায়।')
        if tag in ('rate_ktimes', 'time_ktimes_target', 'time_ktimes_rate', 'rate_fraction', 'time_fraction'):
            rule_en = ('Becoming k times means the interest has grown to (k − 1) times the sum, and simple interest '
                       'grows evenly with time, so the multiple fixes the rate or the time.')
            rule_as = ('k গুণ হোৱা মানে সুত ধনৰ (k − 1) গুণ হৈছে, আৰু সৰল সুত সময়ৰ লগে লগে সমানভাৱে বাঢ়ে, সেয়ে '
                       'গুণফলটোৱেই হাৰ বা সময় নিৰ্ণয় কৰে।')
        if tag == 'two_part':
            rule_en = ('The two parts must add up to the whole sum, so one equation in x settles both parts; the '
                       'question asks for the part at one named rate, not always for x.')
            rule_as = ('দুয়ো অংশৰ যোগফল মুঠ ধনেই হ\'ব লাগে, গতিকে x ৰ এটা সমীকৰণে দুয়ো অংশ নিৰ্ণয় কৰে; প্ৰশ্নই '
                       'নাম লোৱা হাৰৰ অংশটো সোধে, সদায় x নহয়।')

        slip_map = slips(tag, d, value)
        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            said = None
            if amount is not None:
                for target, phrase in slip_map.items():
                    if abs(float(amount) - target) <= 0.02:
                        said = phrase
                        break
            if tag in ('rate_from_amount', 'rate_from_interest', 'rate_ktimes', 'rate_fraction') and amount is not None:
                p = d.get('principal') or d.get('i') or d.get('total')
                t = d.get('t') or d.get('t1') or d.get('k')
                if p is not None and t is not None and tag != 'rate_ktimes':
                    reached = C.si(p, amount, t)
                    en.append(f"'{o}' is not the answer: at {o} the interest would be {rs(reached)}, not "
                              f"{rs(d.get('i') or (d.get('final', 0) - p))}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: {o} হাৰে সুত {rs(reached)} হ'লহেঁতেন, "
                               f"{rs(d.get('i') or (d.get('final', 0) - p))} নহয়।")
                    continue
            if tag in ('time_from_amount', 'time_from_interest', 'time_ktimes_rate', 'time_fraction',
                       'time_same_rate') and amount is not None:
                p = d.get('principal') or d.get('p2')
                r = d.get('r')
                if p is not None and r is not None:
                    reached = C.si(p, r, amount)
                    en.append(f"'{o}' is not the answer: in that time the interest would be {rs(reached)}, not "
                              f"{rs(d.get('i') or (d.get('final', 0) - p))}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: সিমান সময়ত সুত {rs(reached)} হ'লহেঁতেন, "
                               f"{rs(d.get('i') or (d.get('final', 0) - p))} নহয়।")
                    continue
            if said:
                en.append(f"'{o}' is not the answer: that is {said[0]}.")
                as_.append(f"'{o}' উত্তৰ নহয়: সেয়া {said[1]}।")
            elif amount is not None:
                if '%' in o:
                    en.append(f"'{o}' is not the answer: the working above gives {n(value)}%, not {n(amount)}%.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)}% দিয়ে, {n(amount)}% নহয়।")
                elif ':' in o:
                    en.append(f"'{o}' is not the answer: the ratio above is {ratio(value)}, not {ratio(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ অনুপাত {ratio(value)}, {ratio(amount)} নহয়।")
                elif 'year' in o:
                    en.append(f"'{o}' is not the answer: the working above gives {n(value)} years, not {n(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} বছৰ দিয়ে, {n(amount)} নহয়।")
                else:
                    en.append(f"'{o}' is not the answer: the working above gives {rs(value)}, not {rs(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {rs(value)} দিয়ে, {rs(amount)} নহয়।")
            else:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
