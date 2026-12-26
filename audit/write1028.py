"""Batch 1028: rebuild every surd and index explanation from the row's own figures."""
import json
import re
import sys
from fractions import Fraction
from math import isqrt

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/surds-indices/question-001.json'


def exact_root(n, k):
    lo, hi = 0, int(round(n ** (1.0 / k))) + 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k < n:
            lo = mid + 1
        else:
            hi = mid
    if lo ** k != n:
        raise SystemExit('no exact %d-th root of %d' % (k, n))
    return lo


def frac_power(b, n, d, invert=False):
    root = Fraction(exact_root(b, d))
    v = root ** int(n)
    return 1 / v if invert else v


def radical(n):
    k, m = 1, n
    d = 2
    while d * d <= m:
        while m % (d * d) == 0:
            m //= d * d
            k *= d
        d += 1
    return k, m


def surd(k, m):
    if m == 1:
        return str(k)
    if k == 1:
        return '√%d' % m
    return '%d√%d' % (k, m)


def calc(kind, a):
    if kind == 'x_plus_recip':
        return 2 * a[0]
    if kind == 'rat_sum':
        r = a[0]
        q = Fraction(2, r - 1)
        if q.denominator == 1:
            return surd(int(q), r)
        if q.numerator == 1:
            return '√%d/%d' % (r, q.denominator)
        return '%d√%d/%d' % (q.numerator, r, q.denominator)
    if kind == 'find_a_b':
        x, y = a
        return x + y + 2
    if kind == 'rationalize_bino':
        x, y = a
        return '(√%d - √%d)/%d' % (x, y, x - y)
    if kind == 'rationalize_diff':
        x, y = a
        return '(√%d + √%d)/%d' % (x, y, x - y)
    if kind == 'eval_frac_exp':
        b, n, d, c, n2, d2 = a
        return frac_power(b, n, d) + frac_power(c, n2, d2)
    if kind == 'x_sq_plus_recip_sq':
        v = 2 * a[0]
        return v * v - 2
    if kind == 'eval_neg_frac':
        b, n, d = a
        return frac_power(b, n, d, invert=True)
    if kind == 'nested':
        x, y = a
        return isqrt(x) + isqrt(y)
    if kind == 'application_surd':
        return a[0]
    if kind == 'mix_idx':
        b, p1, p2, p3 = a
        return b ** (p1 + p2 - p3)
    if kind == 'order_surds':
        c1, r1, c2, r2, c3, r3 = a
        items = sorted([(c1, r1), (c2, r2), (c3, r3)], key=lambda t: t[0] * t[0] * t[1])
        return ' < '.join(surd(c, r) for c, r in items)
    if kind == 'idx_frac':
        b, n, d = a
        return frac_power(b, n, d)
    if kind == 'cmp_surds':
        c1, r1, c2, r2 = a
        left, right = c1 * c1 * r1, c2 * c2 * r2
        return '<' if left < right else ('>' if left > right else '=')
    if kind == 'simplify_power':
        b, p1, p2, p3 = a
        return b ** (p1 * p2 + p3)
    if kind == 'solve_exp':
        return a[1]
    if kind == 'simplify_surd':
        k, m = radical(a[0])
        return surd(k, m)
    if kind == 'identity_surd':
        x, y = a
        return x - y
    if kind == 'rationalize_mono':
        num, rad = a
        q = Fraction(num, rad)
        if q.denominator == 1:
            return surd(int(q), rad)
        return '%d√%d/%d' % (q.numerator, rad, q.denominator)
    if kind == 'eval_two':
        b1, p1, b2, p2 = a
        return b1 ** p1 + b2 ** p2
    if kind == 'x_cube_plus_recip_cube':
        v = 2 * a[0]
        return v ** 3 - 3 * v
    if kind == 'idx_neg':
        b, n = a
        return Fraction(1, b ** n)
    if kind == 'idx_pow':
        b, p1, p2 = a
        return b ** (p1 * p2)
    if kind == 'mul_surds':
        c1, r1, c2, r2 = a
        k, m = radical(r1 * r2)
        return surd(c1 * c2 * k, m)
    if kind == 'add_surds':
        c1, c2, r = a
        return '%d√%d' % (c1 + c2, r)
    if kind == 'idx_zero':
        return 2
    if kind == 'idx_mul':
        b, p1, p2 = a
        return b ** (p1 + p2)
    if kind == 'sub_surds':
        c1, c2, r = a
        return '%d√%d' % (c1 - c2, r)
    if kind == 'div_surds':
        c1, r1, c2, r2 = a
        k, m = radical(r1 // r2)
        return surd(c1 // c2 * k, m)
    if kind == 'idx_div':
        b, p1, p2 = a
        return b ** (p1 - p2)
    raise SystemExit('unknown kind %s' % kind)


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return '%d/%d' % (v.numerator, v.denominator)


def build(kind, a, key):
    if kind == 'x_plus_recip':
        x, y = a
        return ('The conjugate of x multiplies to one, so one over x is the conjugate itself.',
                'x ৰ যুগ্ম ৰাশিৰ পূৰণফল এক, গতিকে 1/x = সেই যুগ্ম ৰাশি।',
                '(%d + √%d)(%d - √%d) = %d - %d = 1; %d + √%d + %d - √%d = %d' % (
                    x, y, x, y, x * x, y, x, y, x, y, 2 * x),
                'Reading one over x as the original surd (%d + √%d) doubles the surd instead of cancelling it.' % (x, y),
                '1/x ক মূল ৰাশি (%d + √%d) ধৰিলে কৰণি দুগুণ হয়, বাতিল নহয়।' % (x, y),
                '%d - √%d + %d + √%d = %d' % (x, y, x, y, 2 * x))
    if kind == 'rat_sum':
        r = a[0]
        q = Fraction(2, r - 1)
        short = calc(kind, a)
        return ('The two denominators are conjugates, so their product is the difference of the radicands.',
                'দুয়োটা হৰ যুগ্ম, গতিকে গুণফল = কৰণি দুটাৰ পাৰ্থক্য।',
                '(%d - 1) = %d; (√%d - 1 + √%d + 1) / %d = %s' % (r, r - 1, r, r, r - 1, short),
                'Adding the two numerators over the product (%s) leaves the sum half taken.' % (
                    '2√%d/%d' % (r, r - 1)),
                'গুণফলৰ ওপৰত যোগ কৰিলে (%s) যোগফল আধা উলিওৱা নহয়।' % ('2√%d/%d' % (r, r - 1)),
                '√%d x √%d = %d' % (r, r, r))
    if kind == 'find_a_b':
        x, y = a
        return ('Squaring the sum gives whole part x + y and the surd 2√(xy), so p is the whole part and q the coefficient.',
                'যোগফলৰ বৰ্গত পূৰ্ণ অংশ আৰু কৰণি 2√(গুণফল) থাকে, গতিকে p = পূৰ্ণ অংশ, q = গুণাংক।',
                '%d + %d = %d; %d x %d = %d; %d + 2√%d; p + q = %d + 2 = %d' % (
                    x, y, x + y, x, y, x * y, x + y, x * y, x + y, x + y + 2),
                'Reading q as the radicand (%d) instead of the coefficient would give %d.' % (x * y, x + y + x * y),
                'q ক কৰণি (%d) ধৰিলে %d পোৱা যায়।' % (x * y, x + y + x * y),
                '%d + 2 = %d' % (x + y, x + y + 2))
    if kind == 'rationalize_bino':
        x, y = a
        d = x - y
        return ('Multiplying by the conjugate turns the denominator into the difference of the two radicands.',
                'যুগ্ম ৰাশিৰে পূৰণ কৰিলে হৰ = কৰণি দুটাৰ পাৰ্থক্য।',
                '(%d - %d) = %d; (√%d - √%d) / %d' % (x, y, x - y, x, y, d),
                'Keeping the plus sign in the numerator (%s) repeats the surd that was meant to be removed.' % (
                    '(√%d + √%d)/%d' % (x, y, d)),
                'লৱত যোগ চিহ্ন ৰাখিলে (%s) আঁতৰাব খোজা কৰণি পুনৰ থাকে।' % ('(√%d + √%d)/%d' % (x, y, d)),
                '(%d - %d) / %d = 1' % (x, y, x - y))
    if kind == 'rationalize_diff':
        x, y = a
        d = x - y
        return ('The conjugate of a difference is the same two roots with a plus sign.',
                'পাৰ্থক্যৰ যুগ্ম ৰাশি = একেই দুটা মূল যোগ চিহ্নৰে।',
                '(%d - %d) = %d; (√%d + √%d) / %d' % (x, y, x - y, x, y, d),
                'Using the minus sign again (%s) leaves the denominator irrational.' % ('(√%d - √%d)/%d' % (x, y, d)),
                'পুনৰ বিয়োগ চিহ্ন ললে (%s) হৰ অমূলদ হৈয়ে থাকে।' % ('(√%d - √%d)/%d' % (x, y, d)),
                '(%d - %d) / %d = 1' % (x, y, x - y))
    if kind == 'eval_frac_exp':
        b, n, d, c, n2, d2 = a
        v1 = frac_power(b, n, d)
        v2 = frac_power(c, n2, d2)
        return ('A fractional power is a root first and a power second, so each part is taken on its own.',
                'ভগ্নাংশ ঘাতত প্ৰথমে মূল, পিছত ঘাত লোৱা হয়, গতিকে প্ৰতিটো অংশ সুকীয়াকৈ লোৱা হয়।',
                '%d^(1/%d) = %s; %s^%d = %s; %d^(1/%d) = %s; %s + %s = %s' % (
                    b, d, show(frac_power(b, 1, d)), show(frac_power(b, 1, d)),
                    n, show(v1), c, d2, show(frac_power(c, 1, d2)), show(v1), show(v2),
                    show(v1 + v2)),
                'Multiplying the two powers instead of adding them (%s) treats the sum as a product.' % show(v1 * v2),
                'দুয়োটা ঘাত যোগ নকৰি পূৰণ কৰিলে (%s) যোগফলক গুণফল ধৰা হয়।' % show(v1 * v2),
                '%s + %s = %s' % (show(v1), show(v2), show(v1 + v2)))
    if kind == 'x_sq_plus_recip_sq':
        v = 2 * a[0]
        return ('Squaring the given sum produces the wanted expression plus two, because the middle term is 2.',
                'দিয়া যোগফলৰ বৰ্গত মধ্যপদ 2 হয়, গতিকে বিচৰা ৰাশিৰ লগত 2 বেছি থাকে।',
                '%d^2 = %d; %d - 2 = %d' % (v, v * v, v * v, v * v - 2),
                'Adding the two (%d) instead of taking them away counts the middle term the wrong way.' % (v * v + 2),
                '2 যোগ কৰিলে (%d) মধ্যপদ ওলোটা দিশে গণা হয়।' % (v * v + 2),
                '%s + 2 = %d' % (show(v * v - 2), v * v))
    if kind == 'eval_neg_frac':
        b, n, d = a
        v = frac_power(b, n, d)
        return ('A negative power turns the number upside down, and the fraction in the exponent is the root first.',
                'ঋণাত্মক ঘাতত সংখ্যা ওলোটা হয়, আৰু ঘাতৰ ভগ্নাংশই প্ৰথমে মূল লয়।',
                '%d^(1/%d) = %s; %s^%d = %s; 1/%s = %s' % (
                    b, d, show(frac_power(b, 1, d)), show(frac_power(b, 1, d)),
                    n, show(v), show(v), show(1 / v)),
                'Keeping the minus sign in the answer (-%s) is the usual slip, but a negative power never gives a negative number.' % show(1 / v),
                'উত্তৰত বিয়োগ চিহ্ন ৰখিলে (-%s) ভুল হয়, ঋণাত্মক ঘাতে ঋণাত্মক সংখ্যা নিদিয়ে।' % show(1 / v),
                '%s x %s = 1' % (show(1 / v), show(v)))
    if kind == 'nested':
        x, y = a
        v = isqrt(x) + isqrt(y)
        return ('The two squares add to the whole part and their roots multiply to the surd, so the root is the sum of the roots.',
                'দুটা বৰ্গ যোগ কৰিলে পূৰ্ণ অংশ আৰু মূলৰ গুণফলে কৰণি দিয়ে, গতিকে মূল = মূলৰ যোগফল।',
                '%d + %d = %d; %d x %d = %d; √%d + √%d = %d' % (x, y, x + y, x, y, x * y, x, y, v),
                'Taking the root of the whole part alone (%d) leaves the surd out.' % isqrt(x + y if isqrt(x + y) ** 2 == x + y else 0),
                'কেৱল পূৰ্ণ অংশৰ মূল ললে (%d) কৰণি বাদ পৰে।' % isqrt(x + y if isqrt(x + y) ** 2 == x + y else 0),
                '%d^2 = %d' % (v, x + y + 2 * isqrt(x * y)))
    if kind == 'application_surd':
        s = a[0]
        return ('The area of a square is the side multiplied by itself, and squaring a surd removes the root.',
                'বৰ্গৰ কালি = বাহু x বাহু, আৰু কৰণিৰ বৰ্গ কৰিলে মূল আঁতৰে।',
                '(√%d)^2 = %d' % (s, s),
                'Halving the radicand (%s) is not what squaring a surd does.' % ('√%d' % s),
                'কৰণি আধা কৰিলে (%s) বৰ্গ কৰাৰ ফল নহয়।' % ('√%d' % s),
                '√%d x √%d = %d' % (s, s, s))
    if kind == 'mix_idx':
        b, p1, p2, p3 = a
        return ('Powers of the same base add in a product and subtract in a division.',
                'একেই ভিত্তিৰ ঘাত পূৰণত যোগ আৰু হৰণত বাদ হয়।',
                '%d + %d - %d = %d; %d^%d = %d' % (p1, p2, p3, p1 + p2 - p3, b, p1 + p2 - p3,
                                                   b ** (p1 + p2 - p3)),
                'Multiplying the exponents (%d) would answer %d.' % (p1 * p2 - p3, b ** max(p1 * p2 - p3, 1)),
                'ঘাত পূৰণ কৰিলে (%d) %d পোৱা যায়।' % (p1 * p2 - p3, b ** max(p1 * p2 - p3, 1)),
                '%d^%d / %d^%d = %d' % (b, p1 + p2, b, p3, b ** (p1 + p2 - p3)))
    if kind == 'order_surds':
        c1, r1, c2, r2, c3, r3 = a
        items = sorted([(c1, r1), (c2, r2), (c3, r3)], key=lambda t: t[0] * t[0] * t[1])
        squares = ', '.join('%d x %d = %d' % (c, c * c, c * c * r) for c, r in items)
        return ('Surds are compared by squaring them, because the square keeps the order of positive numbers.',
                'কৰণিৰ তুলনা বৰ্গ কৰি কৰা হয়, কাৰণ ধনাত্মক সংখ্যাত বৰ্গই ক্ৰম ৰাখে।',
                squares + '; ' + ' < '.join(surd(c, r) for c, r in items),
                'Comparing the coefficients alone (%d, %d, %d) ignores the radicand behind each one.' % (c1, c2, c3),
                'কেৱল গুণাংক তুলনা কৰিলে (%d, %d, %d) কৰণি পাহৰি যায়।' % (c1, c2, c3),
                '%d < %d < %d' % tuple(c * c * r for c, r in items))
    if kind == 'idx_frac':
        b, n, d = a
        root = frac_power(b, 1, d)
        return ('A fractional power takes the root named by the denominator first, then the power named by the numerator.',
                'ভগ্নাংশ ঘাতত হৰে কোৱা মূল প্ৰথমে লোৱা হয়, পিছত লৱে কোৱা ঘাত।',
                '%d^(1/%d) = %s; %s^%d = %s' % (b, d, show(root), show(root), n, show(root ** int(n))),
                'Taking the numerator first (%d^%d = %d) gives a figure whose root is not a whole number.' % (
                    b, n, b ** n),
                'প্ৰথমে লৱ ললে (%d^%d = %d) এনে সংখ্যা আহে যাৰ মূল পূৰ্ণ নহয়।' % (b, n, b ** n),
                '%s x %s x %s = %d' % (show(root), show(root), show(root), b))
    if kind == 'cmp_surds':
        c1, r1, c2, r2 = a
        left, right = c1 * c1 * r1, c2 * c2 * r2
        sign = '<' if left < right else ('>' if left > right else '=')
        return ('Squaring both surds compares the numbers under the roots without any approximation.',
                'দুয়োটা কৰণিৰ বৰ্গ কৰিলে আসন্ন মান নোহোৱাকৈয়ে তুলনা হয়।',
                '%d x %d = %d; %d x %d = %d; %d %s %d' % (c1, c1, left, c2, c2, right, left, sign, right),
                'Comparing the coefficients (%d with %d) would point the other way, because the radicands differ.' % (c1, c2),
                'গুণাংক তুলনা কৰিলে (%d ৰ লগত %d) ওলোটা দিশ দেখুৱায়, কাৰণ কৰণি বেলেগ।' % (c1, c2),
                '%d %s %d' % (left, sign, right))
    if kind == 'simplify_power':
        b, p1, p2, p3 = a
        return ('A power of a power multiplies the exponents, and the result then joins the product by addition.',
                'ঘাতৰ ঘাতত ঘাতবোৰ পূৰণ হয়, আৰু তাৰ পিছত পূৰণফলত যোগ হয়।',
                '%d x %d = %d; %d + %d = %d; %d^%d = %d' % (
                    p1, p2, p1 * p2, p1 * p2, p3, p1 * p2 + p3, b, p1 * p2 + p3, b ** (p1 * p2 + p3)),
                'Adding the inner exponent without multiplying (%d) gives %d instead.' % (
                    p1 + p2 + p3, b ** (p1 + p2 + p3)),
                'ভিতৰৰ ঘাত পূৰণ নকৰি যোগ কৰিলে (%d) %d পোৱা যায়।' % (p1 + p2 + p3, b ** (p1 + p2 + p3)),
                '%d^%d = %d' % (b, p1 * p2 + p3, b ** (p1 * p2 + p3)))
    if kind == 'solve_exp':
        b, n = a
        return ('Both sides are written as powers of the same base, and then the exponents must be equal.',
                'দুয়োপক্ষক একেই ভিত্তিৰ ঘাত হিচাপে লিখি ঘাতবোৰ সমান ধৰা হয়।',
                '%d = %d^%d; x = %d' % (b ** n, b, n, n),
                'Reading the power as the base (%d) confuses the exponent with the number it produces.' % b,
                'ঘাতক ভিত্তি ধৰিলে (%d) ঘাত আৰু উৎপন্ন সংখ্যা মিলাই পেলোৱা হয়।' % b,
                '%d^%d = %d' % (b, n, b ** n))
    if kind == 'simplify_surd':
        n = a[0]
        k, m = radical(n)
        return ('The largest square inside the radicand is taken out and written in front as its root.',
                'কৰণিৰ ভিতৰৰ আটাইতকৈ ডাঙৰ বৰ্গ বাহিৰ কৰি তাৰ মূল আগত লিখা হয়।',
                '%d = %d x %d; √%d = %d√%d' % (n, k * k, m, n, k, m),
                'Leaving the whole radicand (%s) is the unsimplified form.' % ('√%d' % n),
                'গোটেই কৰণি এৰিলে (%s) সৰল ৰূপ নহয়।' % ('√%d' % n),
                '%d√%d x %d√%d = %d' % (k, m, k, m, n))
    if kind == 'identity_surd':
        x, y = a
        return ('A sum times its difference is the difference of the two squares, so both roots disappear.',
                'যোগফল x পাৰ্থক্য = বৰ্গ দুটাৰ পাৰ্থক্য, গতিকে দুয়োটা মূল আঁতৰে।',
                '(%d + %d)(%d - %d) = %d - %d = %d' % (isqrt(x), isqrt(y), isqrt(x), isqrt(y), x, y, x - y),
                'Adding the squares (%d) belongs to the square of a sum, not to this product.' % (x + y),
                'বৰ্গ যোগ কৰিলে (%d) যোগফলৰ বৰ্গৰ নিয়ম, এই পূৰণফলৰ নহয়।' % (x + y),
                '%d + %d = %d; %d + %d = %d' % (isqrt(x), isqrt(y), isqrt(x) + isqrt(y),
                                               isqrt(x), -isqrt(y), isqrt(x) - isqrt(y)))
    if kind == 'rationalize_mono':
        num, rad = a
        q = Fraction(num, rad)
        short = surd(int(q), rad) if q.denominator == 1 else '%d√%d/%d' % (q.numerator, rad, q.denominator)
        return ('Multiplying top and bottom by the single surd clears the denominator, and the fraction is then reduced.',
                'ওপৰ-তল কৰণিৰে পূৰণ কৰিলে হৰ পৰিষ্কাৰ হয়, তাৰ পিছত ভগ্নাংশ সৰল হয়।',
                '%d/√%d x √%d/√%d = %d√%d/%d = %s' % (num, rad, rad, rad, num, rad, rad, short),
                'Dropping the surd and answering %s is the usual slip, but the surd stays in the answer.' % show(q),
                'কৰণি এৰি %s উত্তৰ দিয়াটো সাধাৰণ ভুল, কৰণি উত্তৰত থাকে।' % show(q),
                '%s x %s = %d' % (short, short, num * num // rad))
    if kind == 'eval_two':
        b1, p1, b2, p2 = a
        return ('Each power is worked out on its own and only then are the two results added.',
                'প্ৰতিটো ঘাত সুকীয়াকৈ উলিয়াই তাৰ পিছত দুয়োটা যোগ কৰা হয়।',
                '%d^%d = %d; %d^%d = %d; %d + %d = %d' % (
                    b1, p1, b1 ** p1, b2, p2, b2 ** p2, b1 ** p1, b2 ** p2, b1 ** p1 + b2 ** p2),
                'Adding the exponents first (%d) would answer %d.' % (p1 + p2, b1 ** (p1 + p2) if b1 == b2 else b1 ** p1 + b2 ** p2),
                'প্ৰথমে ঘাত যোগ কৰিলে (%d) %d পোৱা যায়।' % (
                    p1 + p2, b1 ** (p1 + p2) if b1 == b2 else b1 ** p1 + b2 ** p2),
                '%d + %d = %d' % (b1 ** p1, b2 ** p2, b1 ** p1 + b2 ** p2))
    if kind == 'x_cube_plus_recip_cube':
        v = 2 * a[0]
        return ('The cube of the sum carries three copies of the sum, so three times it is taken away.',
                'যোগফলৰ ঘনত যোগফলৰ তিনি কপি থাকে, গতিকে তিনি গুণ বাদ দিয়া হয়।',
                '%d^3 = %d; 3 x %d = %d; %d - %d = %d' % (v, v ** 3, v, 3 * v, v ** 3, 3 * v, v ** 3 - 3 * v),
                'Cubing the sum alone (%d) leaves the three middle terms in the answer.' % v ** 3,
                'কেৱল যোগফলৰ ঘন ললে (%d) তিনি মধ্যপদ উত্তৰত থাকি যায়।' % v ** 3,
                '%d + %d = %d' % (v ** 3 - 3 * v, 3 * v, v ** 3))
    if kind == 'idx_neg':
        b, n = a
        return ('A negative exponent means one over the same power, so the value is a unit fraction.',
                'ঋণাত্মক ঘাত মানে সেই ঘাতৰ ওপৰত এক, গতিকে উত্তৰ ভগ্নাংশ।',
                '%d^%d = %d; %d^(- %d) = 1/%d' % (b, n, b ** n, b, n, b ** n),
                'Keeping the minus sign (-%d) treats a negative power as a negative number.' % b ** n,
                'বিয়োগ চিহ্ন ৰাখিলে (-%d) ঋণাত্মক ঘাতক ঋণাত্মক সংখ্যা ধৰা হয়।' % b ** n,
                '%s x %d = 1' % (show(Fraction(1, b ** n)), b ** n))
    if kind == 'idx_pow':
        b, p1, p2 = a
        return ('A power of a power multiplies the two exponents, it does not add them.',
                'ঘাতৰ ঘাতত দুয়োটা ঘাত পূৰণ হয়, যোগ নহয়।',
                '%d x %d = %d; %d^%d = %d' % (p1, p2, p1 * p2, b, p1 * p2, b ** (p1 * p2)),
                'Adding the exponents (%d) gives %d instead.' % (p1 + p2, b ** (p1 + p2)),
                'ঘাত যোগ কৰিলে (%d) %d পোৱা যায়।' % (p1 + p2, b ** (p1 + p2)),
                '%d^%d = %d' % (b, p1 * p2, b ** (p1 * p2)))
    if kind == 'mul_surds':
        c1, r1, c2, r2 = a
        k, m = radical(r1 * r2)
        return ('Coefficients multiply with coefficients and radicands with radicands, then the radicand is simplified.',
                'গুণাংকৰ লগত গুণাংক আৰু কৰণিৰ লগত কৰণি পূৰণ হয়, তাৰ পিছত কৰণি সৰল কৰা হয়।',
                '%d x %d = %d; %d x %d = %d; %d√%d = %d√%d' % (
                    c1, c2, c1 * c2, r1, r2, r1 * r2, c1 * c2, r1 * r2, c1 * c2 * k, m),
                'Adding the radicands (%d) is the mistake that turns √%d into a different surd.' % (
                    r1 + r2, r1 + r2),
                'কৰণি যোগ কৰিলে (%d) √%d  বেলেগ কৰণি হৈ যায়।' % (r1 + r2, r1 + r2),
                '%d√%d x %d√%d = %d' % (c1 * c2 * k, m, c1 * c2 * k, m, (c1 * c2 * k) ** 2 * m))
    if kind == 'add_surds':
        c1, c2, r = a
        return ('Like surds share the radicand, so only the coefficients are added.',
                'সদৃশ কৰণিত কৰণি একেই, গতিকে কেৱল গুণাংক যোগ হয়।',
                '(%d + %d)√%d = %d√%d' % (c1, c2, r, c1 + c2, r),
                'Multiplying the coefficients (%d) squares the surd instead of adding it.' % (c1 * c2),
                'গুণাংক পূৰণ কৰিলে (%d) কৰণি যোগ নহৈ বৰ্গ হয়।' % (c1 * c2),
                '%d√%d x %d√%d = %d' % (c1 + c2, r, c1 + c2, r, (c1 + c2) ** 2 * r))
    if kind == 'idx_zero':
        return ('Any non-zero number to the power zero is one, so two ones are added.',
                'শূন্য নোহোৱা যিকোনো সংখ্যাৰ শূন্য ঘাত এক, গতিকে উত্তৰ দুটা একৰ যোগফল।',
                '5^0 = 1; 7^0 = 1; 1 + 1 = 2',
                'Answering zero treats the power as multiplying by nothing, but the rule gives one.',
                'শূন্য উত্তৰ দিলে ঘাতক একো নোহোৱা বুলি ধৰা হয়, কিন্তু নিয়মে এক দিয়ে।',
                '1 + 1 = 2')
    if kind == 'idx_mul':
        b, p1, p2 = a
        return ('Powers of the same base add their exponents when they are multiplied.',
                'একেই ভিত্তিৰ ঘাত পূৰণ কৰিলে ঘাতবোৰ যোগ হয়।',
                '%d + %d = %d; %d^%d = %d' % (p1, p2, p1 + p2, b, p1 + p2, b ** (p1 + p2)),
                'Multiplying the exponents (%d) would answer %d.' % (p1 * p2, b ** (p1 * p2)),
                'ঘাত পূৰণ কৰিলে (%d) %d পোৱা যায়।' % (p1 * p2, b ** (p1 * p2)),
                '%d^%d = %d' % (b, p1 + p2, b ** (p1 + p2)))
    if kind == 'sub_surds':
        c1, c2, r = a
        return ('Like surds keep the same radicand, so their coefficients are subtracted.',
                'সদৃশ কৰণিত কৰণি একেই, গতিকে গুণাংক বাদ দিয়া হয়।',
                '(%d - %d)√%d = %d√%d' % (c1, c2, r, c1 - c2, r),
                'Adding the coefficients (%d) answers the opposite question.' % (c1 + c2),
                'গুণাংক যোগ কৰিলে (%d) ওলোটা প্ৰশ্নৰ উত্তৰ আহে।' % (c1 + c2),
                '%d√%d + %d√%d = %d√%d' % (c1 - c2, r, c2, r, c1, r))
    if kind == 'div_surds':
        c1, r1, c2, r2 = a
        k, m = radical(r1 // r2)
        return ('Coefficients divide with coefficients and radicands with radicands, then the surd is simplified.',
                'গুণাংকৰ লগত গুণাংক আৰু কৰণিৰ লগত কৰণি হৰণ হয়, তাৰ পিছত কৰণি সৰল হয়।',
                '%d / %d = %d; %d / %d = %d; √%d = %s' % (
                    c1, c2, c1 // c2, r1, r2, r1 // r2, r1 // r2, surd(k, m)),
                'Dividing only the radicands (%d√%s) leaves the coefficients untouched.' % (c1, r1 // r2),
                'কেৱল কৰণি হৰণ কৰিলে (%d√%s) গুণাংক স্পৰ্শ নহয়।' % (c1, r1 // r2),
                '%d√%d x %d√%d = %d√%d' % (c1 // c2 * k, m, c2, r2, c1, r1))
    if kind == 'idx_div':
        b, p1, p2 = a
        return ('Powers of the same base subtract their exponents when they are divided.',
                'একেই ভিত্তিৰ ঘাত হৰণ কৰিলে ঘাতবোৰ বাদ যায়।',
                '%d - %d = %d; %d^%d = %d' % (p1, p2, p1 - p2, b, p1 - p2, b ** (p1 - p2)),
                'Adding the exponents (%d) would answer %d.' % (p1 + p2, b ** (p1 + p2)),
                'ঘাত যোগ কৰিলে (%d) %d পোৱা যায়।' % (p1 + p2, b ** (p1 + p2)),
                '%d^%d x %d^%d = %d' % (b, p1 - p2, b, p2, b ** p1))
    raise SystemExit('unknown kind %s' % kind)


AS_WORDS = {'Cannot be determined': 'নিৰ্ণয় কৰিব নোৱাৰি'}


def repair(qs):
    """One option lost the space before its unit, and one stem handed out the conjugate it was asking for."""
    for q in qs:
        for o in q['options']:
            o['en'] = re.sub(r'^(\d+)sq m$', r'\1 sq m', o['en'])
        if q['_kind'] == 'x_plus_recip':
            x, y = q['_args']
            q['q']['en'] = 'If x = %d + √%d, find the value of x + 1/x.' % (x, y)
            q['q']['as'] = 'যদি x = %d + √%d হয়, তেন্তে x + 1/x ৰ মান উলিয়াওক।' % (x, y)


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en'].strip()
        want = calc(q['_kind'], q['_args'])
        got = show(want) if isinstance(want, Fraction) else str(want)
        key_cmp = key.replace(' sq m', '')
        if isinstance(want, Fraction) and abs(float(Fraction(key_cmp)) - float(want)) < 0.005:
            pass
        elif got != key_cmp:
            bad.append((i, q['_kind'], key, got))
            continue
        for o in q['options']:
            text = o['en'].strip()
            if text in AS_WORDS:
                o['as'] = AS_WORDS[text]
            elif text.endswith('sq m'):
                o['as'] = text.replace('sq m', 'বৰ্গ মিটাৰ')
            else:
                o['as'] = text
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
