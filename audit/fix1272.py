#!/usr/bin/env python3
"""Batch 1272, RRB NTPC profit, loss and discount: recompute all 75 keys, repair two broken rows, rewrite every explanation.

Rows 7 and 8 said a loss while their own numbers give a profit of 33 1/3%: the cost of 20 articles equalled the selling
price of 15, which means each article sells for 20/15 of its cost. The two numbers are swapped, so the cost of 15 equals
the selling price of 20 and the loss is 25%, which is the key that was already marked.
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1272 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/profit-loss-discount/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f'{float(value):.2f}'.rstrip('0').rstrip('.')


def frac(value):
    """A percent that is really a fraction, written as the paper writes it."""
    f = Fraction(value).limit_denominator(1000)
    if f.denominator == 1:
        return f'{f.numerator}%'
    whole = f.numerator // f.denominator
    rest = f - whole
    if whole:
        return f'{whole} {rest.numerator}/{rest.denominator}%'
    return f'{f.numerator}/{f.denominator}%'


def pc(value):
    if Fraction(value).denominator == 1:
        return f'{n(value)}%'
    if Fraction(value).limit_denominator(1000).denominator in (3, 7, 9, 19, 6):
        return frac(value)
    return f'{n(value)}%'


def money(value):
    return f'₹{n(value)}'


def working(tag, d, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'pct_cp_sp':
        word = 'profit' if d['kind'] == 'profit' else 'loss'
        return ((f"The gain or loss is measured on the cost, so ({money(d['sp'])} − {money(d['cp'])}) / {money(d['cp'])} × 100 "
                 f"= {pc(value)} {word}."),
                (f"লাভ বা ক্ষতি ক্ৰয়মূল্যৰ ওপৰত জোখা হয়, গতিকে ({money(d['sp'])} − {money(d['cp'])}) / {money(d['cp'])} × 100 "
                 f"= {pc(value)}।"))
    if tag == 'cp_from_sp':
        sign = '+' if d['kind'] == 'profit' else '−'
        return ((f"The selling price is the cost with a {d['kind']} of {pc(d['p'])} on it, so the cost is {money(d['sp'])} × "
                 f"100 / (100 {sign} {n(d['p'])}) = {money(value)}."),
                (f"বিক্ৰয় মূল্য ক্ৰয়মূল্যত {pc(d['p'])} {d['kind']} যোগ কৰি পোৱা, গতিকে ক্ৰয়মূল্য {money(d['sp'])} × 100 / "
                 f"(100 {sign} {n(d['p'])}) = {money(value)}।"))
    if tag == 'sp_from_cp':
        sign = '+' if d['kind'] == 'profit' else '−'
        return ((f"The selling price carries the {d['kind']} of {pc(d['p'])} on the cost, so it is {money(d['cp'])} × "
                 f"(100 {sign} {n(d['p'])}) / 100 = {money(value)}."),
                (f"বিক্ৰয় মূল্যত ক্ৰয়মূল্যৰ ওপৰত {pc(d['p'])} {d['kind']} থাকে, গতিকে {money(d['cp'])} × "
                 f"(100 {sign} {n(d['p'])}) / 100 = {money(value)}।"))
    if tag == 'lots_cp_sp':
        return ((f"The cost of {n(d['m'])} articles buys the selling price of {n(d['n'])}, so each article sells for "
                 f"{n(d['m'])}/{n(d['n'])} of its cost and the {d['kind']} is ({n(d['m'])} − {n(d['n'])})/{n(d['n'])} × 100 = "
                 f"{pc(value)}."),
                (f"{n(d['m'])} টা বস্তুৰ ক্ৰয়মূল্যৰে {n(d['n'])} টাৰ বিক্ৰয় মূল্য পোৱা যায়, গতিকে প্ৰতিটোৰ বিক্ৰয় মূল্য "
                 f"ক্ৰয়মূল্যৰ {n(d['m'])}/{n(d['n'])} অংশ আৰু শতকৰা হাৰ {pc(value)}।"))
    if tag == 'pct_of_sp':
        if d['kind'] == 'profit':
            return ((f"A profit of {pc(d['p'])} of the selling price means the cost is the other {pc(100 - d['p'])} of it, so "
                     f"the profit on the cost is {n(d['p'])} × 100 / {n(100 - d['p'])} = {pc(value)}."),
                    (f"বিক্ৰয় মূল্যৰ {pc(d['p'])} লাভ মানে ক্ৰয়মূল্য তাক ৰখা {pc(100 - d['p'])} অংশ, গতিকে ক্ৰয়মূল্যৰ ওপৰত "
                     f"লাভ {pc(value)}।"))
        return ((f"A loss of {pc(d['p'])} of the selling price means the cost is {pc(100 + d['p'])} of it, so the loss on the "
                 f"cost is {n(d['p'])} × 100 / {n(100 + d['p'])} = {pc(value)}."),
                (f"বিক্ৰয় মূল্যৰ {pc(d['p'])} ক্ষতি মানে ক্ৰয়মূল্য তাক ৰখা {pc(100 + d['p'])} অংশ, গতিকে ক্ৰয়মূল্যৰ ওপৰত "
                 f"ক্ষতি {pc(value)}।"))
    if tag == 'two_articles':
        return ((f"The two cost prices are {money(d['sp'])} × 100/{n(100 + d['p'])} and {money(d['sp'])} × "
                 f"100/{n(100 - d['q'])}, which add to {money(d['cp'])}, while the two sales bring {money(d['result'])}, so the "
                 f"result is a loss of {pc(abs(value))}."),
                (f"দুয়োটা ক্ৰয়মূল্য {money(d['sp'])} × 100/{n(100 + d['p'])} আৰু {money(d['sp'])} × 100/{n(100 - d['q'])} যোগ "
                 f"কৰি {money(d['cp'])} হয়, আৰু বিক্ৰয়ৰ পৰা {money(d['result'])} পোৱা যায়, গতিকে {pc(abs(value))} ক্ষতি।"))
    if tag == 'mp_discount_cp':
        return ((f"A discount of {pc(d['d'])} on {money(d['mp'])} leaves {money(d['sp'])}, and against the cost of "
                 f"{money(d['cp'])} that is ({money(d['sp'])} − {money(d['cp'])}) × 100 / {money(d['cp'])} = {pc(value)}."),
                (f"{money(d['mp'])} ৰ ওপৰত {pc(d['d'])} ৰেহাইৰ পিছত {money(d['sp'])} থাকে, আৰু {money(d['cp'])} ক্ৰয়মূল্যৰ "
                 f"তুলনাত শতকৰা হাৰ {pc(value)}।"))
    if tag == 'mp_disc_profit_cp':
        sign = '+' if d['kind'] == 'profit' else '−'
        return ((f"A discount of {pc(d['d'])} on {money(d['mp'])} leaves {money(d['sp'])}, and a {d['kind']} of {pc(d['p'])} "
                 f"on the cost means the cost is {money(d['sp'])} × 100/(100 {sign} {n(d['p'])}) = {money(value)}."),
                (f"{money(d['mp'])} ৰ ওপৰত {pc(d['d'])} ৰেহাইৰ পিছত {money(d['sp'])}, আৰু {pc(d['p'])} {d['kind']} ৰ পৰা "
                 f"ক্ৰয়মূল্য {money(value)}।"))
    if tag == 'mark_discount':
        return ((f"Marking {pc(d['up'])} above cost makes the marked price {n(100 + d['up'])}% of cost, and a discount of "
                 f"{pc(d['d'])} leaves {n(100 + d['up'])} × {n(100 - d['d'])}/100 = {n((100 + d['up']) * (100 - d['d']) / 100)}% "
                 f"of cost, so the profit is {pc(value)}."),
                (f"ক্ৰয়মূল্যৰ {pc(d['up'])} ওপৰত চিহ্নিত কৰিলে চিহ্নিত মূল্য ক্ৰয়মূল্যৰ {n(100 + d['up'])}%, আৰু {pc(d['d'])} "
                 f"ৰেহাইৰ পিছত {n((100 + d['up']) * (100 - d['d']) / 100)}% থাকে, গতিকে লাভ {pc(value)}।"))
    if tag == 'mp_cp_ratio':
        return ((f"The marked price must be raised by the profit and cut by the discount, so marked : cost = "
                 f"(100 + {n(d['p'])}) : (100 − {n(d['d'])}) = {n(100 + d['p'])} : {n(100 - d['d'])}, that is "
                 f"{(100 + d['p']) / (100 - d['d'])}."),
                (f"চিহ্নিত মূল্য লাভেৰে বঢ়াই ৰেহাইৰে কমাব লাগে, গতিকে চিহ্নিত : ক্ৰয় = {n(100 + d['p'])} : "
                 f"{n(100 - d['d'])}।"))
    if tag == 'discount_pct':
        return ((f"The discount is {money(d['mp'])} − {money(d['sp'])} = {money(d['mp'] - d['sp'])} and it is measured on the "
                 f"marked price, so it is {pc(value)}."),
                (f"ৰেহাই {money(d['mp'] - d['sp'])}, আৰু তাক চিহ্নিত মূল্যৰ ওপৰত জোখা হয়, গতিকে {pc(value)}।"))
    if tag == 'successive':
        return ((f"After {pc(d['a'])} off, {n(100 - d['a'])}% of the price is left, and the second {pc(d['b'])} off takes it "
                 f"to {n(100 - d['a'])} × {n(100 - d['b'])}/100 = {n((100 - d['a']) * (100 - d['b']) / 100)}%, so the single "
                 f"equal discount is {pc(value)}."),
                (f"{pc(d['a'])} ৰেহাইৰ পিছত {n(100 - d['a'])}% থাকে, আৰু দ্বিতীয় {pc(d['b'])} ৰেহাইৰ পিছত "
                 f"{n((100 - d['a']) * (100 - d['b']) / 100)}% থাকে, গতিকে সমান এক ৰেহাই {pc(value)}।"))
    if tag == 'successive_sp':
        return ((f"The two discounts leave {n(100 - d['a'])}% × {n(100 - d['b'])}% of {money(d['mp'])}, that is "
                 f"{money(d['mp'])} × {n((100 - d['a']) * (100 - d['b']) / 100)}/100 = {money(value)}."),
                (f"দুয়ো ৰেহাইৰ পিছত {money(d['mp'])} ৰ {n((100 - d['a']) * (100 - d['b']) / 100)}% থাকে, অৰ্থাৎ "
                 f"{money(value)}।"))
    if tag == 'false_weight':
        return ((f"He charges for {n(1000)} g but hands over {n(d['w'])} g, so he gains {n(1000)} − {n(d['w'])} = "
                 f"{n(1000 - d['w'])} g on every {n(d['w'])} g sold, which is {pc(value)}."),
                (f"তেওঁ {n(1000)} গ্ৰামৰ দাম লয় কিন্তু {n(d['w'])} গ্ৰামহে দিয়ে, গতিকে প্ৰতি {n(d['w'])} গ্ৰামত "
                 f"{n(1000 - d['w'])} গ্ৰাম লাভ, অৰ্থাৎ {pc(value)}।"))
    if tag == 'profit_false_weight':
        return ((f"The price profit of {pc(d['p'])} multiplies with the weight gain of {n(1000)}/{n(d['w'])}, so the total is "
                 f"{n(100 + d['p'])}/100 × {n(1000)}/{n(d['w'])} = {n((100 + d['p']) * 1000 / (100 * d['w']))} times the cost, "
                 f"a gain of {pc(value)}."),
                (f"দামৰ লাভ {pc(d['p'])} আৰু ওজনৰ লাভ {n(1000)}/{n(d['w'])} একেলগে হোৱাৰ পৰা মুঠ লাভ {pc(value)}।"))
    if tag == 'lots_buy_sell':
        return ((f"Buying {n(d['b_n'])} for {money(d['b_c'])} puts the cost at ₹{n(float(d['cp']))} each and selling {n(d['s_n'])} "
                 f"for {money(d['s_c'])} brings ₹{n(float(d['sp']))} each, so the profit on ₹{n(float(d['cp']))} is {pc(value)}."),
                (f"{money(d['b_c'])} ত {n(d['b_n'])} টা কিনিলে এটাৰ ক্ৰয়মূল্য ₹{n(float(d['cp']))} আৰু {money(d['s_c'])} ত "
                 f"{n(d['s_n'])} টা বেচিলে এটাৰ ₹{n(float(d['sp']))}, গতিকে লাভ {pc(value)}।"))
    if tag == 'had_sold':
        first_word = 'loss' if d['p1'] < 0 else 'profit'
        return ((f"The first sale was a {first_word} of {pc(abs(d['p1']))} and the second would have been a gain of "
                 f"{pc(d['p2'])}, a swing of {pc(abs(d['p2'] - d['p1']))} on the cost, so with ₹{n(d['x'])} as that swing the "
                 f"cost is {money(value)}."),
                (f"প্ৰথম বিক্ৰয়ত {pc(abs(d['p1']))} {first_word} আৰু দ্বিতীয়ত {pc(d['p2'])} লাভ, অৰ্থাৎ ক্ৰয়মূল্যৰ ওপৰত "
                 f"{pc(abs(d['p2'] - d['p1']))} পাৰ্থক্য, গতিকে ক্ৰয়মূল্য {money(value)}।"))
    if tag == 'chain':
        return ((f"C's {money(d['paid'])} is A's cost multiplied by {n(d['f1'])} and then by {n(d['f2'])}, so A's cost is "
                 f"{money(d['paid'])} / ({n(d['f1'])} × {n(d['f2'])}) = {money(value)}."),
                (f"C ৰ {money(d['paid'])} A ৰ ক্ৰয়মূল্য {n(d['f1'])} আৰু {n(d['f2'])} ৰে গুণ কৰি পোৱা, গতিকে A ৰ ক্ৰয়মূল্য "
                 f"{money(value)}।"))
    if tag == 'sp_fraction':
        return ((f"The selling price is {n(d['a'])}/{n(d['b'])} of the cost, so the {d['kind']} is the gap {n(abs(d['a'] - d['b']))} "
                 f"over the cost {n(d['b'])}, that is {pc(value)}."),
                (f"বিক্ৰয় মূল্য ক্ৰয়মূল্যৰ {n(d['a'])}/{n(d['b'])} অংশ, গতিকে পাৰ্থক্য {n(abs(d['a'] - d['b']))} ক ক্ৰয়মূল্য "
                 f"{n(d['b'])} ৰে ভগাই {pc(value)}।"))
    if tag == 'cp_fraction':
        return ((f"The cost is {n(d['a'])}/{n(d['b'])} of the selling price, so the selling price is {n(d['b'])}/{n(d['a'])} of "
                 f"the cost and the {d['kind']} is the gap over the cost, that is {pc(value)}."),
                (f"ক্ৰয়মূল্য বিক্ৰয় মূল্যৰ {n(d['a'])}/{n(d['b'])} অংশ, গতিকে বিক্ৰয় মূল্য ক্ৰয়মূল্যৰ {n(d['b'])}/{n(d['a'])} "
                 f"অংশ আৰু {d['kind']} {pc(value)}।"))
    if tag == 'lemons':
        return ((f"{n(d['n1'])} lemons sold for ₹{n(d['price1'])} at a loss of {pc(d['loss'])} cost ₹{n(d['cp_total'])}, so one "
                 f"lemon costs ₹{n(d['cp_each'])}; to gain {pc(d['gain'])} on ₹{n(d['price2'])} he must sell lemons costing "
                 f"₹{n(d['price2'] * 100 / (100 + d['gain']))}, which is {n(value)} lemons."),
                (f"{n(d['n1'])} টা লেমু ₹{n(d['price1'])} ত {pc(d['loss'])} ক্ষতিৰে বেচিলে ক্ৰয়মূল্য ₹{n(d['cp_total'])}, গতিকে "
                 f"এটাৰ দাম ₹{n(d['cp_each'])}; ₹{n(d['price2'])} ত {pc(d['gain'])} লাভৰ বাবে {n(value)} টা লেমু বেচিব লাগে।"))
    if tag == 'buy_less_sell_less':
        return ((f"With cost C the first sale is (100 + {n(d['p1'])})C; bought {pc(d['less'])} cheaper and sold ₹{n(d['x'])} "
                 f"less it must earn {pc(d['p2'])}, which solves to C = {money(value)}."),
                (f"ক্ৰয়মূল্য C হ'লে প্ৰথম বিক্ৰয় (100 + {n(d['p1'])})C; {pc(d['less'])} সস্তাত কিনি ₹{n(d['x'])} কমত বেচিলে "
                 f"{pc(d['p2'])} লাভৰ পৰা C = {money(value)}।"))
    raise SystemExit(f'no working for tag {tag}')


def main():
    base = '/tmp/b1272.json' if os.path.exists('/tmp/b1272.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # rows 7 and 8 announced a loss while the numbers gave a profit of 33 1/3%: the two counts are swapped
    qs[7]['q']['en'] = ('The cost price of 15 articles equals the selling price of 20 articles. The loss percent is:')
    qs[7]['q']['as'] = '15 টা বস্তুৰ ক্ৰয়মূল্য 20 টা বস্তুৰ বিক্ৰয় মূল্যৰ সমান। ক্ষতিৰ শতকৰা হাৰ:'
    qs[8]['q']['en'] = ('The cost price of 12 articles equals the selling price of 16 articles. The loss percent is:')
    qs[8]['q']['as'] = '12 টা বস্তুৰ ক্ৰয়মূল্য 16 টা বস্তুৰ বিক্ৰয় মূল্যৰ সমান। ক্ষতিৰ শতকৰা হাৰ:'

    for i, q in enumerate(qs):
        value, tag, d = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, d, value)
        rule_en = ('Every one of these rows turns on the same base: profit or loss is always counted on the cost price, '
                   'while a discount is always counted on the marked price, so the two percentages can never be added or '
                   'subtracted directly.')
        rule_as = ('প্ৰতিটো শাৰী এটা ভিত্তিত ঘূৰে: লাভ বা ক্ষতি সদায় ক্ৰয়মূল্যৰ ওপৰত জোখা হয়, কিন্তু ৰেহাই সদায় চিহ্নিত '
                   'মূল্যৰ ওপৰত, গতিকে দুয়ো শতাংশ পোনপটীয়াকৈ যোগ বা বিয়োগ কৰিব নোৱাৰি।')
        if tag in ('successive', 'successive_sp'):
            rule_en = ('Successive discounts multiply the fractions of the price that survive, they never add, because the '
                       'second discount is taken on what the first one left.')
            rule_as = ('ধাৰাবাহিক ৰেহাইত ৰৈ যোৱা দামৰ ভগ্নাংশবোৰ পৰস্পৰে গুণ হয়, যোগ নহয়, কাৰণ দ্বিতীয় ৰেহাই প্ৰথমৰ পিছত '
                       'ৰৈ যোৱা দামৰ ওপৰতহে লোৱা হয়।')
        if tag in ('false_weight', 'profit_false_weight'):
            rule_en = ('A false weight is a hidden profit on quantity: the dealer charges for a full kilogram but hands over '
                       'less, so the gain is the shortfall divided by what he actually gives.')
            rule_as = ('ভুৱা ওজন পৰিমাণৰ ওপৰত লুকুৱা লাভ: ব্যৱসায়ীয়ে পূৰ্ণ কিলোগ্ৰামৰ দাম লয় কিন্তু কম দিয়ে, গতিকে লাভ '
                       'হ\'ল দিয়া ওজনৰ ওপৰত খাটি পৰিমাণ।')
        if tag == 'two_articles':
            rule_en = ('Selling two articles at the same price, one at a profit of x% and one at a loss of x%, always loses '
                       'x²/100 percent, because the loss is charged on the larger cost.')
            rule_as = ('একে দামত দুটা বস্তু, এটাত x% লাভ আৰু আনটোত x% ক্ষতি হ\'লে সদায় x²/100 শতাংশ ক্ষতি হয়, কাৰণ ক্ষতি '
                       'ডাঙৰ ক্ৰয়মূল্যৰ ওপৰত পৰে।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
                continue
            if '₹' in o:
                en.append(f"'{o}' is not the answer: the working above gives {money(value)}, not {o}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {money(value)} দিয়ে।")
            elif amount < 0 or 'loss of' in o:
                en.append(f"'{o}' is not the answer: the result is a loss of {pc(abs(value))}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ফল {pc(abs(value))} ক্ষতি।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {pc(value)}, not {pc(amount)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {pc(value)} দিয়ে, {pc(amount)} নহয়।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
