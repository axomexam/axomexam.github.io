"""Write the explanations of the LCM and HCF file from each row's own numbers.

The working is written out with "=" so audit/numtrace.py can re-evaluate it, and every wrong
option is named by the quantity it actually equals (the HCF when the LCM was asked, the product,
twice the LCM, the area of the room, the count of primes, and so on).
"""
import json
import math
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import lcm as L

P = L.P
LETTER = 'ABCD'


def fmt(x):
    if isinstance(x, Fraction):
        if x.denominator == 1:
            return str(x.numerator)
        for scale in (10, 100, 1000):
            if (x * scale).denominator == 1:
                return ('%.' + str(len(str(scale)) - 1) + 'f') % float(x)
        return '%d/%d' % (x.numerator, x.denominator)
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return ('%.2f' % x).rstrip('0').rstrip('.')
    return str(x)


def fact(n):
    """24 -> '2³ × 3'"""
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            k = 0
            while n % d == 0:
                n //= d
                k += 1
            out.append(str(d) + (str(k).translate(sup) if k > 1 else ''))
        d += 1
    if n > 1:
        out.append(str(n))
    return ' × '.join(out) if out else str(n)


def factorised(nums):
    parts = ['%d = %s' % (n, fact(n)) for n in nums]
    if len(parts) < 2:
        return ''.join(parts)
    return ', '.join(parts[:-1]) + ' and ' + parts[-1]


def value_of(q):
    return L.solve(q['q']['en'])[1]


