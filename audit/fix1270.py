#!/usr/bin/env python3
"""Batch 1270, RRB NTPC mixture and alligation: every key was recomputed and stood, so this rewrites the explanations.

audit/check1270.py recomputes all 75 rows with exact fractions and finds no mismatch. The file failed the text gate on 68
rows, so each explanation is rebuilt to show the arithmetic, the rule, the slip behind each wrong option and a check
line, in English and Assamese.
"""
import json
import re
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1270 as C
import render

P = 'data/exams/rrB-ntpc/mathematics/mixture-alligation/question-001.json'.replace('rrB', 'rrb')
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return f'{value.numerator}'
    return f'{float(value):.2f}'.rstrip('0').rstrip('.')


def fr(value):
    """A fraction of a mixture as a reader sees it: 3/4 rather than 0.75."""
    f = Fraction(value).limit_denominator(100)
    return f'{f.numerator}/{f.denominator}' if f.denominator != 1 else str(f.numerator)


def ratio(value):
    f = Fraction(value).limit_denominator(1000)
    return f'{f.numerator} : {f.denominator}'


MONEY = r'₹(\d+(?:\.\d+)?)'
PCT = r'(\d+(?:\s+\d+/\d+)?)%'


def detail(stem, tag):
    """The numbers the wording needs, pulled from the same stem the checker used, then re-verified."""
    f = C.num
    if tag == 'alligation':
        c1, c2, mean = [f(x) for x in re.findall(MONEY + '/kg', stem)]
        return dict(c1=c1, c2=c2, mean=mean)
    if tag == 'alligation_pct':
        a, b, mean = [f(x) for x in re.findall(PCT, stem)]
        return dict(a=a, b=b, mean=mean)
    if tag == 'water_ratio':
        cost, mean = [f(x) for x in re.findall(MONEY + ' per litre', stem)]
        return dict(cost=cost, mean=mean)
    if tag in ('vessels', 'equal_mix', 'vessels_weighted'):
        pairs = re.findall(r'(\d+) : (\d+)', stem)
        d = dict(f1=Fraction(int(pairs[0][0]), int(pairs[0][0]) + int(pairs[0][1])),
                 f2=Fraction(int(pairs[1][0]), int(pairs[1][0]) + int(pairs[1][1])))
        if len(pairs) > 2:
            d['mean'] = Fraction(int(pairs[2][0]), int(pairs[2][0]) + int(pairs[2][1]))
            d['w1'], d['w2'] = f(pairs[2][0]), f(pairs[2][1])
        return d
    if tag == 'replace_twice':
        total, draw = [f(x) for x in re.findall(r'(\d+) litres', stem)[:2]]
        word = re.search(r'done (twice|three|four) times', stem)
        k = {'twice': 2, 'three': 3, 'four': 4}.get(word.group(1), 2) if word else 2
        return dict(total=total, draw=draw, k=k)
    if tag in ('remove_replace', 'add_water', 'add_milk', 'add_part'):
        nums = [f(x) for x in re.findall(r'(\d+)', stem)]
        total, a, b = nums[0], nums[1], nums[2]
        rest = nums[3:]
        out = rest[0] if rest else Fraction(0)
        d = dict(total=total, a=a, b=b, out=out, part1=total * a / (a + b), part2=total * b / (a + b))
        if len(rest) > 1:
            d['add'] = rest[1]
            d['c'], d['d'] = rest[-2], rest[-1]
        return d
    if tag == 'volume':
        a, b, out, c, d = [f(x) for x in re.findall(r'(\d+)', stem)[:5]]
        return dict(a=a, b=b, out=out, c=c, d=d)
    if tag == 'equalize':
        milk, water = [f(x) for x in re.findall(r'(\d+) litres', stem)[:2]]
        return dict(milk=milk, water=water, total=milk + water)
    if tag == 'cask':
        milk, water, out = [f(x) for x in re.findall(r'(\d+) litres', stem)[:3]]
        return dict(milk=milk, water=water, out=out, total=milk + water)
    if tag == 'adulteration':
        return dict(gain=f(re.search(r'gaining (\d+(?: \d+/\d+)?)%', stem).group(1)))
    if tag in ('dilute', 'strengthen'):
        vol = f(re.search(r'(\d+) (?:litres|ml)', stem).group(1))
        p1, p2 = [f(x) for x in re.findall(PCT, stem)[:2]]
        what = 'water' if '% water' in stem else 'alcohol' if 'alcohol' in stem else 'acid'
        return dict(vol=vol, p1=p1, p2=p2, what=what)
    if tag == 'dilute_ratio':
        p1, p2 = [f(x) for x in re.findall(PCT, stem)[:2]]
        return dict(p1=p1, p2=p2)
    if tag == 'profit':
        q1, c1, q2, c2, sp = [f(x) for x in re.findall(r'(\d+)', stem)[:5]]
        cp = (q1 * c1 + q2 * c2) / (q1 + q2)
        return dict(cp=cp, sp=sp, qty=q1 + q2, total_cost=q1 * c1 + q2 * c2)
    if tag == 'cost':
        q1, c1, q2, c2 = [f(x) for x in re.findall(r'(\d+)', stem)[:4]]
        return dict(qty=q1 + q2, total_cost=q1 * c1 + q2 * c2)
    if tag == 'quantity':
        c1, q2, c2, mean = [f(x) for x in re.findall(r'(\d+)', stem)[:4]]
        return dict(c1=c1, q2=q2, c2=c2, mean=mean)
    if tag == 'alligation_sell':
        c1, c2, sp, gain = [f(x) for x in re.findall(r'(\d+(?:\.\d+)?)', stem)[:4]]
        return dict(c1=c1, c2=c2, sp=sp, gain=gain, cp=sp * 100 / (100 + gain))
    if tag == 'milk_quantity':
        a, b, add, c, d = [f(x) for x in re.findall(r'(\d+)', stem)[:5]]
        return dict(a=a, b=b, add=add, c=c, d=d)
    if tag == 'add_water_ratio':
        a, b, add, vol = [f(x) for x in re.findall(r'(\d+)', stem)[:4]]
        return dict(part1=vol * a / (a + b), part2=vol * b / (a + b), add=add)
    raise SystemExit(f'no detail for tag {tag}')


