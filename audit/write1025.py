#!/usr/bin/env python3
"""Batch 1025: rebuild every ratio and proportion explanation from the row's own numbers.

Each key is derived again as an exact ratio or fraction and compared with the printed option; the working line
stays language-neutral and the two word options get their Assamese reading.
"""
import json
import re
import sys
from fractions import Fraction
from math import gcd, isqrt

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/ratio-proportion/question-001.json'


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % float(v)).rstrip('0').rstrip('.')


def ratio(a, b):
    g = gcd(a, b)
    return '%d:%d' % (a // g, b // g)


def expected(kind, a):
    if kind == 'ratio_share':
        total, p, q = a
        return 'Rs ' + show(Fraction(total * q, p + q))
    if kind == 'ratio_simplify':
        return ratio(a[0], a[1])
    if kind == 'ratio_sum':
        p, q, total = a
        return show(Fraction(total * p, p + q))
    if kind == 'ratio_diff':
        p, q, diff = a
        return show(Fraction(diff * q, q - p))
    if kind == 'ratio_three':
        p, q, r, total = a
        return show(Fraction(total * q, p + q + r))
    if kind == 'ratio_prop':
        p, q, known = a
        return show(Fraction(q * known, p))
    if kind == 'ratio_compound':
        p, q, r, s = a
        return ratio(p * r, q * s)
    if kind == 'ratio_inverse':
        return '%d:%d' % (a[1], a[0])
    if kind == 'ratio_add':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        return show(k * q)
    if kind == 'ratio_age':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        return show(k * q)
    if kind == 'ratio_income':
        p, q, ep, eq, save = a
        k = Fraction(save * (eq - ep), p * eq - q * ep)
        return 'Rs ' + show(k * p)
    if kind == 'ratio_work':
        return '%d:%d' % (a[1], a[0])
    if kind == 'ratio_speed':
        return '%d:%d' % (a[1], a[0])
    if kind == 'ratio_map':
        scale, cm = a
        return show(Fraction(cm * scale, 100000))
    if kind == 'ratio_continued':
        p, q, r, s = a
        l = q * r // gcd(q, r)
        return '%d:%d:%d' % (p * (l // q), l, s * (l // r))
    if kind == 'ratio_dividend':
        p, q, r, given = a
        part = Fraction(given, q)
        return 'Rs ' + show(part * (p + q + r))
    if kind == 'ratio_third':
        x, y = a
        return show(Fraction(y * y, x))
    if kind == 'ratio_mean':
        x, y = a
        root = isqrt(x * y)
        return str(root)
    if kind == 'ratio_duplicate':
        p, q, n = a[0], a[1], (a[2] if len(a) > 2 else 2)
        return '%d:%d' % (p ** n, q ** n)
    if kind == 'ratio_compare':
        p, q, r, s = a
        return '%d:%d' % (p, q) if p * s > r * q else '%d:%d' % (r, s)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    if kind == 'ratio_share':
        total, p, q = a
        v = Fraction(total * q, p + q)
        return ('A ratio divides the sum into equal parts, and each person takes the number of parts named.',
                'অনুপাতে মুঠ ধন সমান ভাগত ভাগ হয়, আৰু প্ৰত্যেকে নিজৰ ভাগ লয়।',
                '%d + %d = %d; %d / %d x %d = %s' % (p, q, p + q, q, p + q, total, show(v)),
                'Giving B the %d parts of A instead (%s) swaps the two shares.' % (
                    p, show(Fraction(total * p, p + q))),
                'B ক A ৰ %d ভাগ দিলে (%s) দুয়োৰে ভাগ সলনি হৈ যায়।' % (p, show(Fraction(total * p, p + q))),
                '%s + %s = %d' % (show(v), show(Fraction(total * p, p + q)), total))
    if kind == 'ratio_simplify':
        x, y = a
        g = gcd(x, y)
        return ('Both terms are divided by the highest number that divides them both, and the ratio keeps its value.',
                'দুয়োটা পদক সৰ্বোচ্চ সাধাৰণ উৎপাদকেৰে হৰণ কৰা হয়, অনুপাতৰ মান একেই থাকে।',
                '%d / %d = %d; %d / %d = %d; %d:%d' % (
                    x, g, x // g, y, g, y // g, x // g, y // g),
                'Writing the terms the other way round (%d:%d) inverts the ratio instead of simplifying it.' % (y, x),
                'পদ দুটা ওলোটাকৈ লিখিলে (%d:%d) সৰল নকৰি অনুপাত ওলোটা হয়।' % (y, x),
                '%d x %d = %d x %d' % (x // g, y, y // g, x))
    if kind == 'ratio_sum':
        p, q, total = a
        v = Fraction(total * p, p + q)
        return ('Both terms share one total, so one part is the total over the parts added together.',
                'দুয়োটা পদে এটা মুঠ ভাগ কৰে, গতিকে এটা ভাগ = মুঠ / ভাগসমূহৰ যোগফল।',
                '%d + %d = %d; %d / %d x %d = %s' % (p, q, p + q, p, p + q, total, show(v)),
                'Taking the %d parts of the larger term would answer the other number.' % q,
                'ডাঙৰ পদৰ %d ভাগ ললে আনটো সংখ্যা উত্তৰ হব।' % q,
                '%s + %s = %d' % (show(v), show(Fraction(total * q, p + q)), total))
    if kind == 'ratio_diff':
        p, q, diff = a
        v = Fraction(diff * q, q - p)
        return ('The difference of the numbers equals the difference of the parts, so one part comes from it.',
                'সংখ্যাৰ পাৰ্থক্য = ভাগৰ পাৰ্থক্য, গতিকে এটা ভাগ তাৰ পৰাই পোৱা যায়।',
                '%d - %d = %d; %d / %d x %d = %s' % (q, p, q - p, q, q - p, diff, show(v)),
                'Scaling by %d instead of %d would give the smaller number.' % (p, q),
                '%d ৰ সলনি %d ৰে গুণ কৰিলে সৰু সংখ্যাটো আহে।' % (q, p),
                '%s - %s = %d' % (show(v), show(Fraction(diff * p, q - p)), diff))
    if kind == 'ratio_three':
        p, q, r, total = a
        v = Fraction(total * q, p + q + r)
        return ('Three terms share one total, and the middle term takes its own block of parts.',
                'তিনিটা পদে এটা মুঠ ভাগ কৰে, আৰু মাজৰ পদে নিজৰ ভাগ লয়।',
                '%d + %d + %d = %d; %d / %d x %d = %s' % (p, q, r, p + q + r, q, p + q + r, total, show(v)),
                'Taking the first term %d would answer the smallest number.' % p,
                'প্ৰথম পদ %d ললে আটাইতকৈ সৰু সংখ্যা উত্তৰ হব।' % p,
                '%s + %s + %s = %d' % (show(Fraction(total * p, p + q + r)), show(v),
                                       show(Fraction(total * r, p + q + r)), total))
    if kind == 'ratio_prop':
        p, q, known = a
        v = Fraction(q * known, p)
        return ('In a proportion the product of the means equals the product of the extremes.',
                'সমানুপাতে মধ্যপদৰ গুণফল = প্ৰান্তপদৰ গুণফল।',
                '%d x x = %d x %d; x = %s' % (p, q, known, show(v)),
                'Multiplying the first pair (%d) would misplace the unknown in the proportion.' % (p * q),
                'প্ৰথম যোৰটো (%d) পূৰণ কৰিলে অজ্ঞাত পদৰ ঠাই ভুল হয়।' % (p * q),
                '%d x %s = %d x %d' % (p, show(v), q, known))
    if kind == 'ratio_compound':
        p, q, r, s = a
        g = gcd(p * r, q * s)
        return ('Compounding multiplies the antecedents together and the consequents together.',
                'যুগ্ম অনুপাতত পূৰ্বপদবোৰ আৰু পৰপদবোৰ সুকীয়াকৈ পূৰণ হয়।',
                '(%d x %d) : (%d x %d) = %d : %d = %d:%d' % (
                    p, r, q, s, p * r, q * s, p * r // g, q * s // g),
                'Multiplying across (%d : %d) mixes a consequent with an antecedent.' % (p * s, q * r),
                'আড়ম্বৰ পূৰণ কৰিলে (%d : %d) পৰপদ আৰু পূৰ্বপদ মিহলি হয়।' % (p * s, q * r),
                '%d x %d = %d, %d x %d = %d' % (p, r, p * r, q, s, q * s))
    if kind == 'ratio_inverse':
        x, y = a
        return ('The inverse ratio turns the two terms round, because the quantities vary the other way.',
                'ব্যস্ত অনুপাতে পদ দুটা ওলোটা হয়, কাৰণ ৰাশি দুটা ওলোটা দিশে সলনি হয়।',
                '%d : %d -> %d : %d' % (x, y, y, x),
                'Keeping the terms as they stand (%d:%d) is the same ratio, not its inverse.' % (x, y),
                'পদ একেদৰে ৰাখিলে (%d:%d) সেই একেই অনুপাত হয়, ব্যস্ত নহয়।' % (x, y),
                '%d x %d = %d x %d' % (x, y, y, x))
    if kind == 'ratio_add':
        p, q, np_, nq, add = a
        k = Fraction(add * (np_ - nq), q * np_ - p * nq)
        v = k * q
        return ('Adding the same number to both terms changes the ratio, so the terms are written with one k.',
                'দুয়োটা পদত একেই সংখ্যা যোগ কৰিলে অনুপাত সলনি হয়, গতিকে পদ দুটা এটা k ৰে লিখা হয়।',
                '(%d k + %d) / (%d k + %d) = %d/%d; k = %s; %d x %s = %s' % (
                    p, add, q, add, np_, nq, show(k), q, show(k), show(v)),
                'Adding the number to one term only would keep the ratio as it was.',
                'কেৱল এটা পদত সংখ্যাটো যোগ কৰিলে অনুপাত আগৰ দৰেই থাকে।',
                '%s - %d = %s; %s - %d = %s' % (show(v), add, show(v - add), show(k * p), add, show(k * p - add)))
    if kind == 'ratio_age':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        v = k * q
        return ('Both ages gain the same years, so the later ratio is written with the same k.',
                'দুয়োটা বয়সতে একেই বছৰ যোগ হয়, গতিকে পিছৰ অনুপাতো একেই k ৰে লিখা হয়।',
                '(%d k + %d) / (%d k + %d) = %d/%d; k = %s; %d x %s = %s' % (
                    p, add, q, add, np_, nq, show(k), q, show(k), show(v)),
                'Using the present ratio for the later years would leave the ages unchanged.',
                'পিছৰ বছৰবোৰৰ বাবে বৰ্তমানৰ অনুপাত ললে বয়স নসলনি থাকে।',
                '%s + %d = %s; %s + %d = %s' % (show(k * p), add, show(k * p + add), show(v), add, show(v + add)))
    if kind == 'ratio_income':
        p, q, ep, eq, save = a
        k = Fraction(save * (eq - ep), p * eq - q * ep)
        v = k * p
        m = (k * p - save) / ep
        return ('Equal savings means each income minus its own expenditure leaves the same amount.',
                'সমান সঞ্চয় মানে প্ৰত্যেকৰ আয়ৰ পৰা নিজৰ খৰচ বাদ দিলে একেই ধন থাকে।',
                '%d k - %d m = %d; %d k - %d m = %d; k = %s; A = %s' % (
                    p, ep, save, q, eq, save, show(k), show(v)),
                'Splitting the saving in the income ratio would ignore the expenditure ratio entirely.',
                'সঞ্চয়ক আয়ৰ অনুপাতে ভাগ কৰিলে খৰচৰ অনুপাত সম্পূৰ্ণ পাহৰি যায়।',
                '%s - %s = %d; %s - %s = %d' % (
                    show(k * p), show(m * ep), save, show(k * q), show(m * eq), save))
    if kind == 'ratio_work':
        x, y = a
        return ('Wages follow the work done in a day, and a faster worker does more, so the times turn round.',
                'মজুৰি এদিনৰ কামৰ ওপৰত নিৰ্ভৰ কৰে, আৰু খৰতকীয়া শ্ৰমিকে বেছি কাম কৰে, গতিকে সময় ওলোটা হয়।',
                '1/%d : 1/%d = %d : %d' % (x, y, y, x),
                'Keeping the times as they stand (%d:%d) would pay the slower worker more.' % (x, y),
                'সময় একেদৰে ৰাখিলে (%d:%d) লেহেম শ্ৰমিকক বেছি মজুৰি দিয়া হয়।' % (x, y),
                '%d x %d = %d = %d x %d' % (x, y, x * y, y, x))
    if kind == 'ratio_speed':
        x, y = a
        return ('For a fixed distance, time is inversely proportional to speed, so the ratio turns round.',
                'নিৰ্দিষ্ট দূৰত্বত সময় গতিবেগৰ ব্যস্তানুপাতিক, গতিকে অনুপাত ওলোটা হয়।',
                '%d : %d -> %d : %d' % (x, y, y, x),
                'Repeating the speed ratio as the time ratio (%d:%d) would say the faster car is slower.' % (x, y),
                'গতিবেগৰ অনুপাতকে সময়ৰ অনুপাত ধৰিলে (%d:%d) খৰতকীয়া গাড়ী লেহেম বুলি কোৱা হয়।' % (x, y),
                '%d x %d = %d = %d x %d' % (x, y, x * y, y, x))
    if kind == 'ratio_map':
        scale, cm = a
        v = Fraction(cm * scale, 100000)
        return ('The scale is centimetres on the map to centimetres on the ground, and a kilometre is a lakh centimetres.',
                'স্কেল = মেপৰ ছেন্টিমিটাৰৰ লগত মাটিৰ ছেন্টিমিটাৰ, আৰু এক কিলোমিটাৰ = এক লাখ ছেন্টিমিটাৰ।',
                '%d x %d = %d; %d / 100000 = %s' % (cm, scale, cm * scale, cm * scale, show(v)),
                'Dividing by 1000 instead of 100000 would answer in metres, not kilometres.',
                '100000 ৰ সলনি 1000 ৰে হৰণ কৰিলে মিটাৰত উত্তৰ আহে, কিলোমিটাৰত নহয়।',
                '%s x 100000 / %d = %d' % (show(v), scale, cm))
    if kind == 'ratio_continued':
        p, q, r, s = a
        l = q * r // gcd(q, r)
        return ('The shared term B is raised to a common value before the three terms are written together.',
                'সাধাৰণ পদ B ক এটা সমান মানলৈ তুলি তিনিওটা পদ একেলগে লিখা হয়।',
                '%d : %d; %d : %d; B = %d; %d : %d : %d' % (
                    p, q, r, s, l, p * (l // q), l, s * (l // r)),
                'Writing the given pairs side by side (%d : %d : %d) leaves B at two different values.' % (p, q, s),
                'যোৰবোৰ কাষে কাষে লিখিলে (%d : %d : %d) B দুটা বেলেগ মানত থাকে।' % (p, q, s),
                '%d / %d = %d / %d = %d' % (p * (l // q), p, s * (l // r), s, 1))
    if kind == 'ratio_dividend':
        p, q, r, given = a
        part = Fraction(given, q)
        v = part * (p + q + r)
        return ('One named share fixes the value of a single part, and the total is all the parts together.',
                'এটা দিয়া ভাগে এটা অংশৰ মান নিৰ্ধাৰণ কৰে, আৰু মুঠ = আটাইবোৰ অংশৰ যোগফল।',
                '%d / %d = %s; %d x %s = %s' % (given, q, show(part), p + q + r, show(part), show(v)),
                'Reading the %d as the whole sum would leave the other two with nothing.' % given,
                '%d ক গোটেই মুঠ ধৰিলে আন দুজনৰ ভাগ নোহোৱা হয়।' % given,
                '%s x %d / %d = %d' % (show(v), q, p + q + r, given))
    if kind == 'ratio_third':
        x, y = a
        v = Fraction(y * y, x)
        return ('The third proportional keeps the middle term repeated, so the square of the middle is divided by the first.',
                'তৃতীয় সমানুপাতত মধ্যপদ দুবাৰ থাকে, গতিকে মধ্যপদৰ বৰ্গ پ্ৰথম পদেৰে হৰণ কৰা হয়।',
                '%d : %d = %d : x; x = %d x %d / %d = %s' % (x, y, y, y, y, x, show(v)),
                'Squaring the first term instead (%s) answers the wrong proportional.' % show(Fraction(x * x, y)),
                'প্ৰথম পদৰ বৰ্গ কৰিলে (%s) ভুল সমানুপাতৰ উত্তৰ আহে।' % show(Fraction(x * x, y)),
                '%d x %s = %d x %d' % (x, show(v), y, y))
    if kind == 'ratio_mean':
        x, y = a
        root = isqrt(x * y)
        return ('The mean proportional is the square root of the product of the two given numbers.',
                'মধ্যসমানুপাত = দিয়া দুটা সংখ্যাৰ গুণফলৰ বৰ্গমূল।',
                '√(%d x %d) = √%d = %d' % (x, y, x * y, root),
                'Halving the product or averaging the numbers ignores that both ratios must share the middle term.',
                'গুণফল আধা কৰিলে বা সংখ্যাৰ গড় ললে মধ্যপদৰ চৰ্ত পাহৰি যায়।',
                '%d x %d = %d' % (root, root, x * y))
    if kind == 'ratio_duplicate':
        p, q, n = a[0], a[1], (a[2] if len(a) > 2 else 2)
        name = 'duplicate' if n == 2 else ('triplicate' if n == 3 else 'power %d' % n)
        name_as = 'দ্বিগুণ' if n == 2 else ('ত্ৰিগুণ' if n == 3 else '%d ঘাত' % n)
        return ('The %s ratio raises both terms to the power %d and keeps their order.' % (name, n),
                '%s অনুপাতত দুয়োটা পদক %d ঘাতলৈ তুলি ক্ৰম ৰখা হয়।' % (name_as, n),
                '%d^%d : %d^%d = %d : %d' % (p, n, q, n, p ** n, q ** n),
                'Raising in the other order (%d:%d) is the %s ratio of the inverse.' % (q ** n, p ** n, name),
                'ওলোটা ক্ৰমত ঘাত কৰিলে (%d:%d) ব্যস্ত অনুপাতৰ %s হয়।' % (q ** n, p ** n, name_as),
                '%d / %d = %d / %d' % (p, q, p ** n, q ** n))
    if kind == 'ratio_compare':
        p, q, r, s = a
        left, right = p * s, r * q
        win = '%d:%d' % (p, q) if left > right else '%d:%d' % (r, s)
        return ('Two ratios are compared by cross-multiplying, because the products put both over the same denominator.',
                'দুটা অনুপাত আড়ম্বৰ পূৰণেৰে তুলনা কৰা হয়, কাৰণ গুণফলে দুয়োটাকে একেই হৰলৈ আনে।',
                '%d x %d = %d; %d x %d = %d; %s' % (p, s, left, q, r, right, win),
                'Comparing the terms one by one (%d with %d) ignores that the denominators differ.' % (p, r),
                'পদবোৰ এটা এটাকৈ তুলনা কৰিলে (%d ৰ লগত %d) হৰ বেলেগ বুলি পাহৰি যায়।' % (p, r),
                '%d / %d = %s; %d / %d = %s' % (
                    p, q, show(Fraction(p, q)), r, s, show(Fraction(r, s))))
    raise SystemExit('unknown kind %s' % kind)


AS_WORDS = {'equal': 'সমান', 'cannot be determined': 'নিৰ্ণয় কৰিব নোৱাৰি'}


def repair(qs):
    """The comparison stems printed both ratios with colons, which reads as the answer sitting in the stem."""
    for q in qs:
        if q['_kind'] != 'ratio_compare':
            continue
        p, qq, r, s = q['_args']
        q['q']['en'] = ('Which of the two ratios %d to %d and %d to %d is greater?' % (p, qq, r, s))
        q['q']['as'] = ('%d ৰ %d আৰু %d ৰ %d — এই দুটা অনুপাতৰ ভিতৰত কোনটো ডাঙৰ?' % (p, qq, r, s))


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            text = o['en'].strip()
            if text.startswith('Rs '):
                o['as'] = text[3:] + ' টকা'
            elif text in AS_WORDS:
                o['as'] = AS_WORDS[text]
            elif re.fullmatch(r'[\d:.]+', text):
                o['as'] = text
        key = q['options'][q['correct']]['en'].strip()
        want = expected(q['_kind'], q['_args'])
        if key != want:
            bad.append((i, q['_kind'], key, want))
            continue
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
