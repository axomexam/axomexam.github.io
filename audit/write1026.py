#!/usr/bin/env python3
"""Batch 1026: rebuild every interest explanation and clean the numbers.

The compound-rate row printed 10.000000000000008881784197%, half-yearly and quarterly amounts carried six decimal
places, and the doubling rows answered in improper fractions.
"""
import json
import re
import sys
from fractions import Fraction
from math import gcd, isqrt

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/simple-compound-interest/question-001.json'
MONEY = re.compile(r'^Rs (\d+(?:\.\d+)?|\d+/\d+)$')
PCT = re.compile(r'^(\d+(?:\.\d+)?|\d+/\d+)%$')
PLAIN = re.compile(r'^(\d+(?:\.\d+)?|\d+/\d+)$')
RATIO = re.compile(r'^(\d+):(\d+)$')


def val(text):
    text = text.replace('Rs ', '').replace('%', '').strip()
    if '/' in text:
        a, b = text.split('/')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v):
    v = Fraction(v).limit_denominator(10 ** 6)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % round(float(v), 2)).rstrip('0').rstrip('.')


def iroot(n, k):
    lo, hi = 0, int(round(n ** (1.0 / k))) + 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k < n:
            lo = mid + 1
        else:
            hi = mid
    return lo


def exact_root(fr, k):
    num, den = fr.numerator, fr.denominator
    a, b = iroot(num, k), iroot(den, k)
    if a ** k == num and b ** k == den:
        return Fraction(a, b)
    return None


def calc(kind, a):
    a = [Fraction(str(x)) for x in a]
    if kind == 'si':
        p, r, t = a
        return p * r * t / 100
    if kind == 'si_amount':
        p, r, t = a
        return p + p * r * t / 100
    if kind == 'si_rate':
        si, p, t = a
        return si * 100 / (p * t)
    if kind == 'si_time':
        si, p, r = a
        return si * 100 / (p * r)
    if kind == 'si_principal':
        si, r, t = a
        return si * 100 / (r * t)
    if kind == 'si_double':
        return 100 / a[0]
    if kind == 'si_triple':
        return 200 / a[0]
    if kind == 'si_ci_diff2':
        p, r = a
        return p * (r / 100) ** 2
    if kind == 'si_ci_diff3':
        p, r = a
        return p * (3 * (r / 100) ** 2 + (r / 100) ** 3)
    if kind == 'ci_amount':
        p, r, t = a
        return p * (1 + r / 100) ** int(t)
    if kind == 'ci_interest':
        p, r, t = a
        return p * ((1 + r / 100) ** int(t) - 1)
    if kind == 'ci_half':
        p, r, t = a
        return p * (1 + r / 200) ** (2 * int(t))
    if kind == 'ci_quarter':
        p, r, t = a
        return p * (1 + r / 400) ** (4 * int(t))
    if kind == 'ci_rate':
        p, amount, t = a
        root = exact_root(amount / p, int(t))
        if root is None:
            raise SystemExit('no exact root for %s' % a)
        return root * 100 - 100
    if kind == 'ci_time':
        p, amount, r = a
        ratio = amount / p
        for t in range(1, 8):
            if (1 + r / 100) ** t == ratio:
                return Fraction(t)
        raise SystemExit('no whole time for %s' % a)
    if kind == 'ci_principal':
        amount, r, t = a
        return amount / (1 + r / 100) ** int(t)
    if kind == 'ci_depreciate':
        p, r, t = a
        return p * (1 - r / 100) ** int(t)
    if kind == 'si_ci_ratio':
        r = a[0]
        return Fraction(200) / (200 + r)
    if kind == 'ci_two_rates':
        p, r1, r2 = a
        return p * (1 + r1 / 100) * (1 + r2 / 100)
    if kind == 'ci_growth':
        p, r, t = a
        return p * (1 + r / 100) ** int(t)
    raise SystemExit('unknown kind %s' % kind)


