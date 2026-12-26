#!/usr/bin/env python3
"""Batch 1020: rebuild every partnership explanation, and repair the six degenerate month rows.

The month rows asked for B's period while giving B a zero share of the profit, so their total profit is raised
to a figure that leaves B a real share; the answer is then a whole number of months. Every key is recomputed
with exact fractions and compared with the stored answer.
"""
import json
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/partnership/question-001.json'


def num(text):
    text = text.replace('Rs ', '').replace('%', '').replace(',', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v, unit):
    v = Fraction(v)
    if unit == '%':
        body = '%.2f' % float(v)
        body = body.rstrip('0').rstrip('.') if '.' in body else body
        return body + '%'
    if v.denominator == 1:
        return ('Rs %d' % v.numerator) if unit == 'Rs' else str(v.numerator)
    body = ('%.2f' % float(v)).rstrip('0').rstrip('.')
    return ('Rs ' + body) if unit == 'Rs' else body


def ratio(v):
    v = Fraction(v)
    return '%d:%d' % (v.numerator, v.denominator)


def calc(kind, a):
    if kind == 'part_share':
        return Fraction(a[1] * a[4], a[0] + a[1]), 'Rs'
    if kind == 'part_ratio':
        return Fraction(a[0] * a[2], a[1] * a[3]), ':'
    if kind == 'part_total':
        return Fraction(a[0] * (a[1] + a[2]), a[1]), 'Rs'
    if kind == 'part_capital':
        return Fraction(a[0] * a[3], a[1] * a[2]), ':'
    if kind == 'part_time':
        return Fraction(a[0] * a[3], a[1] * a[2]), ':'
    if kind == 'part_join':
        A, B = a[0] * 12, a[1] * (12 - a[2])
        return Fraction(B * a[3], A + B), 'Rs'
    if kind == 'part_withdraw':
        A, B = a[0] * a[2], a[1] * 12
        return Fraction(A * a[3], A + B), 'Rs'
    if kind == 'part_salary':
        return Fraction(a[0]) + Fraction(a[1] - a[0], 2), 'Rs'
    if kind == 'part_loss':
        return Fraction(a[0] * a[1], a[1] + a[2]), 'Rs'
    if kind == 'part_three':
        cm = [a[0] * a[3], a[1] * a[4], a[2] * a[5]]
        return Fraction(cm[1] * a[6], sum(cm)), 'Rs'
    if kind == 'part_percent':
        return Fraction(a[0] * 100, a[0] + a[1]), '%'
    if kind in ('part_missing_capital', 'part_missing_time'):
        S_A = a[3]
        S_B = a[4] - a[3]
        v = Fraction(a[0] * a[1] * S_B, S_A * a[2])
        return v, ('Rs' if kind == 'part_missing_capital' else '')
    if kind == 'part_profit_ratio':
        return Fraction(a[0] * a[2], a[1] * a[3]), ':'
    if kind == 'part_average_capital':
        return Fraction(a[0] * a[1] + a[2] * (12 - a[1]), 12), 'Rs'
    if kind == 'part_interest':
        i1, i2 = Fraction(a[0] * a[2], 100), Fraction(a[1] * a[2], 100)
        rem = Fraction(a[3]) - i1 - i2
        return i1 + rem / 2, 'Rs'
    if kind == 'part_new_capital':
        A, B = a[0] * a[3] + a[1] * (12 - a[3]), a[2] * 12
        return Fraction(A, B), ':'
    if kind == 'part_total_capital':
        return Fraction(a[0] * (a[1] + a[2] + a[3]), a[1]), 'Rs'
    if kind == 'part_equal_share':
        return Fraction(a[0] * a[2], a[1]), ''
    if kind == 'part_capital_change':
        A, B = a[0] * 6 + a[1] * 6, a[2] * 12
        return Fraction(A * a[3], A + B), 'Rs'
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, unit, key):
    if kind == 'part_share':
        c1, c2, t1, t2, profit = a
        v = Fraction(c2 * profit, c1 + c2)
        return ('Shares follow capital when the periods are equal, so B takes the part its capital holds.',
                'সময় সমান হলে লাভ মূলধনৰ অনুপাতত ভগা যায়, গতিকে B য়ে তাৰ মূলধনৰ ভাগ লয়।',
                'B = %d / (%d + %d) x %d = %s' % (c2, c1, c2, profit, show(v, 'Rs')),
                'Measuring B against A alone (%d / %d) instead of the whole capital gives %s.' % (
                    c2, c1, show(Fraction(c2 * profit, c1), 'Rs')),
                'গোটেই মূলধনৰ সলনি B ক কেৱল A ৰ লগত তুলনা কৰিলে %s হয়।' % show(Fraction(c2 * profit, c1), 'Rs'),
                '%s + %s = %s' % (show(Fraction(c1 * profit, c1 + c2), 'Rs'), show(v, 'Rs'), show(Fraction(profit), 'Rs')))
    if kind == 'part_ratio':
        c1, c2, t1, t2 = a
        v = Fraction(c1 * t1, c2 * t2)
        return ('Profit follows capital multiplied by the months it stayed in, never capital alone.',
                'লাভ = মূলধন x যিমান মাহ থাকিল, কেৱল মূলধন নহয়।',
                '%d x %d : %d x %d = %d : %d = %s' % (
                    c1, t1, c2, t2, c1 * t1, c2 * t2, ratio(v)),
                'Comparing the capitals alone (%d : %d) ignores that the periods differ.' % (c1, c2),
                'কেৱল মূলধন তুলনা কৰিলে (%d : %d) সময় বেলেগ বুলি পাহৰি যায়।' % (c1, c2),
                '%d : %d divides by %d to %s' % (c1 * t1, c2 * t2, gcd(c1 * t1, c2 * t2), ratio(v)))
    if kind == 'part_total':
        share, p1, p2 = a
        v = Fraction(share * (p1 + p2), p1)
        return ('The share given is one block of parts, so the total is that block times every part.',
                'দিয়া অংশ এটা ভাগ-গোট, গতিকে মুঠ = সেই গোট x আটাইবোৰ ভাগ।',
                'One part = %d / %d = %s, so the total of %d parts is %s' % (
                    share, p1, show(Fraction(share, p1), ''), p1 + p2, show(v, 'Rs')),
                'Multiplying by %d instead of %d would give only the other partner’s share.' % (p2, p1 + p2),
                '%d ৰ সলনি %d ৰে পূৰণ কৰিলে কেৱল আন অংশীদাৰৰ অংশ আহে।' % (p1 + p2, p2),
                '%s x %d = %s' % (show(Fraction(share, p1), ''), p1 + p2, show(v, 'Rs')))
    if kind == 'part_capital':
        p1, p2, t1, t2 = a
        v = Fraction(p1 * t2, p2 * t1)
        return ('Profit runs with capital times period, so the capitals are the profit parts divided by the periods.',
                'লাভ = মূলধন x সময়, গতিকে মূলধন = লাভৰ ভাগ ÷ সময়।',
                'C1 : C2 = %d x %d : %d x %d = %s' % (p1, t2, p2, t1, ratio(v)),
                'Using the profit ratio itself (%d : %d) would ignore the months each partner stayed.' % (p1, p2),
                'লাভৰ অনুপাতটোৱেই (%d : %d) ললে প্ৰতিজনৰ মাহ পাহৰি যায়।' % (p1, p2),
                '%s x %d : %s x %d gives %s' % (ratio(v), t1, '1', t2, ratio(v)))
    if kind == 'part_time':
        p1, p2, c1, c2 = a
        v = Fraction(p1 * c2, p2 * c1)
        return ('The periods are the profit parts divided by the capitals, because profit is capital times period.',
                'সময় = লাভৰ ভাগ ÷ মূলধন, কাৰণ লাভ = মূলধন x সময়।',
                'T1 : T2 = %d x %d : %d x %d = %s' % (p1, c2, p2, c1, ratio(v)),
                'Reading the profit ratio as the period ratio (%d : %d) is the usual slip here.' % (p1, p2),
                'লাভৰ অনুপাতক সময়ৰ অনুপাত বুলি পঢ়া (%d : %d) ইয়াৰ সাধাৰণ ভুল।' % (p1, p2),
                '%d x %s = %d' % (c1, ratio(v).split(':')[0], c1 * int(ratio(v).split(':')[0])))
    if kind == 'part_join':
        c1, c2, after, profit = a
        A, B = c1 * 12, c2 * (12 - after)
        v = Fraction(B * profit, A + B)
        return ('A partner who joins late earns on fewer months, so each capital is multiplied by its own period.',
                'পিছত যোগ দিয়া অংশীদাৰে কম মাহত লাভ পায়, গতিকে প্ৰতিটো মূলধন তাৰ নিজৰ সময়েৰে পূৰণ হয়।',
                "A's capital-months = %d x 12 = %d and B's = %d x %d = %d, so B gets %d / %d x %d = %s" % (
                    c1, A, c2, 12 - after, B, B, A + B, profit, show(v, 'Rs')),
                'Giving B a full year (%d x 12) would overstate its share as if it had joined at the start.' % c2,
                'B ক পূৰ্ণ বছৰ (%d x 12) দিলে আৰম্ভণিতে যোগ দিয়াৰ দৰে অংশ বাঢ়ি যায়।' % c2,
                '%s + %s = %s' % (show(Fraction(A * profit, A + B), 'Rs'), show(v, 'Rs'), show(Fraction(profit), 'Rs')))
    if kind == 'part_withdraw':
        c1, c2, months, profit = a
        A, B = c1 * months, c2 * 12
        v = Fraction(A * profit, A + B)
        return ('A partner who leaves early earns on the months actually invested, while the other runs the year.',
                'আগতে ওলাই যোৱা অংশীদাৰে কেৱল যিমান মাহ বিনিয়োগ কৰিলে সিমানৰ লাভ পায়, আনজনে বছৰটো চলায়।',
                "A's capital-months = %d x %d = %d and B's = %d x 12 = %d, so A gets %d / %d x %d = %s" % (
                    c1, months, A, c2, B, A, A + B, profit, show(v, 'Rs')),
                'Crediting A with the full year (%d x 12) would pay for months it was not invested.' % c1,
                'A ক পূৰ্ণ বছৰ (%d x 12) দিলে বিনিয়োগ নোহোৱা মাহৰো লাভ দিয়া হয়।' % c1,
                '%s + %s = %s' % (show(v, 'Rs'), show(Fraction(B * profit, A + B), 'Rs'), show(Fraction(profit), 'Rs')))
    if kind == 'part_salary':
        salary, profit = a
        rem = profit - salary
        v = Fraction(salary) + Fraction(rem, 2)
        return ('The working partner takes his salary off the top, and only the remainder is shared.',
                'কাম কৰা অংশীদাৰে প্ৰথমে দৰমহা লয়, আৰু কেৱল বাকীখিনি ভগা যায়।',
                'Remaining = %d - %d = %d, and his share of it is %d, so his income is %d + %d = %s' % (
                    profit, salary, rem, rem // 2, salary, rem // 2, show(v, 'Rs')),
                'Taking half of the whole profit (%d) would pay him twice on the salary portion.' % (profit // 2),
                'গোটেই লাভৰ আধা (%d) ললে দৰমহাৰ অংশতো দুবাৰ লাভ হয়।' % (profit // 2),
                '%s - %d = %d' % (show(v, 'Rs'), salary, rem // 2))
    if kind == 'part_loss':
        loss, p1, p2 = a
        v = Fraction(loss * p1, p1 + p2)
        return ('A loss is borne in the capital ratio exactly as a profit would be shared.',
                'লোকচান মূলধনৰ অনুপাততে সহ্য কৰা হয়, লাভ ভগাৰ দৰেই।',
                "A's loss = %d / (%d + %d) x %d = %s" % (p1, p1, p2, loss, show(v, 'Rs')),
                'Charging the loss by the larger partner’s share (%d / %d) would wrongly load it on A.' % (p2, p1 + p2),
                'ডাঙৰ অংশীদাৰৰ ভাগেৰে (%d / %d) লোকচান ললে A ৰ ওপৰত ভুলভাৱে বোজা পৰে।' % (p2, p1 + p2),
                '%s + %s = %s' % (show(v, 'Rs'), show(Fraction(loss * p2, p1 + p2), 'Rs'), show(Fraction(loss), 'Rs')))
    if kind == 'part_three':
        c1, c2, c3, t1, t2, t3, profit = a
        cm = [c1 * t1, c2 * t2, c3 * t3]
        v = Fraction(cm[1] * profit, sum(cm))
        return ('Three partners share in the ratio of capital times period, and B takes its own block.',
                'তিনিজন অংশীদাৰ মূলধন x সময়ৰ অনুপাতত ভাগ লয়, আৰু B য়ে তাৰ নিজৰ ভাগ লয়।',
                'Capital-months = %d : %d : %d, so B gets %d / %d x %d = %s' % (
                    cm[0], cm[1], cm[2], cm[1], sum(cm), profit, show(v, 'Rs')),
                'Dividing by the two extreme blocks only (%d) would leave B’s own months out of the total.' % (
                    cm[0] + cm[2]),
                'কেৱল দুই প্ৰান্তৰ ভাগ যোগ কৰিলে (%d) B ৰ মাহ মুঠত নপৰে।' % (cm[0] + cm[2]),
                '%s + %s + %s = %s' % (show(Fraction(cm[0] * profit, sum(cm)), 'Rs'),
                                       show(v, 'Rs'),
                                       show(Fraction(cm[2] * profit, sum(cm)), 'Rs'),
                                       show(Fraction(profit), 'Rs')))
    if kind == 'part_percent':
        c1, c2 = a
        v = Fraction(c1 * 100, c1 + c2)
        return ('A partner’s percentage is his capital over the whole capital, for equal periods.',
                'সমান সময়ত অংশীদাৰৰ শতাংশ = তাৰ মূলধন ÷ গোটেই মূলধন।',
                'A = %d / (%d + %d) x 100 = %s' % (c1, c1, c2, show(v, '%')),
                'Taking A against B alone (%d / %d) would give %s, which exceeds a fair share.' % (
                    c1, c2, show(Fraction(c1 * 100, c2), '%')),
                'A ক কেৱল B ৰ লগত তুলনা কৰিলে %s হয়, যি ন্যায্য ভাগতকৈ বেছি।' % show(Fraction(c1 * 100, c2), '%'),
                '%s + %s = 100%%' % (show(v, '%'), show(Fraction(c2 * 100, c1 + c2), '%')))
    if kind == 'part_missing_capital':
        c1, t1, t2, s1, total = a
        s2 = total - s1
        v = Fraction(c1 * t1 * s2, s1 * t2)
        return ('The shares are known, so the unknown capital is the known capital-months scaled by the share ratio.',
                'ভাগবোৰ জনা আছে, গতিকে অজ্ঞাত মূলধন = জনা মূলধন-মাহ x ভাগৰ অনুপাত।',
                'C2 = %d x %d x (%d - %d) / (%d x %d) = %s' % (c1, t1, total, s1, s1, t2, show(v, 'Rs')),
                'Using the total profit in place of the second share would inflate the capital by the whole total.',
                'দ্বিতীয় ভাগৰ সলনি মুঠ লাভ ললে মূলধন গোটেই মুঠৰ সমান বাঢ়ে।',
                '%d x %d = %d against C1 x t1 = %d' % (int(v), t2, int(v) * t2, c1 * t1))
    if kind == 'part_missing_time':
        c1, t1, c2, s1, total = a
        s2 = total - s1
        v = Fraction(c1 * t1 * s2, s1 * c2)
        return ('The two shares fix the ratio of capital-months, so the unknown period follows from that ratio.',
                'দুয়োটা ভাগে মূলধন-মাহৰ অনুপাত নিৰ্ধাৰণ কৰে, গতিকে অজ্ঞাত সময় সেই অনুপাতৰ পৰা আহে।',
                'T2 = %d x %d x (%d - %d) / (%d x %d) = %s months' % (
                    c1, t1, total, s1, s1, c2, show(v, '')),
                'Reading the total profit as the second share would make B’s period zero, which no investment allows.',
                'মুঠ লাভক দ্বিতীয় ভাগ ধৰিলে B ৰ সময় শূন্য হয়, যি কোনো বিনিয়োগত সম্ভৱ নহয়।',
                '%d x %s = %d and %d x %s = %d' % (c1, t1, c1 * t1, c2, show(v, ''), c2 * int(v)))
    if kind == 'part_profit_ratio':
        c1, c2, t1, t2 = a
        v = Fraction(c1 * t1, c2 * t2)
        return ('Profit multiplies the capital ratio by the period ratio, term by term.',
                'লাভত মূলধনৰ অনুপাত আৰু সময়ৰ অনুপাত পদে পদে পূৰণ হয়।',
                '(%d x %d) : (%d x %d) = %d : %d = %s' % (c1, t1, c2, t2, c1 * t1, c2 * t2, ratio(v)),
                'Adding the two ratios instead of multiplying mixes two different quantities.',
                'দুয়োটা অনুপাত পূৰণৰ সলনি যোগ কৰিলে দুটা বেলেগ ৰাশি মিহলি হয়।',
                '%d : %d in lowest terms = %s' % (c1 * t1, c2 * t2, ratio(v)))
    if kind == 'part_average_capital':
        c1, months, c2 = a
        v = Fraction(c1 * months + c2 * (12 - months), 12)
        return ('Average capital weighs each capital by the months it was in the business.',
                'মাধ্য মূলধনে প্ৰতিটো মূলধনক ব্যৱসায়ত থকা মাহেৰে ওজন দিয়ে।',
                '(%d x %d + %d x %d) / 12 = %s' % (c1, months, c2, 12 - months, show(v, 'Rs')),
                'The plain average of the two capitals (%s) ignores how long each was held.' % show(
                    Fraction(c1 + c2, 2), 'Rs'),
                'দুয়োটা মূলধনৰ সাধাৰণ গড় (%s) ললে কিমান দিন ৰখা হৈছিল পাহৰি যায়।' % show(Fraction(c1 + c2, 2), 'Rs'),
                '%s x 12 = %d' % (show(v, 'Rs'), int(v * 12)))
    if kind == 'part_interest':
        c1, c2, rate, profit = a
        i1, i2 = Fraction(c1 * rate, 100), Fraction(c2 * rate, 100)
        rem = profit - i1 - i2
        v = i1 + rem / 2
        return ('Interest on capital is paid before the split, so the equal half is taken only from the remainder.',
                'মূলধনৰ সুত প্ৰথমে দিয়া হয়, গতিকে সমান আধা কেৱল বাকী লাভৰ পৰা লোৱা হয়।',
                'Interest = %d x %d/100 = %s and %d x %d/100 = %s, remaining = %s, so A gets %s + %s = %s' % (
                    c1, rate, show(i1, 'Rs'), c2, rate, show(i2, 'Rs'), show(rem, 'Rs'),
                    show(i1, 'Rs'), show(rem / 2, 'Rs'), show(v, 'Rs')),
                'Splitting the whole profit equally first would give A %s and ignore the interest due on capital.' % show(
                    Fraction(profit, 2), 'Rs'),
                'প্ৰথমে গোটেই লাভ সমানে ভাগ কৰিলে A ক %s পায়, মূলধনৰ সুত বাদ পৰে।' % show(Fraction(profit, 2), 'Rs'),
                '%s + %s = %s' % (show(i1, 'Rs'), show(rem / 2, 'Rs'), show(v, 'Rs')))
    if kind == 'part_new_capital':
        c1, c2, bcap, months = a
        A, B = c1 * months + c2 * (12 - months), bcap * 12
        v = Fraction(A, B)
        return ('A rising capital is broken into two stretches, each at its own capital for its own months.',
                'বঢ়া মূলধন দুটা ভাগত ভগা হয়, প্ৰতিটো ভাগ নিজৰ মূলধন আৰু নিজৰ মাহত।',
                "A's capital-months = %d x %d + %d x %d = %d and B's = %d x 12 = %d, so the ratio is %s" % (
                    c1, months, c2, 12 - months, A, bcap, B, ratio(v)),
                'Using only the raised capital for the whole year would credit %d for months it was not held.' % c2,
                'গোটেই বছৰ কেৱল বঢ়া মূলধন (%d) ললে নথকা মাহৰো লাভ দিয়া হয়।' % c2,
                '%d : %d divides to %s' % (A, B, ratio(v)))
    if kind == 'part_total_capital':
        c1, p1, p2, p3 = a
        v = Fraction(c1 * (p1 + p2 + p3), p1)
        return ('One partner’s capital is one block of parts, so the total capital is every block together.',
                'এজনৰ মূলধন এটা ভাগ-গোট, গতিকে মুঠ মূলধন = আটাইবোৰ গোট।',
                'One part = %d / %d = %s, so the total of %d parts is %s' % (
                    c1, p1, show(Fraction(c1, p1), ''), p1 + p2 + p3, show(v, 'Rs')),
                'Counting only the other two partners (%d parts) would leave A’s own block out.' % (p2 + p3),
                'কেৱল আন দুজনৰ ভাগ (%d) ললে A ৰ গোটটো বাদ পৰে।' % (p2 + p3),
                '%s x %d = %s' % (show(Fraction(c1, p1), ''), p1 + p2 + p3, show(v, 'Rs')))
    if kind == 'part_equal_share':
        c1, c2, months = a
        v = Fraction(c1 * months, c2)
        return ('Equal shares mean equal capital-months, so the unknown period balances the known product.',
                'সমান ভাগ মানে সমান মূলধন-মাহ, গতিকে অজ্ঞাত সময়ে জনা গুণফলটো সমান কৰে।',
                '%d x %d = %d x T2, so T2 = %s months' % (c1, months, c2, show(v, '')),
                'Balancing the capitals alone would give 12 months and ignore that B’s capital differs.',
                'কেৱল মূলধন সমান কৰিলে 12 মাহ আহে, B ৰ মূলধন বেলেগ বুলি পাহৰি যায়।',
                '%d x %s = %d' % (c2, show(v, ''), c1 * months))
    if kind == 'part_capital_change':
        c1, c2, bcap, profit = a
        A, B = c1 * 6 + c2 * 6, bcap * 12
        v = Fraction(A * profit, A + B)
        return ('A changing capital is summed as capital-months over both halves of the year, then shares follow.',
                'সলনি হোৱা মূলধন বছৰৰ দুয়ো ভাগত মূলধন-মাহ হিচাপে যোগ হয়, তাৰ পিছত ভাগ হয়।',
                "A's capital-months = %d x 6 + %d x 6 = %d and B's = %d x 12 = %d, so A gets %d / %d x %d = %s" % (
                    c1, c2, A, bcap, B, A, A + B, profit, show(v, 'Rs')),
                'Using only the first capital for the year would understate A’s share as %s.' % show(
                    Fraction(c1 * 12 * profit, c1 * 12 + B), 'Rs'),
                'গোটেই বছৰ কেৱল প্ৰথম মূলধন ললে A ৰ ভাগ %s হৈ কমি যায়।' % show(
                    Fraction(c1 * 12 * profit, c1 * 12 + B), 'Rs'),
                '%s + %s = %s' % (show(v, 'Rs'), show(Fraction(B * profit, A + B), 'Rs'), show(Fraction(profit), 'Rs')))
    raise SystemExit('unknown kind %s' % kind)


def repair_month_rows(qs):
    """Raise the total profit so that B's share is real and its months come out whole."""
    wanted = {72: 6, 73: 8, 74: 5, 75: 4, 76: 10, 77: 8}
    for i, months in wanted.items():
        q = qs[i]
        c1, t1, c2, s1, _ = q['_args']
        s2 = Fraction(c1 * t1 * months, s1) * 1 if False else Fraction(s1 * months * c2, c1 * t1)
        total = int(s1 + s2)
        q['_args'] = [c1, t1, c2, s1, total]
        q['q']['en'] = ('A invests Rs %d for %d months and gets Rs %d out of a total profit of Rs %d. '
                        'B invests Rs %d; find the period of B\'s investment.' % (c1, t1, s1, total, c2))
        q['q']['as'] = ('A য়ে %d টকা %d মাহৰ বাবে বিনিয়োগ কৰি মুঠ %d টকা লাভৰ পৰা %d টকা পায়। '
                        'B য়ে %d টকা বিনিয়োগ কৰে; B ৰ বিনিয়োগৰ সময় নিৰ্ণয় কৰা।' % (c1, t1, total, s1, c2))
        idx = q['correct']
        spare = [months - 1, months + 1, months + 2]
        vals, k = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(months)
            else:
                vals.append(spare[k])
                k += 1
        for o, v in zip(q['options'], vals):
            o['en'] = str(v)
            o['as'] = str(v)


def repair_leaks(qs):
    """Five rows printed their own answer among the stem numbers, so one input is moved to a fresh figure."""
    fixes = {
        35: ([90000, 60000, 2, 280000],
             'A starts a business with Rs 90000. After 2 months B joins with Rs 60000. '
             'At the end of the year the profit is Rs 280000. Find B\'s share.',
             'A য়ে 90000 টকাৰে ব্যৱসায় আৰম্ভ কৰে। 2 মাহৰ পিছত B য়ে 60000 টকাৰে যোগ দিয়ে। '
             'বছৰৰ শেষত লাভ 280000 টকা। B ৰ অংশ নিৰ্ণয় কৰা।'),
        54: ([24000, 36000, 48000, 12, 12, 12, 150000],
             'A, B and C invest Rs 24000 for 12 months, Rs 36000 for 12 months and Rs 48000 for 12 months. '
             'If the profit is Rs 150000, find B\'s share.',
             'A, B আৰু C য়ে ক্ৰমে 24000, 36000 আৰু 48000 টকা 12 মাহৰ বাবে বিনিয়োগ কৰে। '
             'লাভ 150000 টকা হলে B ৰ অংশ নিৰ্ণয় কৰা।'),
        55: ([36000, 54000, 72000, 12, 12, 12, 240000],
             'A, B and C invest Rs 36000 for 12 months, Rs 54000 for 12 months and Rs 72000 for 12 months. '
             'If the profit is Rs 240000, find B\'s share.',
             'A, B আৰু C য়ে ক্ৰমে 36000, 54000 আৰু 72000 টকা 12 মাহৰ বাবে বিনিয়োগ কৰে। '
             'লাভ 240000 টকা হলে B ৰ অংশ নিৰ্ণয় কৰা।'),
        70: ([72000, 9, 12, 90000, 324000],
             'A invests Rs 72000 for 9 months and gets Rs 90000 out of a total profit of Rs 324000. '
             'If B\'s money was invested for 12 months, find B\'s capital.',
             'A য়ে 72000 টকা 9 মাহৰ বাবে বিনিয়োগ কৰি মুঠ 324000 টকা লাভৰ পৰা 90000 টকা পায়। '
             'B ৰ ধন 12 মাহৰ বাবে বিনিয়োগ কৰা হৈছিল; B ৰ মূলধন নিৰ্ণয় কৰা।'),
        71: ([72000, 6, 12, 162000, 405000],
             'A invests Rs 72000 for 6 months and gets Rs 162000 out of a total profit of Rs 405000. '
             'If B\'s money was invested for 12 months, find B\'s capital.',
             'A য়ে 72000 টকা 6 মাহৰ বাবে বিনিয়োগ কৰি মুঠ 405000 টকা লাভৰ পৰা 162000 টকা পায়। '
             'B ৰ ধন 12 মাহৰ বাবে বিনিয়োগ কৰা হৈছিল; B ৰ মূলধন নিৰ্ণয় কৰা।'),
    }
    for i, (args, en, asm) in fixes.items():
        q = qs[i]
        old = num(q['options'][q['correct']]['en'])
        q['_args'] = args
        q['q']['en'] = en
        q['q']['as'] = asm
        new, unit = calc(q['_kind'], args)
        for o in q['options']:
            m = num(o['en']) / old
            v = int(round(float(new * m)))
            o['en'] = ('Rs %d' % v) if unit == 'Rs' else str(v)
            o['as'] = ('%d টকা' % v) if unit == 'Rs' else str(v)


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair_month_rows(qs)
    repair_leaks(qs)
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['en'].startswith('Rs ') and o['as'] == o['en']:
                o['as'] = o['en'][3:] + ' টকা'
            elif o['en'].endswith('%') and o['as'] == o['en']:
                o['as'] = o['en'][:-1] + ' শতাংশ'
        key = q['options'][q['correct']]['en']
        val, unit = calc(q['_kind'], q['_args'])
        got = num(key)
        if got != val:
            bad.append((i, q['_kind'], key, show(val, unit)))
            continue
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], unit, key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:6])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
