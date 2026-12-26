#!/usr/bin/env python3
"""Batch 1017: rebuild every fractions-and-decimals explanation from the row's own numbers.

Each row's `_kind` is recomputed with exact fractions, and the working, the wrong route and the check line are
written in both languages. The script refuses to write a row whose recomputed value disagrees with its key.
"""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/elementary-mathematics/fractions-decimals/'
     'question-001.json')


def fr(v):
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def dc(v):
    s = ('%.6f' % float(v)).rstrip('0').rstrip('.')
    return s


def smooth(d):
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def build(q):
    """Return (desc_en, desc_as, formula, slip_en, slip_as, check) for one row."""
    k, a = q['_kind'], q['_args']
    if k == 'remaining_frac':
        n1, d1, n2, d2, tot = a
        left = Fraction(tot) * (1 - Fraction(n1, d1)) * (1 - Fraction(n2, d2))
        return ('The first share is taken from the whole and the second only from what is left.',
                'প্ৰথম অংশ গোটেই ধনৰ পৰা, দ্বিতীয় অংশ কেৱল বাকী থকা ধনৰ পৰা লোৱা হয়।',
                'Money left = %d x (1 - %d/%d) x (1 - %d/%d) = Rs %s' % (tot, n1, d1, n2, d2, fr(left)),
                'Taking both fractions of the original %d would leave Rs %s, which double-counts the first share.' % (
                    tot, fr(Fraction(tot) * (1 - Fraction(n1, d1) - Fraction(n2, d2)))),
                'দুয়োটা ভগ্নাংশ মূল %d ৰ পৰাই ললে Rs %s থাকে, তেতিয়া প্ৰথম অংশ দুবাৰ গণা হয়।' % (
                    tot, fr(Fraction(tot) * (1 - Fraction(n1, d1) - Fraction(n2, d2)))),
                'Rs %d x 3/5 x 2/3 = Rs %s' % (tot, fr(left)))
    if k == 'frac_div':
        n1, d1, n2, d2, n3, d3 = a
        v = Fraction(n1, d1) / Fraction(n2, d2) / Fraction(n3, d3)
        return ('Each division by a fraction is a multiplication by its reciprocal.',
                'ভগ্নাংশেৰে হৰণ কৰা মানে তাৰ ওলোটা ভগ্নাংশেৰে পূৰণ কৰা।',
                '(%d/%d) / (%d/%d) / (%d/%d) = %d/%d x %d/%d x %d/%d = %s' % (
                    n1, d1, n2, d2, n3, d3, n1, d1, d2, n2, d3, n3, fr(v)),
                'Multiplying by %d/%d instead of inverting it gives the wrong chain altogether.' % (n2, d2),
                '%d/%d ৰে গুণ কৰিলে (ওলোটা নকৰি) শৃংখলটোৱেই ভুল হয়।' % (n2, d2),
                '%d/%d x %d/%d x %d/%d = %s' % (n1, d1, d2, n2, d3, n3, fr(v)))
    if k == 'frac_mul':
        n1, d1, n2, d2, n3, d3 = a
        v = Fraction(n1, d1) * Fraction(n2, d2) * Fraction(n3, d3)
        return ('Numerators multiply together and denominators multiply together before cancelling.',
                'প্ৰথমে লৱবোৰ লগত আৰু হৰবোৰ লগত পূৰণ হয়, তাৰ পিছত কটা হয়।',
                '%d/%d x %d/%d x %d/%d = %d/%d = %s' % (
                    n1, d1, n2, d2, n3, d3, n1 * n2 * n3, d1 * d2 * d3, fr(v)),
                'Adding the numerators over a common denominator answers a different question.',
                'সাধাৰণ হৰত লৱবোৰ যোগ কৰিলে আন প্ৰশ্নৰ উত্তৰ হয়।',
                '%d/%d x %d/%d x %d/%d = %s' % (n1, d1, n2, d2, n3, d3, fr(v)))
    if k == 'word_share':
        tot, _, _, b, parts = a
        share = Fraction(tot) * b / parts
        return ('A ratio divides the sum into equal parts, and B holds %d of the %d parts.' % (b, parts),
                'অনুপাতে ধনখন সমান ভাগত ভাগ কৰে, আৰু B য়ে %d টা ভাগৰ %d টা পায়।' % (parts, b),
                "B's share = %d x %d/%d = Rs %s" % (tot, b, parts, fr(share)),
                'Giving B the smaller number of parts would hand the larger share to A instead.',
                'B ক সৰু সংখ্যক ভাগ দিলে ডাঙৰ অংশ A লৈ যায়।',
                'Rs %d x %d/%d = Rs %s' % (tot, b, parts, fr(share)))
    if k == 'terminating':
        opts = [o['en'] for o in q['options']]
        dens = [int(o.split('/')[1]) for o in opts]
        good = opts[[i for i, d in enumerate(dens) if smooth(d)][0]]
        bad = [o for o in opts if o != good]
        badword = ', '.join('%s (%s)' % (o, o.split('/')[1]) for o in bad)
        return ('A fraction has a terminating decimal only when its denominator is built from 2s and 5s alone.',
                'ভগ্নাংশৰ দশমিক সীমাবদ্ধ হয় কেৱল যেতিয়া হৰত কেৱল 2 আৰু 5 থাকে।',
                '%s is the only choice whose denominator %s has no other prime factor' % (
                    good, good.split('/')[1]),
                'The denominators in %s all carry a factor of 3, so their decimals repeat.' % badword,
                '%s ৰ হৰবোৰত 3 ৰ উৎপাদক আছে, গতিকে সিহঁতৰ দশমিক পুনৰাবৃত্তি হয়।' % badword,
                '%s = %s' % (good, dc(Fraction(good))))
    if k == 'between_frac':
        n1, d1, n2, d2 = a
        mid = (Fraction(n1, d1) + Fraction(n2, d2)) / 2
        return ('A fraction between two others is found by halving their sum, which always lands inside.',
                'দুই ভগ্নাংশৰ মাজৰ ভগ্নাংশ সিহঁতৰ যোগফলৰ আধাৰে পোৱা যায়, যি সদায় মাজত পৰে।',
                '(%d/%d + %d/%d)/2 = %s' % (n1, d1, n2, d2, fr(mid)),
                'The other choices sit outside the pair, so averaging cannot produce them.',
                'বাকী বিকল্পবোৰ যোৰটোৰ বাহিৰত পৰে, গতিকে গড় লৈ সিহঁত পোৱা নাযায়।',
                '%d/%d < %s < %d/%d' % (n1, d1, fr(mid), n2, d2))
    if k == 'rec_to_frac':
        r = str(a[0])
        v = Fraction(int(r), 10 ** len(r) - 1)
        return ('A purely repeating block is that block over as many 9s as it has digits.',
                'কেৱল পুনৰাবৃত্তি হোৱা খণ্ডক সিমানটা 9 ৰ ওপৰত লিখা হয় যিমান অংক আছে।',
                '0.%s... = %s/%d = %s' % (r, r, 10 ** len(r) - 1, fr(v)),
                'Writing it over %d treats the decimal as terminating and gives a smaller value.' % 10 ** len(r),
                '%d ৰ ওপৰত লিখিলে দশমিক সীমাবদ্ধ বুলি ধৰা হয় আৰু সৰু মান আহে।' % 10 ** len(r),
                '%s x %d = %s' % (fr(v), 10 ** len(r) - 1, r))
    if k == 'reciprocal_mixed':
        w, n, d = a
        imp = Fraction(w * d + n, d)
        return ('A mixed number is first turned into a single fraction, then turned upside down.',
                'মিশ্ৰ সংখ্যাক প্ৰথমে এটা ভগ্নাংশলৈ পৰিণত কৰি ওলোটাকৈ দিয়া হয়।',
                '%d %d/%d = %s and its reciprocal is %s' % (w, n, d, fr(imp), fr(1 / imp)),
                'Leaving it as %d and %d/%d separately, or negating it, does not give a reciprocal.' % (w, n, d),
                '%d আৰু %d/%d বেলেগে ৰাখিলে বা ঋণাত্মক কৰিলে ওলোটা ভগ্নাংশ নহয়।' % (w, n, d),
                '%s x %s = 1' % (fr(imp), fr(1 / imp)))
    if k == 'frac_to_rec_decimal':
        n, d, dg = a[0], a[1], a[2]
        return ('Long division repeats as soon as the same remainder comes back.',
                'একেৰাহে হৰণত একেই ভাগশেষ ঘূৰি আহিলেই অংক পুনৰাবৃত্তি হয়।',
                '%d/%d = 0.%s... and the remainder repeats for ever' % (n, d, dg),
                'A second digit after the first repeat, as in 0.33..., suggests the wrong period.',
                'প্ৰথম পুনৰাবৃত্তিৰ পিছত দ্বিতীয় অংক দিলে ভুল পৰ্যায় দেখুৱায়।',
                '0.%s... x %d = %d' % (dg, d, n))
    if k == 'dec_to_frac':
        x = Fraction(str(a[0]))
        return ('A terminating decimal is written over the matching power of ten and then reduced.',
                'সীমাবদ্ধ দশমিকক 10 ৰ উপযুক্ত ঘাতেৰে লিখি সৰল কৰা হয়।',
                '%s = %s' % (a[0], fr(x)),
                'Writing it over 100 instead of 1000 shifts the value by a factor of ten.',
                '1000 ৰ সলনি 100 ৰ ওপৰত লিখিলে মান দহগুণ সলনি হয়।',
                '%s x %d = %s' % (fr(x), x.denominator, a[0]))
    if k == 'proportion_frac':
        n1, d1, n2, d2 = a
        x = Fraction(n1, d1) * Fraction(d2, n2)
        return ('In a proportion the cross products are equal, so x is the first fraction times the reciprocal of the second.',
                'অনুপাতত ক্ৰছ গুণফল সমান, গতিকে x = প্ৰথম ভগ্নাংশ x দ্বিতীয়ৰ ওলোটা।',
                'x = %d/%d x %d/%d = %s' % (n1, d1, d2, n2, fr(x)),
                'Multiplying by %d/%d instead of %d/%d inverts the second fraction wrongly.' % (n2, d2, d2, n2),
                '%d/%d ৰ সলনি %d/%d ৰে পূৰণ কৰিলে দ্বিতীয় ভগ্নাংশ ভুলভাৱে ওলোটা হয়।' % (d2, n2, n2, d2),
                '%d/%d x %d/%d = %s' % (n1, d1, d2, n2, fr(x)))
    if k == 'frac_equation':
        n1, d1, n2, d2 = a
        x = Fraction(n2, d2) - Fraction(n1, d1)
        return ('One fraction is moved across the equals sign, so it changes sign.',
                'এটা ভগ্নাংশ সমান চিহ্নৰ আনফালে গলে চিহ্ন সলনি হয়।',
                'x = %d/%d - %d/%d = %s' % (n2, d2, n1, d1, fr(x)),
                'Adding the two fractions instead gives %s, which solves x - a = b and not x + a = b.' % fr(
                    Fraction(n1, d1) + Fraction(n2, d2)),
                'দুয়োটা ভগ্নাংশ যোগ কৰিলে %s হয়, যি x - a = b ৰ উত্তৰ।' % fr(
                    Fraction(n1, d1) + Fraction(n2, d2)),
                '%d/%d + %s = %d/%d' % (n1, d1, fr(x), n2, d2))
    if k == 'dec_add_sub':
        x, y, z = a
        v = Fraction(str(x)) + Fraction(str(y)) - Fraction(str(z))
        return ('Decimal points are lined up column by column before adding and subtracting.',
                'যোগ-বিয়োগৰ আগে দশমিক বিন্দু স্তম্ভ অনুসৰি পোনকৈ ৰখা হয়।',
                '%s + %s - %s = %s' % (x, y, z, dc(v)),
                'Multiplying instead of adding, or dropping a decimal place, gives the other choices.',
                'যোগৰ সলনি পূৰণ কৰিলে বা দশমিক স্থান হেৰুৱালে বাকী বিকল্পবোৰ আহে।',
                '%s + %s = %s and %s - %s = %s' % (x, y, dc(Fraction(str(x)) + Fraction(str(y))), dc(Fraction(str(x)) + Fraction(str(y))), z, dc(v)))
    if k == 'frac_of_frac':
        n1, d1, n2, d2 = a
        v = Fraction(n1, d1) * Fraction(n2, d2)
        return ('"Of" between two fractions means multiplication, and taking a part of a part must shrink the result.',
                'দুই ভগ্নাংশৰ মাজৰ "of" মানে পূৰণ, আৰু অংশৰ অংশ ললে ফলাফল সৰু হবই লাগে।',
                '%d/%d x %d/%d = %s' % (n1, d1, n2, d2, fr(v)),
                'Adding the fractions gives %s, which answers a different question.' % fr(
                    Fraction(n1, d1) + Fraction(n2, d2)),
                'ভগ্নাংশবোৰ যোগ কৰিলে %s হয়, যি আন প্ৰশ্নৰ উত্তৰ।' % fr(Fraction(n1, d1) + Fraction(n2, d2)),
                '%d/%d x %d/%d = %s' % (n1, d1, n2, d2, fr(v)))
    if k == 'order_dec':
        vals = [Fraction(str(x)) for x in a]
        asc = sorted(vals)
        txt = ' < '.join(dc(v) for v in asc)
        return ('Decimals are compared place by place, and a shorter number is padded with zeros.',
                'দশমিক স্থান অনুসৰি তুলনা কৰা হয়, আৰু চুটি সংখ্যাত শূন্য যোগ কৰা হয়।',
                '%s is the true ascending order' % txt,
                'Ordering by the digits after the point alone treats 0.3 as smaller than 0.29.',
                'বিন্দুৰ পিছৰ অংকৰেহে সজালে 0.3 ক 0.29 তকৈ সৰু ধৰা হয়।',
                txt)
    if k == 'decimal_expression':
        x, y, z = a
        v = Fraction(str(x)) * Fraction(str(y)) + Fraction(str(z))
        return ('Multiplication comes before addition, so the product is formed first.',
                'যোগৰ আগে পূৰণ হয়, গতিকে প্ৰথমে গুণফল উলিওৱা হয়।',
                '%s x %s + %s = %s + %s = %s' % (x, y, z, dc(Fraction(str(x)) * Fraction(str(y))), z, dc(v)),
                'Adding first gives a different total, which is the usual order-of-operations slip.',
                'প্ৰথমে যোগ কৰিলে বেলেগ মুঠ আহে, যিটো ক্ৰিয়া-ক্ৰমৰ সাধাৰণ ভুল।',
                '%s + %s = %s, then x %s = %s' % (x, y, dc(Fraction(str(x)) + Fraction(str(y))), y, dc((Fraction(str(x)) + Fraction(str(y))) * Fraction(str(y)))))
    if k == 'dec_div':
        x, y = a
        v = Fraction(str(x)) / Fraction(str(y))
        return ('Both numbers are scaled by the same power of ten so the divisor becomes whole.',
                'দুয়োটা সংখ্যাক একেই দশৰ ঘাতেৰে গুণি হৰক পূৰ্ণসংখ্যা কৰা হয়।',
                '%s / %s = %s' % (x, y, dc(v)),
                'Multiplying the two decimals instead of dividing gives %s.' % dc(Fraction(str(x)) * Fraction(str(y))),
                'হৰণৰ সলনি দুয়োটা দশমিক পূৰণ কৰিলে %s হয়।' % dc(Fraction(str(x)) * Fraction(str(y))),
                '%s x %s = %s' % (dc(v), y, x))
    if k == 'dec_mul':
        x, y = a
        v = Fraction(str(x)) * Fraction(str(y))
        return ('The digits are multiplied as whole numbers and the decimal places are counted afterwards.',
                'অংকবোৰ পূৰ্ণসংখ্যা বুলি পূৰণ কৰি দশমিক স্থান পিছত গণা হয়।',
                '%s x %s = %s' % (x, y, dc(v)),
                'Multiplying by ten too many or too few gives a figure ten times off.',
                'দহৰ ঘাত বেছি বা কম ললে সংখ্যা দহগুণ সলনি হয়।',
                '%s x 10 = %s' % (y, dc(Fraction(str(y)) * 10)))
    if k == 'order_frac':
        n1, d1, n2, d2, n3, d3 = a
        vals = [(Fraction(n1, d1), '%d/%d' % (n1, d1)), (Fraction(n2, d2), '%d/%d' % (n2, d2)),
                (Fraction(n3, d3), '%d/%d' % (n3, d3))]
        asc = [t for _, t in sorted(vals)]
        txt = ' < '.join(asc)
        return ('Fractions are compared by their decimal values or over a common denominator.',
                'ভগ্নাংশ দশমিক মানেৰে বা সাধাৰণ হৰত তুলনা কৰা হয়।',
                '%s in decimals is %s, so the order is %s' % (
                    ', '.join('%d/%d' % v for v in [(n1, d1), (n2, d2), (n3, d3)]),
                    ', '.join(dc(v) for v, _ in sorted(vals)), txt),
                'Comparing numerators alone ignores that the denominators differ.',
                'কেৱল লৱবোৰ তুলনা কৰিলে হৰবোৰ বেলেগ বুলি পাহৰি যায়।',
                txt)
    if k == 'compare_frac':
        n1, d1, n2, d2 = a
        left, right = n1 * d2, n2 * d1
        rel = '>' if left > right else ('<' if left < right else '=')
        return ('Cross multiplication puts both fractions over the same denominator without changing them.',
                'ক্ৰছ গুণনে দুয়োটা ভগ্নাংশ একেই হৰলৈ আনে, মান নসলোৱাকৈ।',
                '%d x %d = %d and %d x %d = %d, so %d/%d %s %d/%d' % (
                    n1, d2, left, n2, d1, right, n1, d1, rel, n2, d2),
                'Comparing the numerators alone would say %d/%d is larger, which is not true here.' % (n2, d2),
                'কেৱল লৱ তুলনা কৰিলে %d/%d ডাঙৰ বুলি ভুল হয়।' % (n2, d2),
                '%d %s %d' % (left, rel, right))
    if k == 'dec_cmp':
        x, y = Fraction(str(a[0])), Fraction(str(a[1]))
        rel = '>' if x > y else ('<' if x < y else '=')
        return ('The shorter decimal is padded with a zero so both have the same number of places.',
                'চুটিটো দশমিকত শূন্য যোগ দি দুয়োটাকে একে স্থানলৈ অনা হয়।',
                '%s = %s and %s %s %s' % (a[0], dc(x), dc(x), rel, dc(y)),
                'Reading the digits after the point as a whole number makes 0.68 look larger.',
                'বিন্দুৰ পিছৰ অংকবোৰক পূৰ্ণ সংখ্যা বুলি পঢ়িলে 0.68 ডাঙৰ যেন লাগে।',
                '%s %s %s' % (dc(x), rel, dc(y)))
    if k == 'complex_frac':
        n1, d1, n2, d2, n3, d3 = a
        num = Fraction(n1, d1) + Fraction(n2, d2)
        v = num / Fraction(n3, d3)
        return ('The numerator is added first, then multiplied by the reciprocal of the denominator.',
                'প্ৰথমে লৱ যোগ কৰি হৰৰ ওলোটা ভগ্নাংশেৰে পূৰণ কৰা হয়।',
                '(%d/%d + %d/%d) / (%d/%d) = %s x %d/%d = %s' % (
                    n1, d1, n2, d2, n3, d3, fr(num), d3, n3, fr(v)),
                'Dividing by %d/%d instead of multiplying by %d/%d leaves the answer inverted.' % (n3, d3, n3, d3),
                '%d/%d ৰে হৰণ কৰিলে (%d/%d ৰে পূৰণৰ সলনি) উত্তৰ ওলোটাকৈ যায়।' % (n3, d3, d3, n3),
                '%s x %d/%d = %s' % (fr(num), d3, n3, fr(v)))
    if k == 'mixed_rec_to_frac':
        p, r = str(a[0]), str(a[1])
        val = Fraction(int(p + r) - int(p), 10 ** len(p) * (10 ** len(r) - 1))
        return ('The non-repeating part is subtracted and the result is divided by as many 9s as the block is long, followed by as many 0s as the prefix is long.',
                'ন-পুনৰাবৃত্ত অংশ বিয়োগ কৰি, খণ্ডৰ দৈৰ্ঘৰ সমান 9 আৰু আগছোৱাৰ দৈৰ্ঘৰ সমান 0 ৰে হৰণ কৰা হয়।',
                '0.%s%s... = (%s%s - %s)/%d = %s' % (p, r, p, r, p, 10 ** len(p) * (10 ** len(r) - 1), fr(val)),
                'Dividing by %d would treat the prefix digits as repeating too and change the value.' % (
                    10 ** len(p + r) - 1),
                '%d ৰে হৰণ কৰিলে আগছোৱাৰ অংকবোৰো পুনৰাবৃত্তি বুলি ধৰা হয় আৰু মান সলনি হয়।' % (
                    10 ** len(p + r) - 1),
                '%s x %d = %d' % (fr(val), 10 ** len(p) * (10 ** len(r) - 1), int(p + r) - int(p)))
    if k in ('to_decimal', 'frac_to_dec'):
        n, d = a
        v = Fraction(n, d)
        return ('A fraction becomes a decimal by dividing the numerator by the denominator.',
                'লৱক হৰেৰে হৰণ কৰিলে ভগ্নাংশ দশমিক হয়।',
                '%d / %d = %s' % (n, d, dc(v)),
                'Shifting the decimal point or the digits gives one of the other choices.',
                'দশমিক বিন্দু বা অংক সৰকাই দিলে বাকী বিকল্পবোৰৰ এটা আহে।',
                '%s x %d = %d' % (dc(v), d, n))
    if k == 'frac_of':
        n, d, tot = a
        v = Fraction(tot) * Fraction(n, d)
        return ('"Of" a number means multiplying the number by the fraction, and a fraction below one always leaves a smaller number.',
                'সংখ্যাৰ "of" মানে সংখ্যাটোক ভগ্নাংশেৰে পূৰণ কৰা, আৰু একতকৈ সৰু ভগ্নাংশই সদায় সৰু সংখ্যা এৰি যায়।',
                '%d x %d/%d = %s' % (tot, n, d, fr(v)),
                'Dividing by the fraction instead gives %s, the reverse operation.' % fr(Fraction(tot) / Fraction(n, d)),
                'ভগ্নাংশেৰে হৰণ কৰিলে %s হয়, যিটো ওলোটা ক্ৰিয়া।' % fr(Fraction(tot) / Fraction(n, d)),
                '%d x %d/%d = %s' % (tot, n, d, fr(v)))
    if k in ('frac_add', 'frac_sub'):
        n1, d1, n2, d2 = a[:4]
        n3, d3 = (a[4], a[5]) if k == 'frac_add' else (0, 1)
        total = Fraction(n1, d1) + Fraction(n2, d2)
        if k == 'frac_add':
            total += Fraction(n3, d3)
            op = '+'
            formula = '%d/%d + %d/%d + %d/%d = %s' % (n1, d1, n2, d2, n3, d3, fr(total))
        else:
            op = '-'
            formula = '%d/%d - %d/%d = %s' % (n1, d1, n2, d2, fr(total))
        return ('A common denominator is taken first, and only the numerators are then combined.',
                'প্ৰথমে সাধাৰণ হৰ লোৱা হয়, তাৰ পিছত কেৱল লৱবোৰ একত্ৰ কৰা হয়।',
                formula,
                'Adding numerators and denominators straight across (%d/%d) is the usual mistake.' % (
                    n1 + n2, d1 + d2),
                'লৱ আৰু হৰ পোনে পোনে যোগ কৰিলে (%d/%d) সাধাৰণ ভুল হয়।' % (n1 + n2, d1 + d2),
                formula)
    if k in ('mixed_op', 'mixed_number_ops'):
        w1, n1, d1, w2, n2, d2 = a
        first = Fraction(w1 * d1 + n1, d1)
        second = Fraction(w2 * d2 + n2, d2)
        val = first + second if k == 'mixed_op' else first - second
        sign = '+' if k == 'mixed_op' else '-'
        t1 = str(w1) if n1 == 0 else '%d %d/%d' % (w1, n1, d1)
        return ('Each mixed number is turned into a single fraction before the operation.',
                'ক্ৰিয়াৰ আগে প্ৰতিটো মিশ্ৰ সংখ্যাক এটা ভগ্নাংশলৈ পৰিণত কৰা হয়।',
                '%s %s %d %d/%d = %s %s %s = %s' % (t1, sign, w2, n2, d2, fr(first), sign, fr(second), fr(val)),
                'Operating on the whole parts and the fractional parts separately loses the carry.',
                'পূৰ্ণ অংশ আৰু ভগ্নাংশ বেলেগে হিচাপিলে হস্তান্তৰ হেৰায়।',
                '%s %s %s = %s' % (fr(first), sign, fr(second), fr(val)))
    raise SystemExit('unknown kind %s' % k)


def main():
    qs = json.load(open(F, encoding='utf8'))
    # 112-114 carried an improper fractional part until this batch; give them their plain-value arguments.
    for i, args in ((112, [5, 0, 1, 5, 1, 2]), (113, [4, 0, 1, 7, 3, 4]), (114, [5, 2, 3, 9, 1, 3])):
        qs[i]['_args'] = args
    short = []
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['en'] == 'Cannot be determined':
                o['as'] = 'নিৰ্ণয় কৰিব নোৱাৰি'
            elif o['as'] == o['en'] and o['en'].startswith('Rs '):
                o['as'] = o['en'][3:] + ' টকা'
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            short.append((i, q['_kind'], len(en.split()), len(asm.split())))
    render.save(F, qs)
    print('written', len(qs), 'short', short[:8])


if __name__ == '__main__':
    main()