def ratio_text(a, b):
    g = gcd(int(a), int(b))
    return '%d:%d' % (int(a) // g, int(b) // g)


def build(kind, a, key):
    a = [Fraction(str(x)) for x in a]
    if kind == 'si':
        p, r, t = a
        v = p * r * t / 100
        return ('Simple interest takes the same percentage of the principal every year and never adds it back.',
                'সৰল সুতত প্ৰতি বছৰে মূলধনৰ একেই শতাংশ লোৱা হয় আৰু কেতিয়াও মূলধনত যোগ নহয়।',
                '%s x %s x %s / 100 = %s' % (show(p), show(r), show(t), show(v)),
                'Charging the interest on the grown amount would be compound interest and would give %s.' % show(
                    p * (1 + r / 100) ** int(t) - p),
                'বাঢ়ি যোৱা ধনৰ ওপৰত সুত ললে যৌগিক সুত হয় আৰু %s পোৱা যায়।' % show(
                    p * (1 + r / 100) ** int(t) - p),
                '%s x 100 / (%s x %s) = %s' % (show(v), show(p), show(t), show(r)))
    if kind == 'si_amount':
        p, r, t = a
        v = p + p * r * t / 100
        return ('The amount is the principal plus the interest, because simple interest never joins the principal.',
                'মুঠ ধন = মূলধন যোগ সুত, কাৰণ সৰল সুত মূলধনত যোগ নহয়।',
                '%s x %s x %s / 100 = %s; %s + %s = %s' % (
                    show(p), show(r), show(t), show(p * r * t / 100), show(p), show(p * r * t / 100), show(v)),
                'Reading the interest itself as the amount (%s) forgets the principal.' % show(p * r * t / 100),
                'সুতকেই মুঠ ধন ধৰিলে (%s) মূলধন পাহৰি যায়।' % show(p * r * t / 100),
                '%s - %s = %s' % (show(v), show(p), show(p * r * t / 100)))
    if kind == 'si_rate':
        si, p, t = a
        v = si * 100 / (p * t)
        return ('The rate is the interest turned back into a percentage of principal per year.',
                'হাৰ = সুতক মূলধন আৰু বছৰৰ হিচাপত ঘূৰাই শতাংশলৈ অনা।',
                '%s x 100 / (%s x %s) = %s' % (show(si), show(p), show(t), show(v) + '%'),
                'Dividing by the number of years only (%s) would report threefold the true rate.' % show(
                    si * 100 / p),
                'কেৱল বছৰৰে হৰণ কৰিলে (%s) প্ৰকৃত হাৰৰ তিনি গুণ দেখুৱায়।' % show(si * 100 / p),
                '%s x %s x %s / 100 = %s' % (show(p), show(v), show(t), show(si)))
    if kind == 'si_time':
        si, p, r = a
        v = si * 100 / (p * r)
        return ('The time is the interest divided by one year’s interest on the same principal.',
                'সময় = সুত ÷ সেই মূলধনৰ এক বছৰৰ সুত।',
                '%s x 100 / (%s x %s) = %s' % (show(si), show(p), show(r), show(v)),
                'Dividing the interest by the principal alone (%s) drops the rate from the working.' % show(
                    si / p * 100),
                'মূলধনৰেহে হৰণ কৰিলে (%s) হাৰ কামৰ পৰা বাদ পৰে।' % show(si / p * 100),
                '%s x %s x %s / 100 = %s' % (show(p), show(r), show(v), show(si)))
    if kind == 'si_principal':
        si, r, t = a
        v = si * 100 / (r * t)
        return ('The principal is the interest that one year’s rate would produce, taken back to the whole.',
                'মূলধন = এক বছৰৰ হাৰে যি সুত দিয়ে, তাক ঘূৰাই গোটেইলৈ অনা ধন।',
                '%s x 100 / (%s x %s) = %s' % (show(si), show(r), show(t), show(v)),
                'Multiplying by the rate instead (%s) would grow the interest rather than shrink it.' % show(
                    si * r * t / 100),
                'হাৰেৰে পূৰণ কৰিলে (%s) সুত ডাঙৰ হৈ যায়, সৰু নহয়।' % show(si * r * t / 100),
                '%s x %s x %s / 100 = %s' % (show(v), show(r), show(t), show(si)))
    if kind == 'si_double':
        r = a[0]
        v = 100 / r
        return ('Doubling means the interest equals the principal, so the whole principal must be earned at the given rate.',
                'দুগুণ হোৱা মানে সুত = মূলধন, গতিকে দিয়া হাৰত গোটেই মূলধন সুত হিচাপে উপাৰ্জন কৰিব লাগে।',
                'P x %s x %s / 100 = P; %s = 100 / %s' % (show(r), show(v), show(v), show(r)),
                'Half of that time (%s) would earn only half the principal.' % show(50 / r),
                'তাৰ আধা সময়ত (%s) মূলধনৰ আধাহে সুত হয়।' % show(50 / r),
                'P x %s x %s / 100 = P' % (show(r), show(v)))
    if kind == 'si_triple':
        r = a[0]
        v = 200 / r
        return ('Tripling means the interest reaches twice the principal, so two principals must be earned.',
                'তিনিগুণ হোৱা মানে সুত মূলধনৰ দুগুণ হয়, গতিকে দুটা মূলধন উপাৰ্জন কৰিব লাগে।',
                'P x %s x %s / 100 = 2P; %s = 200 / %s' % (show(r), show(v), show(v), show(r)),
                'Using 100 instead of 200 (%s) would answer the doubling time.' % show(100 / r),
                '200 ৰ সলনি 100 ললে (%s) দুগুণ হোৱা সময় উত্তৰ হয়।' % show(100 / r),
                'P x %s x %s / 100 = 2P' % (show(r), show(v)))
    if kind == 'si_ci_diff2':
        p, r = a
        v = p * (r / 100) ** 2
        return ('For two years the gap is only the interest that the first year’s interest would itself earn.',
                'দুই বছৰত ব্যৱধান কেৱল প্ৰথম বছৰৰ সুতে নিজে উৎপন্ন কৰা সুত।',
                '%s x (%s/100)^2 = %s' % (show(p), show(r), show(v)),
                'Reporting the whole second year’s interest (%s) counts the part both systems share.' % show(
                    p * r / 100),
                'দ্বিতীয় বছৰৰ গোটেই সুত দেখুৱালে (%s) দুয়ো পদ্ধতিৰ সাধাৰণ অংশ ধৰা হয়।' % show(p * r / 100),
                '%s x (%s/100)^2 = %s' % (show(p), show(r), show(v)))
    if kind == 'si_ci_diff3':
        p, r = a
        x = r / 100
        v = p * (3 * x ** 2 + x ** 3)
        return ('Over three years the gap is three times the first shortfall plus its own compound growth.',
                'তিনি বছৰত ব্যৱধান = প্ৰথম ঘাটিৰ তিনি গুণ যোগ তাৰ যৌগিক বৃদ্ধি।',
                '%s x (3 x (%s/100)^2 + (%s/100)^3) = %s' % (show(p), show(r), show(r), show(v)),
                'Three times the two-year gap (%s) leaves out the third year’s growth.' % show(3 * p * x ** 2),
                'দুই বছৰৰ ব্যৱধানৰ তিনি গুণ (%s) তৃতীয় বছৰৰ বৃদ্ধি বাদ দিয়ে।' % show(3 * p * x ** 2),
                '%s x (3 x (%s/100)^2 + (%s/100)^3) = %s' % (show(p), show(r), show(r), show(v)))
    if kind == 'ci_amount':
        p, r, t = a
        v = p * (1 + r / 100) ** int(t)
        return ('Compound interest multiplies the principal by one plus the rate once for every year.',
                'যৌগিক সুতত প্ৰতি বছৰে মূলধন (1 + হাৰ) ৰে পূণ কৰা হয়।',
                '%s x (1 + %s/100)^%d = %s' % (show(p), show(r), int(t), show(v)),
                'Adding the simple interest instead (%s) ignores the interest earned on interest.' % show(
                    p + p * r * int(t) / 100),
                'সৰল সুত যোগ কৰিলে (%s) সুতৰ ওপৰৰ সুত পাহৰি যায়।' % show(p + p * r * int(t) / 100),
                '%s / (1 + %s/100)^%d = %s' % (show(v), show(r), int(t), show(p)))
    if kind == 'ci_interest':
        p, r, t = a
        amount = p * (1 + r / 100) ** int(t)
        v = amount - p
        return ('Compound interest is the compound amount minus the principal, not the rate applied to the principal each year.',
                'যৌগিক সুত = যৌগিক মুঠ ধন বিয়োগ মূলধন, প্ৰতি বছৰে মূলধনত হাৰ লগোৱা নহয়।',
                '%s x (1 + %s/100)^%d = %s; %s - %s = %s' % (
                    show(p), show(r), int(t), show(amount), show(amount), show(p), show(v)),
                'The simple interest on the same figures (%s) is smaller because it misses interest on interest.' % show(
                    p * r * int(t) / 100),
                'একেই তথ্যত সৰল সুত (%s) সৰু, কাৰণ সুতৰ ওপৰৰ সুত নাই।' % show(p * r * int(t) / 100),
                '%s + %s = %s' % (show(v), show(p), show(amount)))
    if kind == 'ci_half':
        p, r, t = a
        v = p * (1 + r / 200) ** (2 * int(t))
        return ('Half-yearly compounding halves the rate and doubles the number of periods.',
                'ষাণ্মাসিক যৌগিকত হাৰ আধা আৰু কালৰ সংখ্যা দুগুণ হয়।',
                '%s x (1 + %s/200)^%d = %s' % (show(p), show(r), 2 * int(t), show(v)),
                'Compounding annually instead (%s) gives a smaller amount because interest arrives later.' % show(
                    p * (1 + r / 100) ** int(t)),
                'বছৰি যৌগিক কৰিলে (%s) কম ধন আহে, কাৰণ সুত পলমকৈ পোৱা যায়।' % show(
                    p * (1 + r / 100) ** int(t)),
                '%s / (1 + %s/200)^%d = %s' % (show(v), show(r), 2 * int(t), show(p)))
    if kind == 'ci_quarter':
        p, r, t = a
        v = p * (1 + r / 400) ** (4 * int(t))
        return ('Quarterly compounding takes a quarter of the rate over four periods a year.',
                'ত্ৰৈমাসিক যৌগিকত হাৰৰ চতুৰ্থাংশ লৈ বছৰত চাৰিটা কাল ধৰা হয়।',
                '%s x (1 + %s/400)^%d = %s' % (show(p), show(r), 4 * int(t), show(v)),
                'Using four periods of the full rate would multiply the principal four times over.',
                'পূৰ্ণ হাৰেৰে চাৰিটা কাল ললে মূলধন চাৰিগুণ হৈ যাব।',
                '%s / (1 + %s/400)^%d = %s' % (show(v), show(r), 4 * int(t), show(p)))
    if kind == 'ci_rate':
        p, amount, t = a
        v = exact_root(amount / p, int(t)) * 100 - 100
        return ('The growth factor over the years is the root of the amount over the principal.',
                'বছৰবোৰৰ বৃদ্ধি গুণক = (মুঠ ধন / মূলধন) ৰ সেই ঘাতৰ মূল।',
                '(%s / %s)^(1/%d) = %s; (%s - 1) x 100 = %s' % (
                    show(amount), show(p), int(t), show(1 + v / 100), show(1 + v / 100), show(v) + '%'),
                'Dividing the whole growth by the years (%s) treats compound growth as if it were simple.' % show(
                    (amount - p) * 100 / p / int(t)),
                'গোটেই বৃদ্ধি বছৰেৰে হৰণ কৰিলে (%s) যৌগিক বৃদ্ধিক সৰল ধৰা হয়।' % show(
                    (amount - p) * 100 / p / int(t)),
                '%s x (1 + %s/100)^%d = %s' % (show(p), show(v), int(t), show(amount)))
    if kind == 'ci_time':
        p, amount, r = a
        for t in range(1, 8):
            factor = (1 + r / 100) ** t
            if factor == amount / p:
                break
        v = Fraction(t)
        return ('Each year multiplies by one plus the rate, so the number of years is the number of such steps.',
                'প্ৰতি বছৰে (1 + হাৰ) ৰে পূৰণ হয়, গতিকে বছৰৰ সংখ্যা = এনে খাপৰ সংখ্যা।',
                '%s / %s = %s; (1 + %s/100)^%d = %s' % (
                    show(amount), show(p), show(amount / p), show(r), int(v), show((1 + r / 100) ** int(v))),
                'One year more (%s) would overshoot the amount, because the factor is above one.' % show(v + 1),
                'এক বছৰ বেছি (%s) ললে মুঠ ধনৰ পৰা ওপৰলৈ যায়, কাৰণ গুণক এৰাতকৈ ডাঙৰ।' % show(v + 1),
                '%s x (1 + %s/100)^%d = %s' % (show(p), show(r), int(v), show(amount)))
    if kind == 'ci_principal':
        amount, r, t = a
        v = amount / (1 + r / 100) ** int(t)
        return ('The amount is the principal grown by the factor, so the principal is the amount divided by it.',
                'মুঠ ধন = মূলধন x গুণক, গতিকে মূলধন = মুঠ ধন ÷ গুণক।',
                '%s / (1 + %s/100)^%d = %s' % (show(amount), show(r), int(t), show(v)),
                'Taking the simple interest off the amount (%s) would leave part of the compound interest behind.' % show(
                    amount - amount * r * int(t) / (100 + r * int(t))),
                'মুঠ ধনৰ পৰা সৰল সুত বাদ দিলে (%s) যৌগিক সুতৰ এটা অংশ থাকি যায়।' % show(
                    amount - amount * r * int(t) / (100 + r * int(t))),
                '%s x (1 + %s/100)^%d = %s' % (show(v), show(r), int(t), show(amount)))
    if kind == 'ci_depreciate':
        p, r, t = a
        v = p * (1 - r / 100) ** int(t)
        return ('Depreciation takes the rate away each year, so the factor is one minus the rate.',
                'অৱক্ষয়ত প্ৰতি বছৰে হাৰ বাদ যায়, গতিকে গুণক = 1 বিয়োগ হাৰ।',
                '%s x (1 - %s/100)^%d = %s' % (show(p), show(r), int(t), show(v)),
                'Using one plus the rate (%s) would make the machine gain value.' % show(p * (1 + r / 100) ** int(t)),
                '1 যোগ হাৰ ললে (%s) যন্ত্ৰৰ মূল্য বাঢ়ি যায়।' % show(p * (1 + r / 100) ** int(t)),
                '%s / (1 - %s/100)^%d = %s' % (show(v), show(r), int(t), show(p)))
    if kind == 'si_ci_ratio':
        r = a[0]
        si = Fraction(200)
        ci = 200 + r
        return ('For two years the simple interest is 200r over a hundred, and compound interest adds r squared, so the ratio is 200 to 200 plus the rate.',
                'দুই বছৰত সৰল সুত = 200r/100, আৰু যৌগিক সুতত r ৰ বৰ্গ যোগ হয়, গতিকে অনুপাত 200 : (200 + হাৰ)।',
                '200 : (200 + %s) = %s' % (show(r), ratio_text(si, ci)),
                'Swapping the two terms (208 : 200) would claim compound interest is the smaller sum.',
                'পদ দুটা ওলোটালে (208 : 200) যৌগিক সুত সৰু বুলি কোৱা হয়।',
                '200 x %s / 100 = 16; 16 x (1 + %s/100) = %s' % (show(r), show(r), show(Fraction(16) * (1 + r / 100))))
    if kind == 'ci_two_rates':
        p, r1, r2 = a
        v = p * (1 + r1 / 100) * (1 + r2 / 100)
        return ('Different yearly rates are applied one after the other, so the factors multiply.',
                'বেলেগ বেলেগ বছৰৰ হাৰ এটাৰ পিছত এটা প্ৰয়োগ হয়, গতিকে গুণকবোৰ পূৰণ হয়।',
                '%s x (1 + %s/100) x (1 + %s/100) = %s' % (show(p), show(r1), show(r2), show(v)),
                'Adding the two rates (%s) and applying them once ignores the second year’s growth.' % show(
                    p * (1 + (r1 + r2) / 100)),
                'দুয়োটা হাৰ যোগ কৰি এবাৰ লগালে (%s) দ্বিতীয় বছৰৰ বৃদ্ধি পাহৰি যায়।' % show(
                    p * (1 + (r1 + r2) / 100)),
                '%s / (1 + %s/100) / (1 + %s/100) = %s' % (show(v), show(r1), show(r2), show(p)))
    if kind == 'ci_growth':
        p, r, t = a
        v = p * (1 + r / 100) ** int(t)
        return ('A population growing at a fixed rate multiplies by one plus the rate every year.',
                'নিৰ্দিষ্ট হাৰে বঢ়া জনসংখ্যা প্ৰতি বছৰে (1 + হাৰ) ৰে পূণ হয়।',
                '%s x (1 + %s/100)^%d = %s' % (show(p), show(r), int(t), show(v)),
                'Adding the two yearly increases to the start (%s) counts the second year on the old base.' % show(
                    p * (1 + 2 * r / 100)),
                'দুয়োটা বছৰৰ বৃদ্ধি আৰম্ভণিতে যোগ কৰিলে (%s) দ্বিতীয় বছৰ পুৰণি ভিত্তিত গণা হয়।' % show(
                    p * (1 + 2 * r / 100)),
                '%s / (1 + %s/100)^%d = %s' % (show(v), show(r), int(t), show(p)))
    raise SystemExit('unknown kind %s' % kind)


def rewrite(text, dec):
    m = RATIO.match(text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        g = gcd(a, b)
        out = '%d:%d' % (a // g, b // g)
        return out, out
    if MONEY.match(text):
        return 'Rs ' + dec, dec + ' টকা'
    if PCT.match(text):
        return dec + '%', dec + ' শতাংশ'
    if PLAIN.match(text):
        return dec, dec
    raise SystemExit('unparsed option %r' % text)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        v = calc(q['_kind'], q['_args'])
        money = key.startswith('Rs ')
        pct = key.endswith('%')
        is_ratio = bool(RATIO.match(key))
        want = show(v)
        if RATIO.match(key):
            a0, b0 = key.split(':')
            if Fraction(int(a0), int(b0)) != v:
                bad.append((i, q['_kind'], key, want))
                continue
        elif abs(float(val(key)) - float(v)) > 0.01:
            bad.append((i, q['_kind'], key, want))
            continue
        for o in q['options']:
            if RATIO.match(o['en']):
                o['en'], o['as'] = rewrite(o['en'], None)
            else:
                o['en'], o['as'] = rewrite(o['en'], show(val(o['en'])))
        if is_ratio:
            a0, b0 = key.split(':')
            g = gcd(int(a0), int(b0))
            expect = '%d:%d' % (int(a0) // g, int(b0) // g)
        else:
            expect = ('Rs ' + want) if money else (want + '%' if pct else want)
        assert q['options'][q['correct']]['en'] == expect, (i, q['options'][q['correct']]['en'], expect)
        texts = [o['en'] for o in q['options']]
        assert len(set(texts)) == 4, (i, texts)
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