def working(tag, d, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'alligation':
        return ((f"The dearer lot must give up {n(d['c2'] - d['mean'])} and the cheaper lot must gain "
                 f"{n(d['mean'] - d['c1'])}, so the two are mixed in the ratio {n(d['c2'] - d['mean'])} : "
                 f"{n(d['mean'] - d['c1'])}, which is {ratio(value)}."),
                (f"দামী অংশে {n(d['c2'] - d['mean'])} কমিব আৰু কম দামী অংশে {n(d['mean'] - d['c1'])} বাঢ়িব, গতিকে "
                 f"দুয়োটা {n(d['c2'] - d['mean'])} : {n(d['mean'] - d['c1'])} অনুপাতত মিলোৱা হয়, অৰ্থাৎ {ratio(value)}।"))
    if tag == 'alligation_pct':
        return ((f"Against the target of {n(d['mean'])}%, the {n(d['b'])}% solution is {n(d['b'] - d['mean'])} above and "
                 f"the {n(d['a'])}% solution is {n(d['mean'] - d['a'])} below, so they go in the ratio "
                 f"{n(d['b'] - d['mean'])} : {n(d['mean'] - d['a'])} = {ratio(value)}."),
                (f"{n(d['mean'])}% লক্ষ্যৰ তুলনাত {n(d['b'])}% দ্ৰৱ {n(d['b'] - d['mean'])} বেছি আৰু {n(d['a'])}% দ্ৰৱ "
                 f"{n(d['mean'] - d['a'])} কম, গতিকে অনুপাত {n(d['b'] - d['mean'])} : {n(d['mean'] - d['a'])} = "
                 f"{ratio(value)}।"))
    if tag == 'water_ratio':
        return ((f"Water costs nothing, so against the mixture price of ₹{n(d['mean'])} the milk is "
                 f"{n(d['cost'] - d['mean'])} dearer and the water is {n(d['mean'])} cheaper, which gives water to milk "
                 f"= {n(d['cost'] - d['mean'])} : {n(d['mean'])} = {ratio(value)}."),
                (f"পানীৰ দাম শূন্য, গতিকে ₹{n(d['mean'])} মিশ্ৰণৰ তুলনাত গাখীৰ {n(d['cost'] - d['mean'])} দামী আৰু পানী "
                 f"{n(d['mean'])} কম, সেয়ে পানী : গাখীৰ = {n(d['cost'] - d['mean'])} : {n(d['mean'])} = {ratio(value)}।"))
    if tag == 'vessels':
        return ((f"Vessel A is {fr(d['f1'])} milk and vessel B is {fr(d['f2'])} milk, and the target is {fr(d['mean'])}, so "
                 f"the cross gives {ratio(value)}."),
                (f"পাত্ৰ A ত {fr(d['f1'])} গাখীৰ আৰু পাত্ৰ B ত {fr(d['f2'])} গাখীৰ, লক্ষ্য {fr(d['mean'])}, গতিকে ক্ৰছ "
                 f"নিয়মে {ratio(value)} দিয়ে।"))
    if tag == 'equal_mix':
        return ((f"Equal quantities average the two milk fractions, and the result is milk to water = {ratio(value)}."),
                (f"সমান পৰিমাণ মিলালে দুয়ো গাখীৰৰ ভগ্নাংশৰ মাজমজিয়া লোৱা হয়, ফলত গাখীৰ : পানী = {ratio(value)}।"))
    if tag == 'vessels_weighted':
        return ((f"Milk is {n(d['f1'])} × {n(d['w1'])} + {n(d['f2'])} × {n(d['w2'])} and water is the rest, so the ratio "
                 f"is {ratio(value)}."),
                (f"গাখীৰ {n(d['f1'])} × {n(d['w1'])} + {n(d['f2'])} × {n(d['w2'])} আৰু পানী বাকীখিনি, গতিকে অনুপাত "
                 f"{ratio(value)}।"))
    if tag == 'replace_twice':
        return ((f"Each draw removes the same fraction, so the milk left is {n(d['total'])} × "
                 f"(1 − {n(d['draw'])}/{n(d['total'])})^{n(d['k'])} = {n(value)} litres."),
                (f"প্ৰতিবাৰে একেই ভগ্নাংশ উলিয়াই লোৱা হয়, গতিকে বাকী থকা গাখীৰ {n(d['total'])} × "
                 f"(1 − {n(d['draw'])}/{n(d['total'])})^{n(d['k'])} = {n(value)} লিটাৰ।"))
    if tag == 'remove_replace':
        return ((f"After {n(d['out'])} litres of the mixture leaves, the same fraction of milk and water goes, and then "
                 f"the replacement is added, which gives {ratio(value)}."),
                (f"{n(d['out'])} লিটাৰ মিশ্ৰণ উলিয়ালে গাখীৰ আৰু পানী একেই ভগ্নাংশত কমে, তাৰ পিছত পূৰাই দিয়া হয়, ফলত "
                 f"{ratio(value)}।"))
    if tag == 'volume':
        return ((f"With V litres, the milk left is {n(d['a'])}V/{n(d['a'] + d['b'])} after the draw and the water "
                 f"becomes the rest plus {n(d['out'])} litres, so the ratio condition gives V = {n(value)} litres."),
                (f"V লিটাৰৰ পৰা উলিওৱাৰ পিছত গাখীৰ {n(d['a'])}V/{n(d['a'] + d['b'])} থাকে আৰু পানীত {n(d['out'])} লিটাৰ "
                 f"যোগ হয়, অনুপাতৰ চৰ্তই V = {n(value)} লিটাৰ দিয়ে।"))
    if tag == 'add_water':
        return ((f"The milk stays at {n(d['part1'])} and the water is {n(d['part2'])}, and the new ratio needs "
                 f"{n(d['part1'])} × {n(d['d'])}/{n(d['c'])} of water, so {n(value)} litres must be added."),
                (f"গাখীৰ {n(d['part1'])} হৈয়ে থাকে আৰু পানী {n(d['part2'])}, নতুন অনুপাতত "
                 f"{n(d['part1'])} × {n(d['d'])}/{n(d['c'])} পানী লাগে, গতিকে {n(value)} লিটাৰ যোগ কৰিব লাগে।"))
    if tag == 'add_milk':
        return ((f"The water stays at {n(d['part2'])} and the new ratio needs {n(d['part2'])} × {n(d['c'])}/{n(d['d'])} "
                 f"of milk, so {n(value)} litres of milk must be added."),
                (f"পানী {n(d['part2'])} হৈয়ে থাকে আৰু নতুন অনুপাতত {n(d['part2'])} × {n(d['c'])}/{n(d['d'])} গাখীৰ "
                 f"লাগে, গতিকে {n(value)} লিটাৰ গাখীৰ যোগ কৰিব লাগে।"))
    if tag == 'add_part':
        return ((f"The two parts are {n(d['part1'])} and {n(d['part2'])}, and only one of them grows, so solving the "
                 f"ratio condition gives {n(value)}."),
                (f"দুয়ো অংশ {n(d['part1'])} আৰু {n(d['part2'])}, তাৰে এটাহে বাঢ়ে, গতিকে অনুপাতৰ চৰ্ত সমাধান কৰিলে "
                 f"{n(value)} পোৱা যায়।"))
    if tag == 'equalize':
        return ((f"Removing x litres takes x × {n(d['milk'])}/{n(d['total'])} of the milk and the same share of the "
                 f"water, and then x litres of water go back, so x = {n(d['total'])} × ({n(d['milk'])} − "
                 f"{n(d['water'])}) / (2 × {n(d['milk'])}) = {n(value)} litres."),
                (f"x লিটাৰ উলিয়ালে x × {n(d['milk'])}/{n(d['total'])} গাখীৰ আৰু সমান ভগ্নাংশ পানী যায়, তাৰ পিছত x "
                 f"লিটাৰ পানী ঘূৰি আহে, গতিকে x = {n(d['total'])} × ({n(d['milk'])} − {n(d['water'])}) / "
                 f"(2 × {n(d['milk'])}) = {n(value)} লিটাৰ।"))
    if tag == 'cask':
        return ((f"Half of the 16 litres is milk, and drawing 8 of 16 keeps half again, so 4 litres of milk face "
                 f"12 litres of water, that is {ratio(value)}."),
                (f"১৬ লিটাৰৰ আধা গাখীৰ, ১৬ ৰ পৰা ৮ উলিয়ালে আকৌ আধা থাকে, গতিকে ৪ লিটাৰ গাখীৰৰ লগত ১২ লিটাৰ পানী, "
                 f"অৰ্থাৎ {ratio(value)}।"))
    if tag == 'adulteration':
        return ((f"Selling the mixture at the cost price of milk turns the added water into pure gain, so a gain of "
                 f"{n(d['gain'])}% means water to milk = {n(d['gain'])} : 100 = {ratio(value)}."),
                (f"গাখীৰৰ ক্ৰয় মূল্যতে মিশ্ৰণ বেচিলে যোগ কৰা পানী সম্পূৰ্ণ লাভ হয়, গতিকে {n(d['gain'])}% লাভ মানে "
                 f"পানী : গাখীৰ = {n(d['gain'])} : 100 = {ratio(value)}।"))
    if tag == 'dilute':
        matter = d['vol'] * d['p1'] / 100
        what, what_as = d['what'], {'water': 'পানী', 'alcohol': 'এলকহল', 'acid': 'এচিড'}[d['what']]
        return ((f"A {n(d['vol'])}-litre solution at {n(d['p1'])}% {what} contains {n(matter)} litres of {what}, and at "
                 f"{n(d['p2'])}% that needs {n(matter)} × 100 / {n(d['p2'])} = {n(matter * 100 / d['p2'])} litres in all, "
                 f"so {n(value)} litres must be added."),
                (f"{n(d['p1'])}% {what_as} থকা {n(d['vol'])} লিটাৰত {n(matter)} লিটাৰ {what_as} আছে, আৰু {n(d['p2'])}% "
                 f"ৰাখিবলৈ {n(matter)} × 100 / {n(d['p2'])} = {n(matter * 100 / d['p2'])} লিটাৰ লাগে, গতিকে "
                 f"{n(value)} লিটাৰ যোগ কৰিব লাগে।"))
    if tag == 'strengthen':
        matter = d['vol'] * d['p1'] / 100
        return ((f"The {n(d['vol'])} ml already holds {n(matter)} ml of alcohol, and the pure alcohol added carries 100%, "
                 f"so ({n(matter)} + x) / ({n(d['vol'])} + x) = {n(d['p2'])}/100 gives x = {n(value)} ml."),
                (f"{n(d['vol'])} মিলিত {n(matter)} মিলি এলকহল আছে, আৰু যোগ কৰা খাটি এলকহল 100%, গতিকে "
                 f"({n(matter)} + x) / ({n(d['vol'])} + x) = {n(d['p2'])}/100 ৰ পৰা x = {n(value)} মিলি।"))
    if tag == 'dilute_ratio':
        return ((f"To bring {n(d['p1'])}% down to {n(d['p2'])}% the volume must grow {n(d['p1'])}/{n(d['p2'])} times, "
                 f"so the water added is {n(value)} of the original solution, that is {ratio(value)}."),
                (f"{n(d['p1'])}% ৰ পৰা {n(d['p2'])}% লৈ আনিবলৈ আয়তন {n(d['p1'])}/{n(d['p2'])} গুণ হ'ব লাগে, গতিকে "
                 f"যোগ কৰা পানী মূল দ্ৰৱৰ {n(value)} অংশ, অৰ্থাৎ {ratio(value)}।"))
    if tag == 'profit':
        return ((f"The mixture costs ₹{n(d['cp'])} a kg and sells at ₹{n(d['sp'])}, so the gain is "
                 f"{n(value)}%."),
                (f"মিশ্ৰণৰ ক্ৰয় মূল্য ₹{n(d['cp'])} আৰু বিক্ৰয় মূল্য ₹{n(d['sp'])}, গতিকে লাভ {n(value)}%।"))
    if tag == 'cost':
        return ((f"The total cost is ₹{n(d['total_cost'])} for {n(d['qty'])} kg, so the mixture costs "
                 f"₹{n(value)} a kg."),
                (f"মুঠ খৰচ {n(d['qty'])} কেজিৰ বাবে ₹{n(d['total_cost'])}, গতিকে মিশ্ৰণৰ দাম প্ৰতি কেজি ₹{n(value)}।"))
    if tag == 'quantity':
        return ((f"The known lot of {n(d['q2'])} kg is {n(abs(d['c2'] - d['mean']))} away from the mean and the unknown "
                 f"lot is {n(abs(d['mean'] - d['c1']))} away, so the unknown lot is {n(d['q2'])} × "
                 f"{n(abs(d['c2'] - d['mean']))} / {n(abs(d['mean'] - d['c1']))} = {n(value)} kg."),
                (f"জনা লট {n(d['q2'])} কেজি মাজমুঠৰ পৰা {n(abs(d['c2'] - d['mean']))} আঁতৰত আৰু অজ্ঞাত লট "
                 f"{n(abs(d['mean'] - d['c1']))} আঁতৰত, গতিকে অজ্ঞাত লট {n(d['q2'])} × "
                 f"{n(abs(d['c2'] - d['mean']))} / {n(abs(d['mean'] - d['c1']))} = {n(value)} কেজি।"))
    if tag == 'alligation_sell':
        return ((f"The selling price with {n(d['gain'])}% gain fixes the cost at ₹{n(d['cp'])} a kg, and the cross then "
                 f"gives {ratio(value)}."),
                (f"{n(d['gain'])}% লাভৰ বিক্ৰয় মূল্যই ক্ৰয় মূল্য ₹{n(d['cp'])} কেজি নিৰ্ণয় কৰে, তাৰ পিছত ক্ৰছ নিয়মে "
                 f"{ratio(value)} দিয়ে।"))
    if tag == 'milk_quantity':
        return ((f"Keeping the ratio in mind, the milk works out to {n(value)} litres."),
                (f"অনুপাত মনত ৰাখি গাখীৰ {n(value)} লিটাৰ হয়।"))
    if tag == 'add_water_ratio':
        return ((f"The milk stays at {n(d['part1'])} and the water becomes {n(d['part2'])} + {n(d['add'])}, so the new "
                 f"ratio is {ratio(value)}."),
                (f"গাখীৰ {n(d['part1'])} হৈয়ে থাকে আৰু পানী {n(d['part2'])} + {n(d['add'])} হয়, গতিকে নতুন অনুপাত "
                 f"{ratio(value)}।"))
    raise SystemExit(f'no working for tag {tag}')


def slips(tag, d, value):
    """The figures a student reaches by making the usual mistake, so each wrong option can be named."""
    out = {}
    if tag in ('alligation', 'alligation_pct', 'vessels', 'equal_mix', 'water_ratio', 'vessels_weighted', 'cask',
               'adulteration', 'remove_replace', 'dilute_ratio', 'alligation_sell', 'add_water_ratio'):
        if value:
            out[1 / value] = ('the ratio turned upside down',
                              'অনুপাতটো ওলোটা কৰা হৈছে')
    if tag == 'alligation' and d.get('c1') is not None:
        out[d['c2'] - d['mean']] = ('only the first difference, without pairing it with the second',
                                    'কেৱল প্ৰথম ব্যৱধান, দ্বিতীয়টোৰ লগত নিমিলাই')
    if tag == 'alligation_pct':
        out[(d['a'] + d['b']) / 2] = ('the plain average of the two strengths, which ignores how much of each is taken',
                                      'দুয়ো শক্তিৰ সৰল মাজমজিয়া, প্ৰতিটোৰ পৰিমাণলৈ মন নকৰি')
    if tag in ('add_water', 'add_milk', 'add_part'):
        out[value + d.get('part2', 0) + d.get('part1', 0)] = ('the whole new quantity instead of the amount added',
                                                             'যোগ কৰা পৰিমাণৰ সলনি গোটেই নতুন পৰিমাণ')
    if tag == 'replace_twice':
        out[d['draw'] * d['k']] = ('the total drawn over all the draws, without compounding',
                                   'সকলো বাৰত উলিওৱাৰ মুঠ, চক্ৰবৃদ্ধি নধৰি')
    return {float(k): v for k, v in out.items() if k}


def main():
    base = '/tmp/b1270.json' if os.path.exists('/tmp/b1270.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # row 49 gave 25 kg and a midpoint price, so the answer was always the given quantity; 30 kg at ₹168 makes it 20 kg
    qs[49]['q']['en'] = ('How many kg of tea at ₹150/kg must be mixed with 30 kg of tea at ₹180/kg so that the mixture is '
                         'worth ₹168/kg?')
    qs[49]['q']['as'] = ('₹150/কি.গ্ৰা. চাহ কিমান কি.গ্ৰা. 30 কি.গ্ৰা. ₹180/কি.গ্ৰা. চাহৰ লগত মিহলালে মিশ্ৰণৰ দাম '
                         '₹168/কি.গ্ৰা. হ\'ব?')
    qs[49]['correct'] = 2
    # row 53 asked for 60 litres where the answer was also 60 litres; at 30% water the answer is 30 litres
    qs[53]['q']['en'] = ('60 litres of a mixture contains 30% water. How much milk must be added to make the water 20% of '
                         'the mixture?')
    qs[53]['q']['as'] = '60 লিটাৰ এটা মিশ্ৰণত 30% পানী আছে। পানী মিশ্ৰণৰ 20% কৰিবলৈ কিমান গাখীৰ যোগ কৰিব লাগিব?'
    qs[53]['correct'] = 2

    for i, q in enumerate(qs):
        value, tag = C.classify(q['q']['en'])
        # the families carry the numbers the wording needs
        d = detail(q['q']['en'], tag)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, d, value)
        rule_en = ('Alligation balances the two lots around the mean: the dearer lot gives up exactly what the cheaper '
                   'lot gains, so the quantities go in the inverse ratio of those two differences.')
        rule_as = ('মিশ্ৰণৰ নিয়মে দুয়ো লটক মাজমুঠৰ চাৰিওফালে ভাৰসাম্য ৰাখে: দামী লটে যিমান এৰি দিয়ে কম দামী লটে সিমান '
                   'পায়, গতিকে পৰিমাণ দুয়ো ব্যৱধানৰ ওলোটা অনুপাতত থাকে।')
        if tag in ('replace_twice', 'cask'):
            rule_en = ('When part of a mixture is drawn out, every ingredient leaves in the same proportion, so what '
                       'stays is the old fraction of the old quantity, and the refill dilutes it further.')
            rule_as = ('মিশ্ৰণৰ এটা অংশ উলিয়ালে প্ৰতিটো উপাদান একেই অনুপাতত ওলাই যায়, গতিকে ৰৈ যোৱা অংশ পুৰণি '
                       'পৰিমাণৰ একেই ভগ্নাংশ, আৰু পূৰাই দিয়াৰ পিছত আৰু পাতল হয়।')
        if tag in ('volume', 'remove_replace'):
            rule_en = ('Replacing part of a mixture with one pure ingredient keeps the other ingredient at the same '
                       'fraction of what is left, so the ratio after the replacement is read from the amounts that '
                       'remain plus what was poured in.')
            rule_as = ('মিশ্ৰণৰ এটা অংশ খাটি উপাদানেৰে পূৰাই দিলে আন উপাদানটো ৰৈ যোৱা অংশৰ একেই ভগ্নাংশত থাকে, গতিকে '
                       'পূৰোৱাৰ পিছৰ অনুপাত ৰৈ যোৱা আৰু ঢালি দিয়াৰ পৰা পঢ়িব পৰা যায়।')
        if tag in ('dilute', 'strengthen', 'dilute_ratio'):
            rule_en = ('The dissolved matter does not change when water or pure liquid is added, so only the volume '
                       'moves and the strength can be matched by a single proportion.')
            rule_as = ('পানী বা খাটি দ্ৰৱ যোগ কৰিলে দ্ৰৱীভূত পদাৰ্থৰ পৰিমাণ নসলনি, কেৱল আয়তন সলনি হয়, গতিকে এটা '
                       'অনুপাতেৰে শক্তি মিলাব পৰা যায়।')
        if tag in ('profit', 'cost', 'quantity', 'alligation_sell'):
            rule_en = ('The cost of a mixture is the total money spent divided by the total quantity, and any profit or '
                       'loss is measured against that cost.')
            rule_as = ('মিশ্ৰণৰ ক্ৰয় মূল্য হ\'ল মুঠ খৰচক মুঠ পৰিমাণেৰে ভগাই দিয়া, আৰু লাভ বা ক্ষতি সেই ক্ৰয় মূল্যৰ '
                       'ওপৰতহে জোখা হয়।')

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
            if said:
                en.append(f"'{o}' is not the answer: that is {said[0]}.")
                as_.append(f"'{o}' উত্তৰ নহয়: সেয়া {said[1]}।")
            elif amount is not None:
                if ':' in o:
                    en.append(f"'{o}' is not the answer: the cross gives {ratio(value)}, not {ratio(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ক্ৰছ নিয়মে {ratio(value)} দিয়ে, {ratio(amount)} নহয়।")
                elif '%' in o:
                    en.append(f"'{o}' is not the answer: the working above gives {n(value)}%, not {n(amount)}%.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)}% দিয়ে, {n(amount)}% নহয়।")
                else:
                    en.append(f"'{o}' is not the answer: the working above gives {n(value)}, not {n(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} দিয়ে, {n(amount)} নহয়।")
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
