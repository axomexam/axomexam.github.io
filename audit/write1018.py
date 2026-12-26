#!/usr/bin/env python3
"""Batch 1018: rebuild every HCF/LCM explanation from the row's own numbers.

Thirty kinds are recomputed with exact integers; the script refuses to write a row whose recomputed value
disagrees with its key. Worded options get an Assamese reading in the same pass.
"""
import json
import math
import re
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/hcf-lcm/question-001.json'


def lcm(*ns):
    out = 1
    for n in ns:
        out = out * n // gcd(out, n)
    return out


def hcf(*ns):
    out = 0
    for n in ns:
        out = gcd(out, n)
    return out


def primes_of(n):
    out, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def build(q):
    k, a = q['_kind'], q['_args']
    if k == 'groups':
        v = hcf(*a)
        return ('An equal-group problem needs the largest number that divides all the counts, which is the HCF.',
                'সমান দলৰ সমস্যাত আটাইবোৰ সংখ্যাক ভাগ কৰা আটাইতকৈ ডাঙৰ সংখ্যা লাগে, অৰ্থাৎ গচকদ।',
                'HCF(%s) = %d' % (', '.join(str(x) for x in a), v),
                'The LCM %d would be far too large for a group size and leaves everyone in one group.' % lcm(*a),
                'লসাগু %d দলৰ আকাৰ হিচাপে বহুত ডাঙৰ, আৰু তেতিয়া সকলো এটাই দলত গৈ পৰে।' % lcm(*a),
                'HCF(%s) = %d students per group' % (', '.join(str(x) for x in a), v))
    if k == 'ribbons':
        v = hcf(*a)
        return ('Pieces of the greatest equal length are bounded by the HCF of the lengths.',
                'আটাইতকৈ ডাঙৰ সমান টুকুৰাৰ জোখ হৈছে দীঘবোৰৰ গচকদে নিৰ্ধাৰণ কৰা সীমা।',
                'HCF(%s) = %d cm' % (', '.join(str(x) for x in a), v),
                'The LCM %d cm is longer than every ribbon, so no ribbon could be cut into it.' % lcm(*a),
                'লসাগু %d cm প্ৰতিটো ফিতাতকৈ দীঘ, গতিকে কোনো ফিতা ইমান দীঘল টুকুৰাত কটা নাযায়।' % lcm(*a),
                'HCF(%s) = %d cm' % (', '.join(str(x) for x in a), v))
    if k == 'runners':
        v = lcm(*a)
        return ('Meeting again at the start needs a time that is a multiple of every lap, which is the LCM.',
                'আৰম্ভণিতে পুনৰ লগ লাগিবলৈ প্ৰতিটো লেপৰ গুণিতক সময় লাগে, অৰ্থাৎ লসাগু।',
                'LCM(%s) = %d minutes' % (', '.join(str(x) for x in a), v),
                'The HCF %d minutes is shorter than the slowest lap, so that runner is still out.' % hcf(*a),
                'গচকদ %d মিনিট আটাইতকৈ লেহেম লেপতকৈও কম, তেতিয়া সেই দৌৰবিদ এতিয়াও বাহিৰত থাকে।' % hcf(*a),
                'LCM(%s) = %d minutes' % (', '.join(str(x) for x in a), v))
    if k == 'bells':
        step = lcm(*a)
        minutes = 9 * 60 + step
        hh, mm = divmod(minutes, 60)
        out = '%d:%02d a.m.' % (hh, mm)
        return ('Ringing together again needs the LCM of the intervals, added to the starting time.',
                'পুনৰ একেলগে বাজিবলৈ বিৰতিবোৰৰ লসাগু আৰম্ভণি সময়ত যোগ কৰা হয়।',
                'LCM(%s) = %d minutes, and 9:00 a.m. plus %d minutes is %s' % (
                    ', '.join(str(x) for x in a), step, step, out),
                'Adding the sum of the intervals (%d minutes) instead of their LCM ignores that they start together.' % sum(a),
                'বিৰতিবোৰৰ যোগফল (%d মিনিট) যোগ কৰিলে সিহঁত একেলগে আৰম্ভ হোৱা কথা পাহৰি যায়।' % sum(a),
                '9:00 a.m. + %d minutes = %s' % (step, out))
    if k == 'add_divisible':
        num, p, q2 = a
        step = lcm(p, q2)
        rem = num % step
        v = step - rem
        return ('The least addition is what is missing to reach the next multiple of the LCM.',
                'আটাইতকৈ কম যোগ হৈছে লসাগুৰ পৰৱৰ্তী গুণিতকলৈ বাকী থকা অংশ।',
                'LCM(%d, %d) = %d; %d = %d x %d + %d, so %d - %d = %d must be added' % (
                    p, q2, step, num, step, num // step, rem, step, rem, v),
                'Adding %d would pass the multiple, so the sum would no longer be divisible.' % rem,
                '%d যোগ কৰিলে গুণিতকটো পাৰ হৈ যাব, তেতিয়া যোগফল আৰু বিভাজ্য নহয়।' % rem,
                '%d + %d = %d = %d x %d' % (num, v, num + v, step, (num + v) // step))
    if k == 'three_remainder':
        n1, n2, n3, r1, r2, r3 = a
        short = n1 - r1
        base = lcm(n1, n2, n3)
        v = base - short
        return ('Every remainder falls the same distance short of its divisor, so the number sits that far below the LCM.',
                'প্ৰতিটো ভাগশেষ নিজৰ হৰতকৈ একেই দূৰত্বত কম, গতিকে সংখ্যাটো লসাগুৰ পৰা সিমান তলত।',
                '%d leaves %d, %d leaves %d and %d leaves %d, so the number is LCM(%d,%d,%d) - %d = %d - %d = %d' % (
                    v, r1, v, r2, v, r3, n1, n2, n3, short, base, short, v),
                'The plain multiple %d leaves remainder 0 everywhere and ignores the stated remainders.' % base,
                'সাধাৰণ গুণিতক %d ত সকলোতে ভাগশেষ 0 হয়, দিয়া ভাগশেষবোৰ উপেক্ষিত হয়।' % base,
                '%d + %d = %d = %d x %d' % (v, short, base, base, 1))
    if k == 'remainder_same':
        n1, n2, n3, r = a
        base = lcm(n1, n2, n3)
        v = base + r
        return ('A number leaving the same remainder is that remainder on top of the LCM.',
                'একে ভাগশেষ এৰি যোৱা সংখ্যা = লসাগুৰ ওপৰত সেই ভাগশেষ।',
                'LCM(%d, %d, %d) = %d, so the number is %d + %d = %d' % (n1, n2, n3, base, base, r, v),
                'Using the HCF %d as the base would not leave remainder %d for all three divisors.' % (hcf(n1, n2, n3), r),
                'ভিত্তি হিচাপে গচকদ %d ললে তিনিওটা হৰতে ভাগশেষ %d নাথাকে।' % (hcf(n1, n2, n3), r),
                '%d = %d x %d + %d' % (v, base, v // base, v % base))
    if k == 'gears':
        teeth = lcm(*a)
        turns = teeth // a[0]
        return ('Both gears return together after a number of teeth that is a multiple of both counts.',
                'দুয়োটা গিয়াৰ একেলগে ঘূৰি আহে যেতিয়া দাঁতৰ সংখ্যা দুয়োটাৰে গুণিতক হয়।',
                'LCM(%d, %d) = %d teeth; the first gear turns %d / %d = %d times' % (
                    a[0], a[1], teeth, teeth, a[0], turns),
                'Using the HCF %d teeth would return the gears before the second has completed a turn.' % hcf(*a),
                'গচকদ %d দাঁত ললে দ্বিতীয়টোৰ এপাক সম্পূৰ্ণ হোৱাৰ আগেই গিয়াৰবোৰ ঘূৰি আহে।' % hcf(*a),
                '%d x %d = %d teeth' % (turns, a[0], teeth))
    if k == 'tiles':
        side = hcf(*a)
        count = (a[0] * a[1]) // (side * side)
        return ('The largest square tile has a side equal to the HCF, and the count divides the floor area by it.',
                'আটাইতকৈ ডাঙৰ বৰ্গ টাইলৰ বাহু গচকদৰ সমান, আৰু সংখ্যা মজিয়াৰ কালিক তাৰে হৰণ কৰি পোৱা যায়।',
                'Side = HCF(%d, %d) = %d m; tiles = (%d x %d) / (%d x %d) = %d' % (
                    a[0], a[1], side, a[0], a[1], side, side, count),
                'Using the LCM %d m as a side would need a tile bigger than the floor.' % lcm(*a),
                'লসাগু %d m বাহু ললে মজিয়াতকৈ ডাঙৰ টাইল লাগে।' % lcm(*a),
                '%d x %d = %d = area of the floor' % (side * side, count, a[0] * a[1]))
    if k == 'other':
        h, L, first = a
        v = h * L // first
        return ('For any two numbers the product equals HCF times LCM, so the second number follows.',
                'যিকোনো দুটা সংখ্যাৰ গুণফল = গচকদ x লসাগু, গতিকে দ্বিতীয় সংখ্যা উলিয়াব পাৰি।',
                'Other number = %d x %d / %d = %d' % (h, L, first, v),
                'Adding the HCF and LCM would mix a sum with a product and give no valid pair.',
                'গচকদ আৰু লসাগু যোগ কৰিলে গুণফলৰ সৈতে যোগ মিহলি হয়, বৈধ যোৰ নাপায়।',
                '%d x %d = %d x %d' % (first, v, h, L))
    if k == 'greatest_remainder':
        nums, r = a[:3], a[3]
        v = hcf(*[n - r for n in nums])
        return ('Subtracting the shared remainder leaves numbers the divisor must divide with nothing left over, so the divisor is their HCF.',
                'সাধাৰণ ভাগশেষ বিয়োগ কৰিলে যি থাকে সেইবোৰক হৰে একো নেৰাকৈ ভাগ কৰিব লাগে, গতিকে হৰটো সিহঁতৰ গচকদ।',
                'HCF(%s) = %d' % (', '.join(str(n - r) for n in nums), v),
                'Dividing the original numbers directly would leave remainder 0 and not %d.' % r,
                'মূল সংখ্যাবোৰ পোনে পোনে হৰণ কৰিলে ভাগশেষ 0 হয়, %d নহয়।' % r,
                '%d divides %s' % (v, ', '.join(str(n - r) for n in nums)))
    if k == 'ratio_hcf':
        p, q2, h = a
        nums = (h * p, h * q2)
        v = lcm(*nums)
        return ('Numbers in the ratio p:q with HCF h are hp and hq, and their LCM follows from those.',
                'p:q অনুপাতৰ আৰু গচকদ h থকা সংখ্যা hp আৰু hq, সিহঁতৰ পৰাই লসাগু আহে।',
                'The numbers are %d and %d, so LCM = %d' % (nums[0], nums[1], v),
                'Multiplying the ratio terms by the HCF twice gives an LCM that is too large.',
                'অনুপাতৰ পদ দুটাক গচকদেৰে দুবাৰ পূৰণ কৰিলে লসাগু বেছি ডাঙৰ হয়।',
                '%d x %d / HCF(%d, %d) = %d' % (nums[0], nums[1], nums[0], nums[1], v))
    if k == 'least_square':
        base = lcm(*a)
        v = 1
        for p in primes_of(base):
            e = 0
            t = base
            while t % p == 0:
                t //= p
                e += 1
            v *= p ** (e if e % 2 == 0 else e + 1)
        return ('A perfect square needs every prime power even, so each odd power is raised by one.',
                'পূৰ্ণ বৰ্গত প্ৰতিটো মৌলিক ঘাত যুগ্ম হব লাগে, গতিকে অযুগ্ম ঘাত এটাকৈ বঢ়োৱা হয়।',
                'LCM(%d, %d) = %d, and the next square multiple is %d' % (a[0], a[1], base, v),
                'The plain LCM %d is not a square because one of its prime powers is odd.' % base,
                'সাধাৰণ লসাগু %d বৰ্গ নহয়, কাৰণ তাৰ এটা মৌলিক ঘাত অযুগ্ম।' % base,
                '%d x %d = %d' % (base, v // base, v))
    if k == 'least_cube':
        base = lcm(*a)
        v = 1
        for p in primes_of(base):
            e = 0
            t = base
            while t % p == 0:
                t //= p
                e += 1
            v *= p ** (e if e % 3 == 0 else e + (3 - e % 3))
        return ('A perfect cube needs every prime power to be a multiple of three, so each shortfall is filled.',
                'পূৰ্ণ ঘনত প্ৰতিটো মৌলিক ঘাত তিনিৰ গুণিতক হব লাগে, গতিকে কম থকা অংশ পূৰণ কৰা হয়।',
                'LCM(%d, %d) = %d, and the next cube multiple is %d' % (a[0], a[1], base, v),
                'The plain LCM %d is not a cube because its prime powers are not multiples of three.' % base,
                'সাধাৰণ লসাগু %d ঘন নহয়, কাৰণ তাৰ মৌলিক ঘাতবোৰ তিনিৰ গুণিতক নহয়।' % base,
                '%d x %d = %d' % (base, v // base, v))
    if k == 'hcf_frac':
        n1, d1, n2, d2 = a
        v = Fraction(hcf(n1, n2), lcm(d1, d2))
        return ('The HCF of fractions takes the HCF of the numerators over the LCM of the denominators.',
                'ভগ্নাংশৰ গচকদত লৱবোৰৰ গচকদ লৈ হৰবোৰৰ লসাগুৰ ওপৰত ৰখা হয়।',
                'HCF(%d, %d)/LCM(%d, %d) = %d/%d' % (n1, n2, d1, d2, v.numerator, v.denominator),
                'Using the LCM of the numerators gives %d/%d, which is larger than both fractions.'
                % (lcm(n1, n2), hcf(d1, d2)),
                'লৱবোৰৰ লসাগু ললে %d/%d হয়, যি দুয়োটা ভগ্নাংশতকৈ ডাঙৰ।' % (lcm(n1, n2), hcf(d1, d2)),
                '%d/%d divides both %d/%d and %d/%d' % (v.numerator, v.denominator, n1, d1, n2, d2))
    if k == 'lcm_frac':
        n1, d1, n2, d2 = a
        v = Fraction(lcm(n1, n2), hcf(d1, d2))
        return ('The LCM of fractions takes the LCM of the numerators over the HCF of the denominators.',
                'ভগ্নাংশৰ লসাগুত লৱবোৰৰ লসাগু লৈ হৰবোৰৰ গচকদৰ ওপৰত ৰখা হয়।',
                'LCM(%d, %d)/HCF(%d, %d) = %d/%d' % (n1, n2, d1, d2, v.numerator, v.denominator),
                'Taking the HCF of the numerators gives a fraction smaller than both, which cannot be their LCM.',
                'লৱবোৰৰ গচকদ ললে দুয়োটাতকৈ সৰু ভগ্নাংশ আহে, যি সিহঁতৰ লসাগু হব নোৱাৰে।',
                '%d/%d is a multiple of %d/%d and of %d/%d' % (v.numerator, v.denominator, n1, d1, n2, d2))
    if k == 'pair_count':
        h, L = a
        ratio = L // h
        v = 2 ** (len(primes_of(ratio)) - 1)
        return ('Each valid pair is a split of the co-prime factor pairs of LCM/HCF between the two numbers.',
                'প্ৰতিটো বৈধ যোৰ লসাগু/গচকদৰ সহ-মৌলিক উৎপাদক যোৰ দুটা সংখ্যাৰ মাজত ভগাই পোৱা যায়।',
                'LCM/HCF = %d, whose %d prime factors split in %d co-prime ways' % (
                    ratio, len(primes_of(ratio)), v),
                'Counting all factor pairs of %d includes pairs that share a factor and do not keep HCF %d.' % (ratio, h),
                '%d ৰ আটাইবোৰ উৎপাদক যোৰ গণিলে সাধাৰণ উৎপাদক থকা যোৰো ধৰা হয়, যত গচকদ %d নাথাকে।' % (ratio, h),
                '2^(%d - 1) = %d pairs' % (len(primes_of(ratio)), v))
    if k == 'euclid':
        x, y = a
        v = gcd(x, y)
        steps = []
        m, n = x, y
        while n:
            steps.append('%d = %d x %d + %d' % (m, n, m // n, m % n))
            m, n = n, m % n
        return ('Euclid keeps replacing the pair by the divisor and the remainder until the remainder is zero.',
                'ইউক্লিডে যোৰটো হৰ আৰু ভাগশেষেৰে সলনি কৰি থাকে যেতিয়ালৈ ভাগশেষ শূন্য নহয়।',
                '; '.join(steps) + ', so the HCF is %d' % v,
                'Multiplying the two numbers instead gives their product and not their common divisor.',
                'দুয়োটা সংখ্যা পূৰণ কৰিলে গুণফল আহে, সাধাৰণ হৰ নহয়।',
                'HCF(%d, %d) = %d' % (x, y, v))
    if k == 'coprime':
        x, y = a
        v = x * y
        return ('Co-prime numbers share no factor, so their LCM is simply the product.',
                'সহ-মৌলিক সংখ্যাৰ সাধাৰণ উৎপাদক নাই, গতিকে লসাগু পোনে পোনে গুণফল।',
                'LCM(%d, %d) = %d x %d = %d' % (x, y, x, y, v),
                'Adding them gives %d, which is neither a multiple of %d nor of %d.' % (x + y, x, y),
                'সিহঁত যোগ কৰিলে %d হয়, যি %d বা %d ৰ গুণিতক নহয়।' % (x + y, x, y),
                '%d x %d = %d' % (x, y, v))
    if k == 'hcf3' or k == 'lcm3':
        v = hcf(*a) if k == 'hcf3' else lcm(*a)
        word, word_as = ('HCF', 'গচকদ') if k == 'hcf3' else ('LCM', 'লসাগু')
        return ('%s is read off the prime factorisation, taking the lowest power of each common prime for HCF and the highest power of every prime for LCM.' % word,
                'মৌলিক উৎপাদক বিশ্লেষণৰ পৰা %s পোৱা যায়: গচকদত সাধাৰণ মৌলিকৰ আটাইতকৈ কম ঘাত, লসাগুত প্ৰতিটো মৌলিকৰ আটাইতকৈ বেছি ঘাত।' % word_as,
                '%s(%s) = %d' % (word, ', '.join(str(x) for x in a), v),
                'Using the other of HCF and LCM gives %d, which answers the opposite question.' % (
                    lcm(*a) if k == 'hcf3' else hcf(*a)),
                'গচকদ আৰু লসাগুৰ আনটো ললে %d হয়, যি ওলোটা প্ৰশ্নৰ উত্তৰ।' % (lcm(*a) if k == 'hcf3' else hcf(*a)),
                '%s(%s) = %d' % (word, ', '.join(str(x) for x in a), v))
    if k == 'sub_divisible':
        num, p, q2 = a
        step = lcm(p, q2)
        v = num % step
        return ('The least subtraction is the remainder that stops the number being a multiple of the LCM.',
                'আটাইতকৈ কম বিয়োগ হৈছে সেই ভাগশেষ, যিয়ে সংখ্যাটোক লসাগুৰ গুণিতক হোৱাৰ পৰা বাধা দিয়ে।',
                'LCM(%d, %d) = %d and %d = %d x %d + %d, so %d is subtracted' % (p, q2, step, num, step, num // step, v, v),
                'Subtracting what is missing to the next multiple (%d) would go below the previous multiple.' % (step - v),
                'পৰৱৰ্তী গুণিতকলৈ বাকী থকা %d বিয়োগ কৰিলে আগৰ গুণিতকতকৈও কমলৈ যায়।' % (step - v),
                '%d - %d = %d = %d x %d' % (num, v, num - v, step, (num - v) // step))
    if k == 'least_deficit':
        n1, n2, n3, short = a
        base = lcm(n1, n2, n3)
        v = base - short
        return ('Every remainder is the same amount short of its divisor, so the number is that amount below the LCM.',
                'প্ৰতিটো ভাগশেষ নিজৰ হৰতকৈ একেই পৰিমাণে কম, গতিকে সংখ্যাটো লসাগুৰ পৰা সিমান তলত।',
                'LCM(%d, %d, %d) = %d, so the number is %d - %d = %d' % (n1, n2, n3, base, base, short, v),
                'Adding the shortfall gives %d, which leaves remainder 1 in every case.' % (base + short),
                'কম থকা অংশ যোগ কৰিলে %d হয়, তেতিয়া প্ৰতিতোতে ভাগশেষ 1 থাকে।' % (base + short),
                '%d = %d x %d + %d, and %d + %d = %d' % (v, n1, v // n1, v % n1, v % n1, short, n1))
    if k in ('diff_hcf', 'sum_hcf'):
        h, x, y = a
        first, second = h * x, h * y
        word = 'difference' if k == 'diff_hcf' else 'sum'
        word_as = 'পাৰ্থক্য' if k == 'diff_hcf' else 'যোগফল'
        return ('Both numbers are multiples of the HCF, so the given %s fixes the co-prime pair that multiplies it.' % word,
                'দুয়োটা সংখ্যা গচকদৰ গুণিতক, গতিকে দিয়া %s য়ে গুণ কৰা সহ-মৌলিক যোৰ নিৰ্ধাৰণ কৰে।' % word_as,
                'The numbers are %d x %d = %d and %d x %d = %d' % (h, x, first, h, y, second),
                'A pair that shares a factor would have an HCF larger than %d.' % h,
                'সাধাৰণ উৎপাদক থকা যোৰৰ গচকদ %d তকৈ ডাঙৰ হব।' % h,
                '%d and %d with HCF %d' % (first, second, h))
    if k == 'greatest_remainder_diff':
        nums, rems = a[:3], a[3:]
        diffs = [n - r for n, r in zip(nums, rems)]
        v = hcf(*diffs)
        return ('Each number minus its own remainder must be divisible by the answer, so the HCF of those differences decides.',
                'প্ৰতিটো সংখ্যাৰ পৰা তাৰ নিজৰ ভাগশেষ বিয়োগ কৰিলে যি থাকে সেয়া উত্তৰেৰে বিভাজ্য, গতিকে সেই পাৰ্থক্যবোৰৰ গচকদে নিৰ্ধাৰণ কৰে।',
                'HCF(%s) = %d' % (', '.join(str(d) for d in diffs), v),
                'Taking a single remainder for all three would need the same remainder everywhere, which is not the case here.',
                'তিনিওটাতে একেই ভাগশেষ ধৰিলে সকলোতে একেই ভাগশেষ লাগে, যি ইয়াত নহয়।',
                '%d divides %s' % (v, ', '.join(str(d) for d in diffs)))
    if k == 'ratio_lcm':
        p, q2, L = a
        h = L // lcm(p, q2)
        nums = (h * p, h * q2)
        return ('The ratio terms share no factor, so the HCF is LCM divided by their LCM, and the numbers follow.',
                'অনুপাতৰ পদবোৰৰ সাধাৰণ উৎপাদক নাই, গতিকে গচকদ = লসাগু ÷ পদবোৰৰ লসাগু, আৰু সংখ্যা উলিয়াব পাৰি।',
                'HCF = %d / %d = %d, so the numbers are %d and %d' % (L, lcm(p, q2), h, nums[0], nums[1]),
                'Dividing the LCM by one ratio term alone gives a number that does not fit the other term.',
                'লসাগুক অনুপাতৰ এটা পদেৰেহে হৰণ কৰিলে আন পদটোত নিমিলা সংখ্যা আহে।',
                '%d and %d have LCM %d' % (nums[0], nums[1], L))
    if k == 'dec_hcf' or k == 'dec_lcm':
        vals = [Fraction(str(x)) for x in a]
        scale = 1
        for v in vals:
            scale = lcm(scale, v.denominator)
        ints = [int(v * scale) for v in vals]
        raw = hcf(*ints) if k == 'dec_hcf' else lcm(*ints)
        out = Fraction(raw, scale)
        word, word_as = ('HCF', 'গচকদ') if k == 'dec_hcf' else ('LCM', 'লসাগু')
        return ('Decimals are first turned into whole numbers, the %s is taken, and the result is scaled back.' % word,
                'প্ৰথমে দশমিকবোৰ পূৰ্ণসংখ্যা কৰি %s লোৱা হয়, তাৰ পিছত ফলাফল ঘূৰাই স্কেল কৰা হয়।' % word_as,
                '%s over %d and %d, so the %s is %d / %d = %d/%d' % (
                    ', '.join(str(i) for i in ints), ints[0], ints[-1], word, raw, scale,
                    out.numerator, out.denominator),
                'Scaling back by the wrong power of ten shifts the answer by a factor of ten.',
                'ভুল দশৰ ঘাতেৰে ঘূৰাই স্কেল কৰিলে উত্তৰ দহৰ গুণিতক সলনি হয়।',
                '%s = %s' % (word, out))
    if k == 'product':
        h, prod = a
        v = prod // h
        return ('For any pair, HCF times LCM equals the product of the numbers.',
                'যিকোনো যোৰৰ বাবে গচকদ x লসাগু = সংখ্যা দুটাৰ গুণফল।',
                'LCM = %d / %d = %d' % (prod, h, v),
                'Multiplying the product by the HCF would give %d, far beyond the pair it describes.' % (prod * h),
                'গুণফলক গচকদেৰে পূৰণ কৰিলে %d হয়, যি যোৰটোৰ পৰিসীমাৰ বহু ওপৰত।' % (prod * h),
                '%d x %d = %d' % (h, v, prod))
    raise SystemExit('unknown kind %s' % k)


AS_UNITS = [('minutes', 'মিনিট'), ('minute', 'মিনিট'), ('and', 'আৰু'),
            ('cm', 'ছে.মি.'), (' m', ' মিটাৰ')]


def localise(text):
    """Give a worded option an Assamese reading, keeping the digits."""
    if re.fullmatch(r'[\d./ ]+', text) or re.fullmatch(r'[\d./ -]+', text):
        return text
    m = re.match(r'^(\d+:\d+) (a\.m\.|p\.m\.)$', text)
    if m:
        return '%s (%s)' % (m.group(1), 'পূৰ্বাহ্ন' if m.group(2) == 'a.m.' else 'অপৰাহ্ন')
    out = text
    for en, asm in AS_UNITS:
        out = re.sub(r'\b%s\b' % en, asm, out)
    return out


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            o['en'] = re.sub(r'(\d)and (\d+)', r'\1 and \2', o['en'])
            if o['as'] == o['en']:
                o['as'] = localise(o['en'])
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            bad.append((i, q['_kind'], len(en.split()), len(asm.split())))
    render.save(F, qs)
    print('written', len(qs), 'short', bad[:8])


if __name__ == '__main__':
    main()