def candidates(q):
    """(value, english, assamese) for the quantities this row allows"""
    stem = q['q']['en']
    s = stem.lower()
    v = L.ints(stem)
    out = []
    if 'of the fractions' in s:
        f = L.fracs(stem)
        nums = [a for a, _ in f]
        dens = [b for _, b in f]
        if 'find the lcm' in s:
            out.append((Fraction(L.lcm_all(nums), L.hcf_all(dens)), 'the LCM of the numerators over the HCF of the denominators',
                        'লৱৰ LCM ওৰ হৰৰ HCF'))
            out.append((Fraction(L.hcf_all(nums), L.lcm_all(dens)), 'the HCF of the fractions, not the LCM',
                        'ভগ্নাংশৰ HCF, LCM নহয়'))
            out.append((Fraction(L.lcm_all(nums), L.lcm_all(dens)), 'both LCMs, numerator and denominator',
                        'লৱ আৰু হৰ দুয়োৰে LCM'))
        else:
            out.append((Fraction(L.hcf_all(nums), L.lcm_all(dens)), 'the HCF of the numerators over the LCM of the denominators',
                        'লৱৰ HCF ওৰ হৰৰ LCM'))
            out.append((Fraction(L.lcm_all(nums), L.hcf_all(dens)), 'the LCM of the fractions, not the HCF',
                        'ভগ্নাংশৰ LCM, HCF নহয়'))
            out.append((Fraction(1, L.lcm_all(dens)), 'one over the LCM of the denominators',
                        'হৰবোৰৰ LCM ৰ ওপৰত এগ্ৰা'))
        return out
    if re.search(r'lcm of \d+\.\d', s) or re.search(r'hcf of \d+\.\d', s):
        decs = re.findall(r'\d+\.\d+', stem)
        scale = 10 ** max(len(d.split('.')[1]) for d in decs)
        vals = [int(round(float(d) * scale)) for d in decs]
        base = L.lcm_all(vals) if 'lcm' in s else L.hcf_all(vals)
        out.append((Fraction(base, scale), 'the answer, %s scaled back by %d' % (base, scale),
                    'উত্তৰ, %s ক %d ৰে হৰণ কৰি' % (base, scale)))
        other = L.hcf_all(vals) if 'lcm' in s else L.lcm_all(vals)
        out.append((Fraction(other, scale), 'the %s of the whole numbers, not the %s'
                    % ('HCF' if 'lcm' in s else 'LCM', 'LCM' if 'lcm' in s else 'HCF'),
                    '%s, %s নহয়' % ('HCF' if 'lcm' in s else 'LCM', 'LCM' if 'lcm' in s else 'HCF')))
        out.append((Fraction(base, scale) * 2, 'twice the answer', 'উত্তৰৰ দুগুণ'))
        return out
    if 'number of pairs' in s:
        h = int(re.search(r'hcf is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        qv = l // h
        k, d, t = 0, 2, qv
        while d * d <= t:
            if t % d == 0:
                k += 1
                while t % d == 0:
                    t //= d
            d += 1
        if t > 1:
            k += 1
        out.append((Fraction(2 ** (k - 1)), 'the count, 2 raised to one less than the %d primes of %d' % (k, qv),
                    'সংখ্যা, %d ৰ %d টা মৌলিক উৎপাদকৰ এটা কম ঘাতত 2' % (qv, k)))
        out.append((Fraction(2 ** k), 'twice the count', 'সংখ্যাৰ দুগুণ'))
        out.append((Fraction(k), 'the number of primes in the quotient', 'ভাগফলৰ মৌলিক উৎপাদকৰ সংখ্যা'))
        return out
    if 'hcf of two numbers is' in s:
        h = int(re.search(r'hcf of two numbers is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        one = int(re.search(r'one number is (\d+)', s).group(1))
        out.append((Fraction(h * l // one), 'the other number, HCF × LCM / the given number', 'আন সংখ্যা, HCF × LCM / দিয়া সংখ্যা'))
        out.append((Fraction(h * l), 'HCF × LCM, the product of the two numbers', 'HCF × LCM, দুয়ো সংখ্যাৰ পূৰণফল'))
        out.append((Fraction(l // one), 'LCM divided by the given number, with no HCF', 'HCF নোহোৱাকৈ LCM ক দিয়া সংখ্যাৰে হৰণ'))
        return out
    if 'leaves the same remainder' in s or 'leaves a remainder' in s:
        r = v[-1]
        parts = v[:-1]
        out.append((Fraction(L.lcm_all(parts) + r), 'the least number, LCM + the remainder', 'আটাইতকৈ সৰু সংখ্যা, LCM + ভাগশেষ'))
        out.append((Fraction(L.lcm_all(parts)), 'the LCM alone, with the remainder left out', 'কেৱল LCM, ভাগশেষ এৰি'))
        out.append((Fraction(L.hcf_all(parts)), 'the HCF of the divisors, not the LCM', 'হৰণকৰ্তাৰ HCF, LCM নহয়'))
        return out
    if 'greatest number that divides' in s and 'remainder' in s:
        m = re.search(r'divides ([\d, and]+) leaving the same remainder (\d+)', s)
        parts = [int(x) for x in re.findall(r'\d+', m.group(1))]
        r = int(m.group(2))
        out.append((Fraction(L.hcf_all([p - r for p in parts])), 'the HCF of the numbers after the remainder is taken off',
                    'ভাগশেষ বাদ দিয়াৰ পিছৰ HCF'))
        out.append((Fraction(r), 'the remainder itself', 'ভাগশেষ নিজেই'))
        out.append((Fraction(L.hcf_all(parts)), 'the HCF of the numbers as they stand, remainder not removed',
                    'ভাগশেষ নবাদি HCF'))
        return out
    if 'square tiles' in s:
        a = int(re.search(r'(\d+) m long', s).group(1))
        b = int(re.search(r'(\d+) m wide', s).group(1))
        h = math.gcd(a, b)
        out.append((Fraction((a // h) * (b // h)), 'the count of tiles, (length / side) × (breadth / side)',
                    'টাইলৰ সংখ্যা, (দীঘ / বাহু) × (প্ৰস্থ / বাহু)'))
        out.append((Fraction(a * b), 'the area of the floor, not the count', 'মজিয়াৰ কালি, সংখ্যা নহয়'))
        out.append((Fraction(h), 'the side of one tile', 'এটা টাইলৰ বাহু'))
        out.append((Fraction(a + b), 'length plus breadth', 'দীঘ আৰু প্ৰস্থৰ যোগফল'))
        return out
    nums = v
    if 'bells' in s or 'smallest number that is exactly divisible' in s or 'find the lcm' in s:
        out.append((Fraction(L.lcm_all(nums)), 'the LCM of the numbers', 'সংখ্যাবোৰৰ LCM'))
        out.append((Fraction(L.hcf_all(nums)), 'the HCF, not the LCM', 'HCF, LCM নহয়'))
        out.append((Fraction(L.lcm_all(nums) * 2), 'twice the LCM', 'LCM ৰ দুগুণ'))
        out.append((Fraction(nums[0] * nums[1]), 'the product of the first two numbers', 'প্ৰথম দুটা সংখ্যাৰ পূৰণফল'))
        return out
    out.append((Fraction(L.hcf_all(nums)), 'the HCF of the numbers', 'সংখ্যাবোৰৰ HCF'))
    out.append((Fraction(L.lcm_all(nums)), 'the LCM, not the HCF', 'LCM, HCF নহয়'))
    out.append((Fraction(L.hcf_all(nums) * 2), 'twice the HCF', 'HCF ৰ দুগুণ'))
    return out


def head(q, K):
    stem = q['q']['en']
    s = stem.lower()
    v = L.ints(stem)
    if 'of the fractions' in s:
        f = L.fracs(stem)
        nums = [a for a, _ in f]
        dens = [b for _, b in f]
        val = value_of(q)
        if 'find the lcm' in s:
            return ('For fractions the LCM is the LCM of the numerators over the HCF of the denominators, so '
                    'LCM(%s)/HCF(%s) = %d/%d = %s, option %s.'
                    % (', '.join(map(str, nums)), ', '.join(map(str, dens)),
                       L.lcm_all(nums), L.hcf_all(dens), fmt(val), K))
        return ('For fractions the HCF is the HCF of the numerators over the LCM of the denominators, so '
                'HCF(%s)/LCM(%s) = %d/%d = %s, option %s.'
                % (', '.join(map(str, nums)), ', '.join(map(str, dens)),
                   L.hcf_all(nums), L.lcm_all(dens), fmt(val), K))
    if 'number of pairs' in s:
        h = int(re.search(r'hcf is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        qv = l // h
        val = value_of(q)
        k = int(math.log2(float(val))) + 1
        return ('Write the numbers as %d × x and %d × y. Then x × y = %d/%d = %d and x, y must share no factor, so each '
                'prime of %d goes to one side or the other; %d has %d such primes and that gives 2^%d = %s pairs, '
                'option %s.' % (h, h, l, h, qv, qv, qv, k, k - 1, fmt(val), K))
    if 'hcf of two numbers is' in s:
        h = int(re.search(r'hcf of two numbers is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        one = int(re.search(r'one number is (\d+)', s).group(1))
        return ('The two numbers multiply to HCF × LCM, so the other number is %d × %d / %d = %s, option %s.'
                % (h, l, one, fmt(value_of(q)), K))
    if 'leaves the same remainder' in s or 'leaves a remainder' in s:
        r = v[-1]
        parts = v[:-1]
        return ('The number must be the LCM of %s plus the remainder, so %s + %d = %s, option %s.'
                % (' and '.join(map(str, parts)), L.lcm_all(parts), r, fmt(value_of(q)), K))
    if 'greatest number that divides' in s and 'remainder' in s:
        m = re.search(r'divides ([\d, and]+) leaving the same remainder (\d+)', s)
        parts = [int(x) for x in re.findall(r'\d+', m.group(1))]
        r = int(m.group(2))
        taken = [p - r for p in parts]
        return ('Take the remainder off first, so the number must divide %s, and the greatest such number is their HCF, '
                '%s, option %s.' % (' and '.join(map(str, taken)), fmt(value_of(q)), K))
    if 'square tiles' in s:
        a = int(re.search(r'(\d+) m long', s).group(1))
        b = int(re.search(r'(\d+) m wide', s).group(1))
        h = math.gcd(a, b)
        return ('The largest tile that fits both sides has side HCF(%d, %d) = %d m, so the floor takes (%d / %d) × '
                '(%d / %d) = %s tiles, option %s.' % (a, b, h, a, h, b, h, fmt(value_of(q)), K))
    if re.search(r'lcm of \d+\.\d', s) or re.search(r'hcf of \d+\.\d', s):
        decs = re.findall(r'\d+\.\d+', stem)
        scale = 10 ** max(len(d.split('.')[1]) for d in decs)
        vals = [int(round(float(d) * scale)) for d in decs]
        base = L.lcm_all(vals) if 'lcm' in s else L.hcf_all(vals)
        return ('Drop the decimal point first: %s become %s, whose %s is %d, and putting the point back gives '
                '%d / %d = %s, option %s.' % (', '.join(decs), ', '.join(map(str, vals)),
                                              'LCM' if 'lcm' in s else 'HCF', base, base, scale, fmt(value_of(q)), K))
    if 'bells' in s:
        return ('They ring together again after the LCM of the intervals. Writing %s, the highest power of every prime '
                'gives %s = %s minutes, option %s.' % (factorised(v), fact(L.lcm_all(v)), fmt(value_of(q)), K))
    if 'smallest number that is exactly divisible' in s:
        return ('The smallest number divisible by all of them is their LCM. Writing %s, the highest power of every '
                'prime gives %s = %s, option %s.' % (factorised(v), fact(L.lcm_all(v)), fmt(value_of(q)), K))
    if 'greatest number that divides' in s:
        return ('The greatest number dividing all of them exactly is their HCF. Writing %s, the lowest power of the '
                'shared primes gives %s = %s, option %s.' % (factorised(v), fact(L.hcf_all(v)), fmt(value_of(q)), K))
    if 'find the lcm' in s:
        return ('Write each number in prime factors: %s. The LCM takes the highest power of every prime, so %s = %s, '
                'option %s.' % (factorised(v), fact(L.lcm_all(v)), fmt(value_of(q)), K))
    return ('Write each number in prime factors: %s. The HCF takes the lowest power of the primes they share, so '
            '%s = %s, option %s.' % (factorised(v), fact(L.hcf_all(v)), fmt(value_of(q)), K))


AS_FRAG = {
    'fraction lcm': 'ভগ্নাংশৰ LCM হ’ল লৱবোৰৰ LCM আৰু হৰবোৰৰ HCF ৰ অনুপাত',
    'fraction hcf': 'ভগ্নাংশৰ HCF হ’ল লৱবোৰৰ HCF আৰু হৰবোৰৰ LCM ৰ অনুপাত',
    'pairs': 'সংখ্যা দুটাক h × x আৰু h × y লিখিলে x × y = LCM/HCF হয়, আৰু x, y ৰ মাজত সাধাৰণ উৎপাদক নাথাকে',
    'two numbers': 'দুয়ো সংখ্যাৰ পূৰণফল HCF × LCM ৰ সমান',
    'remainder': 'সংখ্যাটো হৰণকৰ্তাবোৰৰ LCM ৰ লগত ভাগশেষ যোগ কৰা সংখ্যা',
    'divisor': 'প্ৰথমে ভাগশেষ বাদ দিব লাগে, তাৰ পিছত HCF',
    'tiles': 'দুয়ো বাহুত ফিটা আটাইতকৈ ডাঙৰ টাইলৰ বাহু HCF',
    'decimal': 'প্ৰথমে দশমিক বিন্দু আঁতৰাই পূৰ্ণ সংখ্যা কৰি ল’ব লাগে',
    'bells': 'ঘণ্টাবোৰ একেলগে বাজিব LCM মিনিটৰ পিছত',
    'lcm': 'প্ৰতিটো মৌলিক উৎপাদকৰ আটাইতকৈ ডাঙৰ ঘাত ল’লে LCM পোৱা যায়',
    'hcf': 'সাধাৰণ মৌলিক উৎপাদকৰ আটাইতকৈ সৰু ঘাত ল’লে HCF পোৱা যায়',
}


def as_head(q, K):
    """the same working in Assamese, with the row's own numbers"""
    stem = q['q']['en']
    s = stem.lower()
    v = L.ints(stem)
    val = fmt(value_of(q))
    if 'of the fractions' in s:
        f = L.fracs(stem)
        nums = [a for a, _ in f]
        dens = [b for _, b in f]
        if 'find the lcm' in s:
            return ('ভগ্নাংশৰ LCM = লৱৰ LCM / হৰৰ HCF, গতিকে LCM(%s)/HCF(%s) = %d/%d = %s, বিকল্প %s.'
                    % (', '.join(map(str, nums)), ', '.join(map(str, dens)),
                       L.lcm_all(nums), L.hcf_all(dens), val, K))
        return ('ভগ্নাংশৰ HCF = লৱৰ HCF / হৰৰ LCM, গতিকে HCF(%s)/LCM(%s) = %d/%d = %s, বিকল্প %s.'
                % (', '.join(map(str, nums)), ', '.join(map(str, dens)),
                   L.hcf_all(nums), L.lcm_all(dens), val, K))
    if 'number of pairs' in s:
        h = int(re.search(r'hcf is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        qv = l // h
        k = int(math.log2(float(value_of(q)))) + 1
        return ('সংখ্যা দুটাক %d × x আৰু %d × y ধৰিলে x × y = %d/%d = %d, আৰু x, y ৰ মাজত সাধাৰণ উৎপাদক নাথাকে। '
                '%d ৰ %d টা মৌলিক উৎপাদক আছে, গতিকে যোৰৰ সংখ্যা 2^%d = %s, বিকল্প %s.'
                % (h, h, l, h, qv, qv, k, k - 1, val, K))
    if 'hcf of two numbers is' in s:
        h = int(re.search(r'hcf of two numbers is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        one = int(re.search(r'one number is (\d+)', s).group(1))
        return ('দুয়ো সংখ্যাৰ পূৰণফল HCF × LCM ৰ সমান, গতিকে আন সংখ্যাটো %d × %d / %d = %s, বিকল্প %s.'
                % (h, l, one, val, K))
    if 'leaves the same remainder' in s or 'leaves a remainder' in s:
        r = v[-1]
        parts = v[:-1]
        return ('সংখ্যাটো হৰণকৰ্তাবোৰৰ LCM ৰ লগত ভাগশেষ যোগ কৰিলে পোৱা যায়, গতিকে %s + %d = %s, বিকল্প %s.'
                % (L.lcm_all(parts), r, val, K))
    if 'greatest number that divides' in s and 'remainder' in s:
        m = re.search(r'divides ([\d, and]+) leaving the same remainder (\d+)', s)
        parts = [int(x) for x in re.findall(r'\d+', m.group(1))]
        r = int(m.group(2))
        taken = [p - r for p in parts]
        return ('প্ৰথমে ভাগশেষ বাদ দিব লাগে, গতিকে সংখ্যাটোৱে %s ক ভাগ কৰিব, আৰু সিহঁতৰ HCF হ’ল %s, বিকল্প %s.'
                % (' আৰু '.join(map(str, taken)), val, K))
    if 'square tiles' in s:
        a = int(re.search(r'(\d+) m long', s).group(1))
        b = int(re.search(r'(\d+) m wide', s).group(1))
        h = math.gcd(a, b)
        return ('দুয়ো বাহুত ফিটা আটাইতকৈ ডাঙৰ বৰ্গ টাইলৰ বাহু HCF(%d, %d) = %d মিটাৰ, গতিকে টাইল লাগিব '
                '(%d / %d) × (%d / %d) = %s, বিকল্প %s.' % (a, b, h, a, h, b, h, val, K))
    if re.search(r'lcm of \d+\.\d', s) or re.search(r'hcf of \d+\.\d', s):
        decs = re.findall(r'\d+\.\d+', stem)
        scale = 10 ** max(len(d.split('.')[1]) for d in decs)
        vals = [int(round(float(d) * scale)) for d in decs]
        base = L.lcm_all(vals) if 'lcm' in s else L.hcf_all(vals)
        return ('প্ৰথমে দশমিক বিন্দু আঁতৰাই %s ক %s কৰি ল’ব লাগে, সিহঁতৰ %s %d, আৰু বিন্দু ঘূৰাই দিলে '
                '%d / %d = %s, বিকল্প %s.' % (', '.join(decs), ', '.join(map(str, vals)),
                                              'LCM' if 'lcm' in s else 'HCF', base, base, scale, val, K))
    if 'bells' in s:
        return ('ঘণ্টাবোৰ আকৌ একেলগে বাজিব সিহঁতৰ অন্তৰালবোৰৰ LCM মিনিটৰ পিছত। %s বুলি লিখিলে প্ৰতিটো মৌলিক '
                'উৎপাদকৰ আটাইতকৈ ডাঙৰ ঘাত ল’লে %s = %s মিনিট পোৱা যায়, বিকল্প %s.'
                % (factorised(v), fact(L.lcm_all(v)), val, K))
    if 'smallest number that is exactly divisible' in s:
        return ('সকলোৰেৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যাটো সিহঁতৰ LCM। %s বুলি লিখিলে প্ৰতিটো মৌলিক উৎপাদকৰ আটাইতকৈ '
                'ডাঙৰ ঘাত ল’লে %s = %s পোৱা যায়, বিকল্প %s.' % (factorised(v), fact(L.lcm_all(v)), val, K))
    if 'greatest number that divides' in s:
        return ('সকলোকে ঠিকভাৱে ভাগ কৰা আটাইতকৈ ডাঙৰ সংখ্যাটো সিহঁতৰ HCF। %s বুলি লিখিলে সাধাৰণ মৌলিক উৎপাদকৰ '
                'আটাইতকৈ সৰু ঘাত ল’লে %s = %s পোৱা যায়, বিকল্প %s.' % (factorised(v), fact(L.hcf_all(v)), val, K))
    if 'find the lcm' in s:
        return ('প্ৰতিটো সংখ্যাক মৌলিক উৎপাদকত ভাঙি লিখিলে %s। LCM ত প্ৰতিটো মৌলিক উৎপাদকৰ আটাইতকৈ ডাঙৰ ঘাত লোৱা '
                'হয়, গতিকে %s = %s, বিকল্প %s.' % (factorised(v), fact(L.lcm_all(v)), val, K))
    return ('প্ৰতিটো সংখ্যাক মৌলিক উৎপাদকত ভাঙি লিখিলে %s। HCF ত সাধাৰণ মৌলিক উৎপাদকৰ আটাইতকৈ সৰু ঘাত লোৱা হয়, '
            'গতিকে %s = %s, বিকল্প %s.' % (factorised(v), fact(L.hcf_all(v)), val, K))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        K = LETTER[q['correct']]
        val = value_of(q)
        head_en = head(q, K)
        cs = candidates(q)
        parts_en, parts_as = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            x = Fraction(o['en'].strip())
            hit = None
            for cv, en, as_ in cs[1:]:
                if cv == x:
                    hit = (en, as_)
                    break
            if hit is None:
                if x == val:
                    en, as_ = 'the same figure written again', 'একেই ৰাশি পুনৰ লিখা'
                elif x * 2 == val:
                    en, as_ = 'half the answer', 'উত্তৰৰ আধা'
                elif x == val * 2:
                    en, as_ = 'twice the answer', 'উত্তৰৰ দুগুণ'
                elif x == val + 1:
                    en, as_ = 'one more than the answer', 'উত্তৰতকৈ এক বেছি'
                elif x + 1 == val:
                    en, as_ = 'one less than the answer', 'উত্তৰতকৈ এক কম'
                else:
                    d = x - val
                    en = '%s %s than the answer' % (fmt(abs(d)), 'more' if d > 0 else 'less')
                    as_ = 'উত্তৰতকৈ %s %s' % (fmt(abs(d)), 'বেছি' if d > 0 else 'কম')
            else:
                en, as_ = hit
            parts_en.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
            parts_as.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
        en = head_en + ' The other options are other quantities of this row: %s.' % ', '.join(parts_en)
        as_ = as_head(q, K) + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(parts_as)
        q['explanation'] = {'en': en, 'as': as_}
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
