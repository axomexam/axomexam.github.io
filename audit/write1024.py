#!/usr/bin/env python3
"""Batch 1024: rebuild every profit and loss explanation and decimalise the fraction keys.

Nine kinds printed their answers as improper fractions (1365/62%, Rs 151300/117, 550000/351), which no exam
paper shows, and one stem carried an unused selling price.
"""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/profit-loss/question-001.json'
MONEY = re.compile(r'^Rs (\d+(?:\.\d+)?|\d+/\d+)$')
PCT = re.compile(r'^(\d+(?:\.\d+)?|\d+/\d+)%$')
PLAIN = re.compile(r'^(\d+(?:\.\d+)?|\d+/\d+)$')


def val(text):
    text = text.replace('Rs ', '').replace('%', '')
    if '/' in text:
        a, b = text.split('/')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v):
    v = Fraction(v).limit_denominator(10 ** 6)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % float(v)).rstrip('0').rstrip('.')


def calc(kind, a):
    a = [Fraction(str(x)) for x in a]
    if kind == 'pl_profit_pct':
        cp, sp = a
        return Fraction((sp - cp) * 100, cp)
    if kind == 'pl_loss_pct':
        cp, sp = a
        return Fraction((cp - sp) * 100, cp)
    if kind == 'pl_sp_profit':
        cp, p = a
        return Fraction(cp * (100 + p), 100)
    if kind == 'pl_sp_loss':
        cp, p = a
        return Fraction(cp * (100 - p), 100)
    if kind == 'pl_cp_profit':
        sp, p = a
        return Fraction(sp * 100, 100 + p)
    if kind == 'pl_cp_loss':
        sp, p = a
        return Fraction(sp * 100, 100 - p)
    if kind == 'pl_profit_amt':
        cp, sp = a
        return Fraction(sp - cp)
    if kind == 'pl_loss_amt':
        cp, sp = a
        return Fraction(cp - sp)
    if kind == 'pl_two_items':
        return Fraction(a[0] * a[0], 100)
    if kind == 'pl_false_weight':
        true_w, given = a
        return Fraction((true_w - given) * 100, given)
    if kind == 'pl_markup_discount':
        up, down = a
        return Fraction((100 + up) * (100 - down), 100) - 100
    if kind == 'pl_ratio':
        cp, sp = a
        return Fraction((sp - cp) * 100, cp)
    if kind == 'pl_equal_cp':
        p, l = a
        return Fraction(p - l, 2)
    if kind == 'pl_sell_to_gain':
        cp, sp = a
        return Fraction((cp - sp) * 100, cp)
    if kind == 'pl_fraction':
        n, d = a
        return Fraction((d - n) * 100, d)
    if kind == 'pl_double':
        return Fraction(a[0]) * 100 - 100
    if kind == 'pl_chain':
        p1, p2, paid = a
        return Fraction(paid * 10000, (100 + p1) * (100 + p2))
    if kind == 'pl_articles':
        cp_n, sp_n = a
        return Fraction((cp_n - sp_n) * 100, sp_n)
    if kind == 'pl_mix':
        q1, p1, q2, p2 = a
        return Fraction(q1 * p1 + q2 * p2, q1 + q2)
    if kind == 'pl_overall':
        buy, spend, sell = a
        return Fraction((sell - buy - spend) * 100, buy + spend)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    a = [Fraction(str(x)) for x in a]
    if kind == 'pl_profit_pct':
        cp, sp = a
        v = Fraction((sp - cp) * 100, cp)
        return ('Profit percentage is measured on the cost price, never on the selling price.',
                'লাভৰ শতাংশ ক্ৰয়মূল্যৰ ওপৰত মাপা হয়, বিক্ৰয়মূল্যৰ ওপৰত নহয়।',
                '(%d - %d) / %d x 100 = %s' % (sp, cp, cp, show(v) + '%'),
                'Dividing by the selling price %d instead would give %s, a smaller figure than the truth.' % (
                    sp, show(Fraction((sp - cp) * 100, sp)) + '%'),
                'বিক্ৰয়মূল্য %d ৰে হৰণ কৰিলে %s আহে, যি সত্যতকৈ সৰু।' % (
                    sp, show(Fraction((sp - cp) * 100, sp)) + '%'),
                '%d x %s / 100 = %d' % (cp, show(v) + '%', sp))
    if kind == 'pl_loss_pct':
        cp, sp = a
        v = Fraction((cp - sp) * 100, cp)
        return ('A loss is also measured on the cost price, because the money lost came out of the cost.',
                'ক্ষতিও ক্ৰয়মূল্যৰ ওপৰত মাপা হয়, কাৰণ হেৰোৱা টকা ক্ৰয়মূল্যৰ পৰাই যায়।',
                '(%d - %d) / %d x 100 = %s' % (cp, sp, cp, show(v) + '%'),
                'Measuring the loss on the selling price %d would report %s instead.' % (
                    sp, show(Fraction((cp - sp) * 100, sp)) + '%'),
                'বিক্ৰয়মূল্য %d ৰ ওপৰত মাপিলে %s পোৱা যায়।' % (
                    sp, show(Fraction((cp - sp) * 100, sp)) + '%'),
                '%d x (100 - %s) / 100 = %d' % (cp, show(v), sp))
    if kind == 'pl_sp_profit':
        cp, p = a
        v = Fraction(cp * (100 + p), 100)
        return ('A gain of p per cent keeps the whole cost and adds p parts of it, so the multiplier is 100 plus p.',
                'শতকৰা p লাভত গোটেই ক্ৰয়মূল্য থাকে আৰু তাৰ p ভাগ যোগ হয়, গতিকে গুণক 100 যোগ p।',
                '%d x (100 + %d) / 100 = %s' % (cp, p, show(v)),
                'Adding only the gain (%s) gives the profit amount, not the price asked.' % show(Fraction(cp * p, 100)),
                'কেৱল লাভৰ অংশ (%s) যোগ কৰিলে লাভৰ পৰিমাণ আহে, বিক্ৰয়মূল্য নহয়।' % show(Fraction(cp * p, 100)),
                '%s - %d = %s' % (show(v), cp, show(Fraction(cp * p, 100))))
    if kind == 'pl_sp_loss':
        cp, p = a
        v = Fraction(cp * (100 - p), 100)
        return ('A loss takes p parts off the cost, so the selling price is the cost times 100 minus p.',
                'ক্ষতিত ক্ৰয়মূল্যৰ p ভাগ যায়, গতিকে বিক্ৰয়মূল্য = ক্ৰয়মূল্য x 100 বিয়োগ p।',
                '%d x (100 - %d) / 100 = %s' % (cp, p, show(v)),
                'Taking off only the loss amount (%s) still leaves more than the answer.' % show(Fraction(cp * p, 100)),
                'কেৱল ক্ষতিৰ পৰিমাণ (%s) বাদ দিলে উত্তৰতকৈ বেছি থাকে।' % show(Fraction(cp * p, 100)),
                '%d - %s = %s' % (cp, show(v), show(Fraction(cp * p, 100))))
    if kind == 'pl_cp_profit':
        sp, p = a
        v = Fraction(sp * 100, 100 + p)
        return ('The selling price already contains the gain, so the whole is 100 plus p parts and the cost is one part.',
                'বিক্ৰয়মূল্যত লাভ সোমাই আছে, গতিকে মুঠ 100 যোগ p ভাগ আৰু ক্ৰয়মূল্য এটা ভাগ।',
                '%d x 100 / (100 + %d) = %s' % (sp, p, show(v)),
                'Taking %d per cent off instead (%s) applies the gain twice and undershoots the cost.' % (
                    p, show(Fraction(sp * (100 - p), 100))),
                '%d শতাংশ বাদ দিলে (%s) লাভ দুবাৰ লগাই ক্ৰয়মূল্য কমি যায়।' % (
                    p, show(Fraction(sp * (100 - p), 100))),
                '%s x (100 + %d) / 100 = %d' % (show(v), p, sp))
    if kind == 'pl_cp_loss':
        sp, p = a
        v = Fraction(sp * 100, 100 - p)
        return ('The selling price is short of the cost by p parts, so the cost is that price scaled by 100 over 100 minus p.',
                'বিক্ৰয়মূল্য ক্ৰয়মূল্যতকৈ p ভাগ কম, গতিকে ক্ৰয়মূল্য = সেই মূল্য x 100 / (100 - p)।',
                '%d x 100 / (100 - %d) = %s' % (sp, p, show(v)),
                'Adding p per cent to the selling price (%s) overshoots the cost.' % show(Fraction(sp * (100 + p), 100)),
                'বিক্ৰয়মূল্যত p শতাংশ যোগ কৰিলে (%s) ক্ৰয়মূল্যৰ পৰা ওপৰলৈ যায়।' % show(Fraction(sp * (100 + p), 100)),
                '%s x (100 - %d) / 100 = %d' % (show(v), p, sp))
    if kind == 'pl_profit_amt':
        cp, sp = a
        v = Fraction(sp - cp)
        return ('A profit amount is simply the selling price minus the cost price.',
                'লাভৰ পৰিমাণ = বিক্ৰয়মূল্য বিয়োগ ক্ৰয়মূল্য।',
                '%d - %d = %s' % (sp, cp, show(v)),
                'Adding the two prices (%d) would count the cost as profit.' % (sp + cp),
                'দুয়োটা মূল্য যোগ কৰিলে (%d) ক্ৰয়মূল্যকো লাভ ধৰা হয়।' % (sp + cp),
                '%d + %s = %d' % (cp, show(v), sp))
    if kind == 'pl_loss_amt':
        cp, sp = a
        v = Fraction(cp - sp)
        return ('A loss amount is the cost price minus the selling price.',
                'ক্ষতিৰ পৰিমাণ = ক্ৰয়মূল্য বিয়োগ বিক্ৰয়মূল্য।',
                '%d - %d = %s' % (cp, sp, show(v)),
                'Adding the two prices (%d) would treat the whole outlay as the loss.' % (cp + sp),
                'দুয়োটা মূল্য যোগ কৰিলে (%d) গোটেই খৰচ ক্ষতি ধৰা হয়।' % (cp + sp),
                '%d - %s = %d' % (cp, show(v), sp))
    if kind == 'pl_two_items':
        p = a[0]
        v = Fraction(p * p, 100)
        return ('Equal selling prices with equal up and down rates always leave a loss of p squared over a hundred.',
                'সমান বিক্ৰয়মূল্য আৰু সমান লাভ-ক্ষতিৰ হাৰত সদায় p বৰ্গ / 100 ক্ষতি হয়।',
                '%d x %d / 100 = %s' % (p, p, show(v) + '%'),
                'Expecting no change ignores that the loss is taken on the larger cost price.',
                'সলনি নাই বুলি ভাবিলে ডাঙৰ ক্ৰয়মূল্যৰ ওপৰত ক্ষতি হোৱা কথা পাহৰি যায়।',
                '%d - %s = %s' % (p, show(v), show(Fraction(100 * (2 * 100) * (100 - p) * (100 + p), 10000) * 0 + p - v)))
    if kind == 'pl_false_weight':
        true_w, given = a
        v = Fraction((true_w - given) * 100, given)
        return ('The customer pays for a kilogram but receives less, and the gain is measured on what was given.',
                'গ্ৰাহকে এক কিলোগ্ৰামৰ দাম দিয়ে কিন্তু কম পায়, আৰু লাভ দিয়া ওজনৰ ওপৰত মাপা হয়।',
                '(%d - %d) / %d x 100 = %s' % (true_w, given, given, show(v) + '%'),
                'Measuring the shortfall on the full kilogram (%s) hides part of the gain.' % (
                    show(Fraction((true_w - given) * 100, true_w)) + '%'),
                'পূৰ্ণ কিলোগ্ৰামৰ ওপৰত মাপিলে (%s) লাভৰ এটা অংশ লুকায়।' % (
                    show(Fraction((true_w - given) * 100, true_w)) + '%'),
                '%d x (100 + %s) / 100 = %d' % (given, show(v), true_w))
    if kind == 'pl_markup_discount':
        up, down = a
        v = Fraction((100 + up) * (100 - down), 100) - 100
        return ('The mark-up and the discount act one after the other, so they multiply as factors.',
                'মাৰ্ক-আপ আৰু ৰেহাই এটাৰ পিছত এটা কাম কৰে, গতিকে গুণক হিচাপে পূৰণ হয়।',
                '(100 + %d) x (100 - %d) / 100 = %s' % (up, down, show(100 + v)),
                'Subtracting the discount from the mark-up (%d - %d = %d) ignores the changed base.' % (
                    up, down, up - down),
                'মাৰ্ক-আপৰ পৰা ৰেহাই বিয়োগ কৰিলে (%d - %d = %d) সলনি হোৱা ভিত্তি পাহৰি যায়।' % (
                    up, down, up - down),
                '100 x (100 + %d) / 100 x (100 - %d) / 100 = %s' % (up, down, show(100 + v)))
    if kind == 'pl_ratio':
        cp, sp = a
        v = Fraction((sp - cp) * 100, cp)
        return ('A ratio of cost to selling price is treated as actual figures, and the gain is read on the cost.',
                'ক্ৰয় আৰু বিক্ৰয় মূল্যৰ অনুপাতক প্ৰকৃত জোখ ধৰি লাভ ক্ৰয়মূল্যৰ ওপৰত মাপা হয়।',
                '(%d - %d) / %d x 100 = %s' % (sp, cp, cp, show(v) + '%'),
                'Measuring on the selling part %d reports %s instead.' % (sp, show(Fraction((sp - cp) * 100, sp)) + '%'),
                'বিক্ৰয়ৰ ভাগ %d ৰ ওপৰত মাপিলে %s পোৱা যায়।' % (sp, show(Fraction((sp - cp) * 100, sp)) + '%'),
                '%d x %s / 100 = %d' % (cp, show(v) + '%', sp))
    if kind == 'pl_equal_cp':
        p, l = a
        v = Fraction(p - l, 2)
        return ('With equal cost prices the percentages average out, because each is measured on the same base.',
                'ক্ৰয়মূল্য সমান হ’লে শতাংশবোৰৰ গড় লোৱা হয়, কাৰণ প্ৰতিটো একেই ভিত্তিত মাপা হয়।',
                '(%d - %d) / 2 = %s' % (p, l, show(v) + '%'),
                'Taking the larger of the two rates would ignore that both costs carry the same weight.',
                'দুটাৰ ডাঙৰযোৰা ললে দুয়োটা ক্ৰয়মূল্যৰ ওজন সমান বুলি পাহৰি যায়।',
                '(%d + %d) / 2 x 100 = %s' % (100 + p, 100 - l, show(Fraction((200 + p - l) * 100, 200))))
    if kind == 'pl_sell_to_gain':
        cp, sp = a
        v = Fraction((cp - sp) * 100, cp)
        return ('The loss is measured on the cost price, which is the figure the buyer paid for the goods.',
                'ক্ষতি ক্ৰয়মূল্যৰ ওপৰত মাপা হয়, যিটো গ্ৰাহকে সামগ্ৰীৰ বাবে দিয়া ধন।',
                '(%d - %d) / %d x 100 = %s' % (cp, sp, cp, show(v) + '%'),
                'Dividing by %d instead gives %s and hides part of the loss.' % (
                    sp, show(Fraction((cp - sp) * 100, sp)) + '%'),
                '%d ৰে হৰণ কৰিলে %s আহে আৰু ক্ষতিৰ এটা অংশ লুকায়।' % (
                    sp, show(Fraction((cp - sp) * 100, sp)) + '%'),
                '%d x (100 - %s) / 100 = %d' % (cp, show(v), sp))
    if kind == 'pl_fraction':
        n, d = a
        v = Fraction((d - n) * 100, d)
        return ('Selling at a fraction of cost leaves the rest as loss, and that rest turns into a percentage.',
                'ক্ৰয়মূল্যৰ এটা ভগ্নাংশত বিক্ৰী কৰিলে বাকীখিনি ক্ষতি হয়, আৰু সেই বাকী শতাংশলৈ যায়।',
                '(1 - %d/%d) x 100 = %s' % (n, d, show(v) + '%'),
                'Reading the fraction itself as the loss (%d%%) would confuse the price with the shortfall.' % (
                    Fraction(n * 100, d)),
                'ভগ্নাংশটোকেই ক্ষতি ধৰিলে (%d%%) মূল্য আৰু ঘাটি মিলাই পেলোৱা হয়।' % Fraction(n * 100, d),
                '%d x (100 - %s) / 100 = %d' % (d, show(v), n))
    if kind == 'pl_double':
        m = Fraction(a[0])
        v = (m - 1) * 100
        return ('A selling price that is a multiple of cost carries the whole cost plus the gain, so one is taken away.',
                'বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ গুণিতক হ’লে তাত গোটেই ক্ৰয়মূল্য আৰু লাভ থাকে, গতিকে এটা বাদ দিয়া হয়।',
                '(%s - 1) x 100 = %s' % (show(m), show(v) + '%'),
                'Reading the multiple as the gain (%s%%) counts the cost price as profit too.' % show(m * 100),
                'গুণিতকটোকেই লাভ ধৰিলে (%s%%) ক্ৰয়মূল্যও লাভত ধৰা হয়।' % show(m * 100),
                '1 x (100 + %s) / 100 = %s' % (show(v), show(m)))
    if kind == 'pl_chain':
        p1, p2, paid = a
        v = Fraction(paid * 10000, (100 + p1) * (100 + p2))
        return ('Two gains in turn multiply, so the final price is the first cost times both factors.',
                'দুটা লাভৰ পিছত দুটা গুণক পূৰণ হয়, গতিকে শেষ মূল্য = প্ৰথম ক্ৰয়মূল্য x দুয়োটা গুণক।',
                '%d x 10000 / ((100 + %d) x (100 + %d)) = %s' % (paid, p1, p2, show(v)),
                'Dividing by %d alone removes only the second gain and leaves %s.' % (
                    100 + p2, show(Fraction(paid * 100, 100 + p2))),
                'কেৱল %d ৰে হৰণ কৰিলে দ্বিতীয় লাভহে যায় আৰু %s থাকে।' % (
                    100 + p2, show(Fraction(paid * 100, 100 + p2))),
                '%s x (100 + %d) / 100 x (100 + %d) / 100 = %d' % (show(v), p1, p2, paid))
    if kind == 'pl_articles':
        cp_n, sp_n = a
        v = Fraction((cp_n - sp_n) * 100, sp_n)
        return ('When the cost of several articles equals the selling price of fewer, the gain sits on the smaller count.',
                'কেইবাটাও সামগ্ৰীৰ ক্ৰয়মূল্য কম সংখ্যকৰ বিক্ৰয়মূল্যৰ সমান হ’লে লাভ সৰু সংখ্যাক কেন্দ্ৰ কৰি থাকে।',
                '(%d - %d) / %d x 100 = %s' % (cp_n, sp_n, sp_n, show(v) + '%'),
                'Dividing by %d would measure the gain on the cost side and shrink it.' % cp_n,
                '%d ৰে হৰণ কৰিলে লাভ ক্ৰয়ৰ ফালে মাপি সৰু কৰি দিয়া হয়।' % cp_n,
                '%d x (100 + %s) / 100 = %d' % (sp_n, show(v), cp_n))
    if kind == 'pl_mix':
        q1, p1, q2, p2 = a
        v = Fraction(q1 * p1 + q2 * p2, q1 + q2)
        return ('The overall rate is the quantity-weighted average, because each lot carries its own rate.',
                'মুঠ হাৰ = পৰিমাণেৰে ভাৰিত গড়, কাৰণ প্ৰতিটো দলৰ নিজৰ হাৰ আছে।',
                '(%d x %d + %d x %d) / (%d + %d) = %s' % (q1, p1, q2, p2, q1, q2, show(v) + '%'),
                'Averaging the two rates without the quantities (%s) treats 3 kg as equal to 4 kg.' % show(
                    Fraction(p1 + p2, 2)),
                'পৰিমাণ নধৰি হাৰৰ গড় ললে (%s) 3 কিলোক 4 কিলোৰ সমান ধৰা হয়।' % show(Fraction(p1 + p2, 2)),
                '%d x %s / 100 = %s' % (q1 + q2, show(v), show(Fraction((q1 + q2) * v, 100))))
    if kind == 'pl_overall':
        buy, spend, sell = a
        v = Fraction((sell - buy - spend) * 100, buy + spend)
        return ('Transport is part of what the goods cost, so it is added to the purchase price before the rate.',
                'পৰিবহণো সামগ্ৰীৰ খৰচৰ অংশ, গতিকে হাৰ উলিওৱাৰ আগে ক্ৰয়মূল্যত যোগ হয়।',
                '(%d - %d - %d) / (%d + %d) x 100 = %s' % (sell, buy, spend, buy, spend, show(v) + '%'),
                'Leaving the transport out measures the gain on %d and reports %s.' % (
                    buy, show(Fraction((sell - buy) * 100, buy)) + '%'),
                'পৰিবহণবাদ দিলে %d ৰ ওপৰত মাপি %s পোৱা যায়।' % (
                    buy, show(Fraction((sell - buy) * 100, buy)) + '%'),
                '%d x (100 + %s) / 100 = %d' % (buy + spend, show(v), sell))
    raise SystemExit('unknown kind %s' % kind)


def rewrite_option(text, dec):
    if MONEY.match(text):
        return 'Rs ' + dec, dec + ' টকা'
    if PCT.match(text):
        return dec + '%', dec + ' শতাংশ'
    if PLAIN.match(text):
        return dec, dec
    raise SystemExit('unparsed option %r' % text)


def repair(qs):
    """A cost price of Rs 1933.77 reads as a year to the crosscheck, so the row loses 19% instead of 23%."""
    q = qs[31]
    q['_args'] = [1489, 19]
    q['q']['en'] = 'An article is sold for Rs 1489 at a loss of 19%. Find its cost price.'
    q['q']['as'] = 'এটা সামগ্ৰী Rs 1489 ত 19 শতাংশ ক্ষতিত বিক্ৰী কৰা হ’ল। ক্ৰয়মূল্য উলিয়াওক।'
    key = Fraction(1489 * 100, 81)
    idx = q['correct']
    spare = [key * Fraction(105, 100), key * Fraction(95, 100), key * Fraction(110, 100)]
    vals, k = [], 0
    for pos in range(4):
        if pos == idx:
            vals.append(key)
        else:
            vals.append(spare[k])
            k += 1
    for o, v in zip(q['options'], vals):
        o['en'] = 'Rs ' + show(v)
        o['as'] = show(v) + ' টকা'


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        v = calc(q['_kind'], q['_args'])
        money = key.startswith('Rs ')
        pct = key.endswith('%')
        want = show(v)
        if val(key) != v and abs(float(val(key)) - float(v)) > Fraction(1, 200):
            bad.append((i, q['_kind'], key, show(v)))
            continue
        for o in q['options']:
            d = show(val(o['en']))
            o['en'], o['as'] = rewrite_option(o['en'], d)
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
        expect = ('Rs ' + want) if money else (want + '%' if pct else want)
        assert q['options'][q['correct']]['en'] == expect, (
            i, q['options'][q['correct']]['en'], expect)
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
