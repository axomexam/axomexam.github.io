"""Solve and explain the simple-interest rows from their own numbers.

    python3 audit/gen_si.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from math import gcd


def fmt(v):
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = '%.2f' % float(v)
    return s.rstrip('0').rstrip('.') if '.' in s else s


def solve(s):
    t = re.sub(r'(?<=\d),(?=\d)', '', s).replace('\u2019', "'")
    m = re.search(r'A sum (?:of money )?doubles itself in ([\d.]+) years at simple interest', t)
    if m:
        return 'double', (Fr(m.group(1)),)
    m = re.search(r'A sum (?:of money )?becomes ([\d.]+) times of itself in ([\d.]+) years at simple interest', t)
    if m:
        return 'ntimes', (Fr(m.group(1)), Fr(m.group(2)))
    m = re.search(r'The simple interest on ₹?(\d+) for (\d+) years? (\d+) months? at ([\d.]+)% per annum is', t)
    if m:
        return 'ym', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)), Fr(m.group(4)))
    m = re.search(r'The simple interest on a sum at ([\d.]+)% per annum for ([\d.]+) years is (\d+)\. Find the sum', t)
    if m:
        return 'find_sum', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    m = re.search(r'The simple interest on (\d+) for ([\d.]+) years is (\d+)\. Find the rate percent per annum', t)
    if m:
        return 'find_rate', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    m = re.search(r'The simple interest on (\d+) at ([\d.]+)% per annum is (\d+)\. Find the time', t)
    if m:
        return 'find_time', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    m = re.search(r'Find the amount on (\d+) at ([\d.]+)% per annum simple interest for ([\d.]+) years', t)
    if m:
        return 'amount', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    m = re.search(r'A sum of (\d+) is lent in two parts at ([\d.]+)% and ([\d.]+)% per annum for ([\d.]+) years\. If the total simple interest is (\d+), find the part lent at ([\d.]+)%', t)
    if m:
        return 'two_part', tuple(Fr(m.group(i)) for i in range(1, 7))
    m = re.search(r'Find the simple interest on (\d+) if the rate is ([\d.]+)% for the first (\d+) years? and ([\d.]+)% for the next (\d+) years', t)
    if m:
        return 'varying', tuple(Fr(m.group(i)) for i in range(1, 6))
    m = re.search(r'Find the difference between the simple interest on (\d+) at ([\d.]+)% per annum for ([\d.]+) years and for ([\d.]+) years', t)
    if m:
        return 'diff', tuple(Fr(m.group(i)) for i in range(1, 5))
    m = re.search(r'The amount after ([\d.]+) years at ([\d.]+)% per annum simple interest is (\d+)\. Find the principal', t)
    if m:
        return 'from_amount', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    m = re.search(r'Find the simple interest on (\d+) at ([\d.]+)% per annum for ([\d.]+) years', t)
    if m:
        return 'basic', (Fr(m.group(1)), Fr(m.group(2)), Fr(m.group(3)))
    return '?', (s,)


def answer(kind, a):
    if kind == 'double':
        return 100 / a[0]
    if kind == 'ntimes':
        return (a[0] - 1) * 100 / a[1]
    if kind == 'ym':
        P, y, mth, r = a
        return P * r * (y + mth / 12) / 100
    if kind == 'find_sum':
        r, t, I = a
        return I * 100 / (r * t)
    if kind == 'find_rate':
        P, t, I = a
        return I * 100 / (P * t)
    if kind == 'find_time':
        P, r, I = a
        return I * 100 / (P * r)
    if kind == 'amount':
        P, r, t = a
        return P * (1 + r * t / 100)
    if kind == 'two_part':
        S, r1, r2, t, I, rq = a
        return (I - r2 * t * S / 100) / ((r1 - r2) * t / 100)
    if kind == 'varying':
        P, r1, t1, r2, t2 = a
        return P * (r1 * t1 + r2 * t2) / 100
    if kind == 'diff':
        P, r, t1, t2 = a
        return P * r * (t1 - t2) / 100
    if kind == 'from_amount':
        t, r, A = a
        return A * 100 / (100 + r * t)
    if kind == 'basic':
        P, r, t = a
        return P * r * t / 100
    return None


def text_of(kind, a, ans):
    if kind == 'double':
        return ('Doubling means the interest earned over the whole period equals the sum itself, so 100 = r x %s and '
                'r = 100/%s = %s per cent a year.' % (fmt(a[0]), fmt(a[0]), fmt(ans)))
    if kind == 'ntimes':
        return ('Becoming %s times means the interest is %s - 1 = %s times the sum, so %s x 100 = r x %s and r = '
                '%s per cent a year.' % (fmt(a[0]), fmt(a[0]), fmt(a[0] - 1), fmt(a[0] - 1), fmt(a[1]), fmt(ans)))
    if kind == 'ym':
        P, y, mth, r = a
        return ('The time has to be in years, so %s years %s months is %s years. Simple interest is P x r x t/100 = '
                '%s x %s x %s/100 = %s.' % (fmt(y), fmt(mth), fmt(y + mth / 12), P, fmt(r), fmt(y + mth / 12), fmt(ans)))
    if kind == 'find_sum':
        r, t, I = a
        return ('Simple interest is P x r x t/100, so the sum is 100 x I/(r x t) = 100 x %s/(%s x %s) = %s.' % (
            I, fmt(r), fmt(t), fmt(ans)))
    if kind == 'find_rate':
        P, t, I = a
        return ('Rearranging SI = P x r x t/100 for the rate gives r = 100 x I/(P x t) = 100 x %s/(%s x %s) = %s per '
                'cent a year.' % (I, P, fmt(t), fmt(ans)))
    if kind == 'find_time':
        P, r, I = a
        return ('Rearranging SI = P x r x t/100 for the time gives t = 100 x I/(P x r) = 100 x %s/(%s x %s) = %s years.'
                % (I, P, fmt(r), fmt(ans)))
    if kind == 'amount':
        P, r, t = a
        return ('The amount is the sum plus the interest, and the interest is %s x %s x %s/100 = %s, so the amount is '
                '%s + %s = %s.' % (P, fmt(r), fmt(t), fmt(P * r * t / 100), P, fmt(P * r * t / 100), fmt(ans)))
    if kind == 'two_part':
        S, r1, r2, t, I, rq = a
        return ('Let x be the part at %s per cent and %s - x the part at %s per cent. The interest is '
                '%s x %s x %s/100 + %s x %s x %s/100 = %s, which gives x = %s.' % (
                    fmt(r1), S, fmt(r2), 'x', fmt(r1), fmt(t), '(%s - x)' % S, fmt(r2), fmt(t), I, fmt(ans)))
    if kind == 'varying':
        P, r1, t1, r2, t2 = a
        return ('Each stretch is charged on the same sum, so the two interests simply add: %s x %s x %s/100 + %s x %s '
                'x %s/100 = %s + %s = %s.' % (P, fmt(r1), fmt(t1), P, fmt(r2), fmt(t2),
                                              fmt(P * r1 * t1 / 100), fmt(P * r2 * t2 / 100), fmt(ans)))
    if kind == 'diff':
        P, r, t1, t2 = a
        return ('Both interests use the same sum and rate, so only the extra %s years differ: %s x %s x %s/100 = %s.'
                % (fmt(t1 - t2), P, fmt(r), fmt(t1 - t2), fmt(ans)))
    if kind == 'from_amount':
        t, r, A = a
        return ('The amount is the sum plus its interest, so A = P x (1 + r x t/100) = P x %s. Hence P = %s/%s = %s.'
                % (fmt(1 + r * t / 100), A, fmt(1 + r * t / 100), fmt(ans)))
    if kind == 'basic':
        P, r, t = a
        return ('Simple interest is P x r x t/100, and here that is %s x %s x %s/100 = %s.' % (P, fmt(r), fmt(t), fmt(ans)))
    return ''


def check_of(kind, a, ans):
    if kind == 'double':
        return 'Check: %s per cent a year on 100 gives %s in %s years, exactly the sum itself.' % (
            fmt(ans), fmt(a[0] * ans), fmt(a[0]))
    if kind == 'ntimes':
        return 'Check: %s per cent a year on 100 gives %s in %s years, so the sum grows to %s.' % (
            fmt(ans), fmt(a[1] * ans), fmt(a[1]), fmt(100 + a[1] * ans))
    if kind == 'ym':
        P, y, mth, r = a
        return 'Check: %s x %s x %s/100 = %s, the interest the key gives.' % (P, fmt(r), fmt(y + mth / 12), fmt(ans))
    if kind == 'find_sum':
        r, t, I = a
        return 'Check: %s x %s x %s/100 = %s, the interest the stem gives.' % (fmt(ans), fmt(r), fmt(t), I)
    if kind == 'find_rate':
        P, t, I = a
        return 'Check: %s x %s x %s/100 = %s, the interest the stem gives.' % (P, fmt(ans), fmt(t), I)
    if kind == 'find_time':
        P, r, I = a
        return 'Check: %s x %s x %s/100 = %s, the interest the stem gives.' % (P, fmt(r), fmt(ans), I)
    if kind == 'amount':
        P, r, t = a
        return 'Check: the interest is %s and the sum is %s, so the amount is %s.' % (
            fmt(P * r * t / 100), P, fmt(ans))
    if kind == 'two_part':
        S, r1, r2, t, I, rq = a
        rest = S - ans
        return 'Check: %s at %s gives %s and %s at %s gives %s, and the two interests add to %s.' % (
            fmt(ans), fmt(r1), fmt(ans * r1 * t / 100), fmt(rest), fmt(r2), fmt(rest * r2 * t / 100), I)
    if kind == 'varying':
        P, r1, t1, r2, t2 = a
        return 'Check: the two stretches give %s and %s, which add to %s.' % (
            fmt(P * r1 * t1 / 100), fmt(P * r2 * t2 / 100), fmt(ans))
    if kind == 'diff':
        P, r, t1, t2 = a
        return 'Check: %s for %s years is %s and for %s years is %s, a difference of %s.' % (
            fmt(t1), fmt(t1), fmt(P * r * t1 / 100), fmt(t2), fmt(P * r * t2 / 100), fmt(ans))
    if kind == 'from_amount':
        t, r, A = a
        return 'Check: %s grows by %s in %s years, which makes the amount %s.' % (
            fmt(ans), fmt(ans * r * t / 100), fmt(t), A)
    if kind == 'basic':
        P, r, t = a
        return 'Check: %s x %s x %s/100 = %s, the interest the key gives.' % (P, fmt(r), fmt(t), fmt(ans))
    return ''


def wrong_bits(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en']
        v = o.get('_val')
        if kind in ('basic', 'ym', 'varying'):
            P = a[0]
            if kind == 'basic' and v == P:
                bits.append('%s is the sum itself, not the interest on it' % name)
            elif v == ans * 2:
                bits.append('%s doubles the interest' % name)
            elif v == ans / 2:
                bits.append('%s is half the interest' % name)
            elif kind == 'ym' and v == P * a[3] * a[1] / 100:
                bits.append('%s drops the %s months and uses whole years only' % (name, fmt(a[2])))
            elif kind == 'varying' and v == P * (a[1] + a[3]) * (a[2] + a[4]) / 100:
                bits.append('%s adds the two rates and the two periods before multiplying' % name)
            else:
                bits.append('%s is not P x r x t/100 for this row' % name)
        elif kind == 'find_sum':
            r, t, I = a
            if v == I:
                bits.append('%s is the interest itself, not the sum that earned it' % name)
            elif v == I * 100 / r:
                bits.append('%s forgets the number of years' % name)
            elif v == I / (r * t):
                bits.append('%s forgets the factor of 100' % name)
            else:
                bits.append('%s does not satisfy 100 x I/(r x t)' % name)
        elif kind == 'find_rate':
            P, t, I = a
            if v == I / P * 100:
                bits.append('%s forgets the number of years' % name)
            elif v == I / (P * t):
                bits.append('%s forgets the factor of 100' % name)
            elif v == ans * 2:
                bits.append('%s doubles the rate' % name)
            else:
                bits.append('%s does not satisfy 100 x I/(P x t)' % name)
        elif kind == 'find_time':
            P, r, I = a
            if v == I / (P * r):
                bits.append('%s forgets the factor of 100' % name)
            elif v == I / P * 100:
                bits.append('%s leaves the rate out' % name)
            elif v == ans * 2:
                bits.append('%s doubles the time' % name)
            else:
                bits.append('%s does not satisfy 100 x I/(P x r)' % name)
        elif kind == 'amount':
            P, r, t = a
            if v == P * r * t / 100:
                bits.append('%s is the interest alone, not the amount' % name)
            elif v == P:
                bits.append('%s is the sum alone, with no interest added' % name)
            elif v == ans * 2:
                bits.append('%s doubles the amount' % name)
            else:
                bits.append('%s is not the sum plus the interest' % name)
        elif kind == 'two_part':
            S = a[0]
            if v == S - ans:
                bits.append('%s is the part at %s per cent, not the part at %s' % (name, fmt(a[2]), fmt(a[1])))
            elif v == S:
                bits.append('%s is the whole sum, not one part of it' % name)
            elif v == ans * 2:
                bits.append('%s doubles the part at %s per cent' % (name, fmt(a[1])))
            else:
                bits.append('%s does not make the total interest %s' % (name, a[4]))
        elif kind in ('double', 'ntimes'):
            if v == 100 / a[-1] if kind == 'double' else False:
                pass
            if v == ans * 2:
                bits.append('%s doubles the rate' % name)
            elif v == ans / 2:
                bits.append('%s halves the rate' % name)
            elif kind == 'double' and v == 200 / a[0]:
                bits.append('%s treats the interest as twice the sum' % name)
            elif kind == 'ntimes' and v == a[0] * 100 / a[1]:
                bits.append('%s counts the whole multiple as interest instead of the extra %s' % (name, fmt(a[0] - 1)))
            else:
                bits.append('%s does not satisfy the interest-over-sum relation' % name)
        elif kind == 'diff':
            P, r, t1, t2 = a
            if v == P * r * t1 / 100:
                bits.append('%s is the interest for the longer period alone, not the difference' % name)
            elif v == P * r * (t1 + t2) / 100:
                bits.append('%s adds the two periods instead of subtracting them' % name)
            else:
                bits.append('%s is not P x r x (t1 - t2)/100' % name)
        elif kind == 'from_amount':
            t, r, A = a
            if v == A * 100 / (100 + r * t) * r * t / 100:
                bits.append('%s is the interest, not the sum that earned it' % name)
            elif v == A / (1 + r * t / 100) / 2:
                bits.append('%s is half the sum' % name)
            else:
                bits.append('%s is not A x 100/(100 + r x t)' % name)
        else:
            bits.append('%s is not the value the arithmetic gives' % name)
    return bits


def explain_as(kind, a, ans):
    if kind == 'double':
        return ('দুগুণ হোৱা মানে গোটেই সময়ছোৱাৰ সুতেই মূলধনৰ সমান, অৰ্থাৎ 100 টকাৰ সুত 100 টকা। গতিকে 100 = r x %s '
                'আৰু r = 100/%s = %s শতাংশ।'
                % (fmt(a[0]), fmt(a[0]), fmt(ans)))
    if kind == 'ntimes':
        return ('%s গুণ হোৱা মানে মুঠ ধন %s গুণ, গতিকে সুত হৈছে মূলধনৰ %s - 1 = %s গুণ। তেতিয়া %s x 100 = r x %s '
                'আৰু r = %s শতাংশ।'
                % (fmt(a[0]), fmt(a[0]), fmt(a[0]), fmt(a[0] - 1), fmt(a[0] - 1), fmt(a[1]), fmt(ans)))
    if kind == 'ym':
        P, y, mth, r = a
        return ('সময় বছৰলৈ নিব লাগে, গতিকে %s বছৰ %s মাহ = %s বছৰ। সৰল সুত = P x r x t/100 = %s x %s x %s/100 = %s।'
                % (fmt(y), fmt(mth), fmt(y + mth / 12), P, fmt(r), fmt(y + mth / 12), fmt(ans)))
    if kind == 'find_sum':
        return ('সৰল সুত = P x r x t/100, গতিকে মূলধন = 100 x I/(r x t) = 100 x %s/(%s x %s) = %s।'
                % (a[2], fmt(a[0]), fmt(a[1]), fmt(ans)))
    if kind == 'find_rate':
        return ('SI = P x r x t/100 ৰ পৰা r = 100 x I/(P x t) = 100 x %s/(%s x %s) = %s শতাংশ।'
                % (a[2], a[0], fmt(a[1]), fmt(ans)))
    if kind == 'find_time':
        return ('SI = P x r x t/100 ৰ পৰা t = 100 x I/(P x r) = 100 x %s/(%s x %s) = %s বছৰ।'
                % (a[2], a[0], fmt(a[1]), fmt(ans)))
    if kind == 'amount':
        P, r, t = a
        return ('মুঠ ধন = মূলধন + সুত, আৰু সুত %s x %s x %s/100 = %s, গতিকে মুঠ %s + %s = %s।'
                % (P, fmt(r), fmt(t), fmt(P * r * t / 100), P, fmt(P * r * t / 100), fmt(ans)))
    if kind == 'two_part':
        S, r1, r2, t, I, rq = a
        return ('%s শতাংশত দিয়া অংশ x ধৰিলে %s শতাংশত থাকে %s - x। সুত %s + %s = %s, যাৰ পৰা x = %s।'
                % (fmt(r1), fmt(r2), S, fmt(r1 * t / 100) + 'x', fmt(r2 * t / 100) + '(' + fmt(S) + ' - x)',
                   I, fmt(ans)))
    if kind == 'varying':
        P, r1, t1, r2, t2 = a
        return ('দুয়ো সময়ছোৱাত একেই মূলধনৰ ওপৰত সুত হয়, গতিকে দুয়ো যোগ হয়: %s x %s x %s/100 + %s x %s x %s/100 = '
                '%s + %s = %s।' % (P, fmt(r1), fmt(t1), P, fmt(r2), fmt(t2), fmt(P * r1 * t1 / 100),
                                   fmt(P * r2 * t2 / 100), fmt(ans)))
    if kind == 'diff':
        P, r, t1, t2 = a
        return ('দুয়ো ক্ষেত্ৰতে মূলধন আৰু সুতৰ হাৰ একেই, গতিকে মাত্ৰ বেছি %s বছৰৰ সুতহে পাৰ্থক্য: %s x %s x %s/100 = %s।'
                % (fmt(t1 - t2), P, fmt(r), fmt(t1 - t2), fmt(ans)))
    if kind == 'from_amount':
        t, r, A = a
        return ('মুঠ ধন = মূলধন + সুত, গতিকে A = P x (1 + r x t/100) = P x %s, যাৰ পৰা P = %s/%s = %s।'
                % (fmt(1 + r * t / 100), A, fmt(1 + r * t / 100), fmt(ans)))
    if kind == 'basic':
        P, r, t = a
        return ('সৰল সুত = P x r x t/100, কাৰণ বছৰি মূলধনৰ ওপৰত একেই হাৰে সুত হয় আৰু সুতৰ ওপৰত সুত নালাগে। '
                'ইয়াত %s x %s x %s/100 = %s।' % (P, fmt(r), fmt(t), fmt(ans)))
    return ''



def wrong_as(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en']
        v = o.get('_val')
        if kind in ('basic', 'ym', 'varying'):
            P = a[0]
            if kind == 'basic' and v == P:
                bits.append('%s মূলধনটোৱেই, তাৰ সুত নহয়' % name)
            elif v == ans * 2:
                bits.append('%s সুতৰ দুগুণ' % name)
            elif v == ans / 2:
                bits.append('%s সুতৰ আধা' % name)
            elif kind == 'ym' and v == P * a[3] * a[1] / 100:
                bits.append('%s মাহবোৰ এৰি মাত্ৰ গোটেই বছৰ লয়' % name)
            elif kind == 'varying' and v == P * (a[1] + a[3]) * (a[2] + a[4]) / 100:
                bits.append('%s দুয়ো হাৰ আৰু দুয়ো সময় যোগ কৰি পিছত পূৰণ কৰে' % name)
            else:
                bits.append('%s এই শাৰীৰ P x r x t/100 নহয়' % name)
        elif kind == 'find_sum':
            if v == a[2]:
                bits.append('%s সুতটোৱেই, যি মূলধনৰ পৰা ওলাইছিল' % name)
            elif v == a[2] * 100 / a[0]:
                bits.append('%s বছৰৰ সংখ্যা পাহৰে' % name)
            else:
                bits.append('%s, 100 x I/(r x t) ৰ মান নহয়' % name)
        elif kind == 'find_rate':
            if v == a[2] / a[0] * 100:
                bits.append('%s বছৰৰ সংখ্যা পাহৰে' % name)
            elif v == a[2] / (a[0] * a[1]):
                bits.append('%s 100 ৰ গুণক পাহৰে' % name)
            else:
                bits.append('%s, 100 x I/(P x t) ৰ মান নহয়' % name)
        elif kind == 'find_time':
            if v == a[2] / (a[0] * a[1]):
                bits.append('%s 100 ৰ গুণক পাহৰে' % name)
            elif v == a[2] / a[0] * 100:
                bits.append('%s হাৰটো এৰি দিয়ে' % name)
            else:
                bits.append('%s, 100 x I/(P x r) ৰ মান নহয়' % name)
        elif kind == 'amount':
            if v == a[0] * a[1] * a[2] / 100:
                bits.append('%s মাত্ৰ সুত, মুঠ ধন নহয়' % name)
            elif v == a[0]:
                bits.append('%s মাত্ৰ মূলধন, সুত যোগ হোৱা নাই' % name)
            else:
                bits.append('%s মূলধন যোগ সুত নহয়' % name)
        elif kind == 'two_part':
            if v == a[0] - ans:
                bits.append('%s %s শতাংশত দিয়া অংশ, %s শতাংশত দিয়া নহয়' % (name, fmt(a[2]), fmt(a[1])))
            elif v == a[0]:
                bits.append('%s গোটেই ধন, ইয়াৰ এটা অংশ নহয়' % name)
            else:
                bits.append('%s ৰে মুঠ সুত %s নহয়' % (name, a[4]))
        elif kind in ('double', 'ntimes'):
            if v == ans * 2:
                bits.append('%s হাৰৰ দুগুণ' % name)
            elif v == ans / 2:
                bits.append('%s হাৰৰ আধা' % name)
            elif kind == 'ntimes' and v == a[0] * 100 / a[1]:
                bits.append('%s অতিৰিক্ত %s গুণৰ সলনি গোটেই গুণটোকে সুত ধৰে' % (name, fmt(a[0] - 1)))
            else:
                bits.append('%s সুত-আৰু-মূলধনৰ সম্পৰ্ক পূৰণ নকৰে' % name)
        elif kind == 'diff':
            if v == a[0] * a[1] * a[2] / 100:
                bits.append('%s বেছি সময়ৰ সুত, পাৰ্থক্য নহয়' % name)
            elif v == a[0] * a[1] * (a[2] + a[3]) / 100:
                bits.append('%s দুয়ো সময় যোগ কৰে, বিয়োগ নকৰে' % name)
            else:
                bits.append('%s, P x r x (t1 - t2)/100 ৰ মান নহয়' % name)
        elif kind == 'from_amount':
            bits.append('%s, A x 100/(100 + r x t) ৰ মান নহয়' % name)
        else:
            bits.append('%s হিচাপৰ মান নহয়' % name)
    return bits


def check_as(kind, a, ans):
    if kind == 'double':
        return 'পৰীক্ষা: 100 টকাত বছৰি %s%% হাৰে %s বছৰত %s টকা সুত হয়, যি মূলধনৰ সমান।' % (
            fmt(ans), fmt(a[0]), fmt(a[0] * ans))
    if kind == 'ntimes':
        return 'পৰীক্ষা: 100 টকা %s বছৰত %s হৈ %s হয়, যি %s গুণ।' % (
            fmt(a[1]), fmt(100 + a[1] * ans), fmt(100 + a[1] * ans), fmt(a[0]))
    if kind == 'ym':
        return 'পৰীক্ষা: %s x %s x %s/100 = %s, যি উত্তৰটো।' % (a[0], fmt(a[3]), fmt(a[1] + a[2] / 12), fmt(ans))
    if kind == 'find_sum':
        return 'পৰীক্ষা: %s x %s x %s/100 = %s, যি প্ৰশ্নত দিয়া সুত।' % (fmt(ans), fmt(a[0]), fmt(a[1]), a[2])
    if kind == 'find_rate':
        return 'পৰীক্ষা: %s x %s x %s/100 = %s, যি প্ৰশ্নত দিয়া সুত।' % (a[0], fmt(ans), fmt(a[1]), a[2])
    if kind == 'find_time':
        return 'পৰীক্ষা: %s x %s x %s/100 = %s, যি প্ৰশ্নত দিয়া সুত।' % (a[0], fmt(a[1]), fmt(ans), a[2])
    if kind == 'amount':
        return 'পৰীক্ষা: সুত %s আৰু মূলধন %s, গতিকে মুঠ %s।' % (fmt(a[0] * a[1] * a[2] / 100), a[0], fmt(ans))
    if kind == 'two_part':
        rest = a[0] - ans
        return 'পৰীক্ষা: %s ৰ পৰা %s আৰু %s ৰ পৰা %s, দুয়োৰে যোগফল %s।' % (
            fmt(ans), fmt(ans * a[1] * a[3] / 100), fmt(rest), fmt(rest * a[2] * a[3] / 100), a[4])
    if kind == 'varying':
        return 'পৰীক্ষা: দুয়ো সময়ছোৱাৰ সুত %s আৰু %s, যোগফল %s।' % (
            fmt(a[0] * a[1] * a[2] / 100), fmt(a[0] * a[3] * a[4] / 100), fmt(ans))
    if kind == 'diff':
        return 'পৰীক্ষা: %s বছৰৰ সুত %s আৰু %s বছৰৰ %s, পাৰ্থক্য %s।' % (
            fmt(a[2]), fmt(a[0] * a[1] * a[2] / 100), fmt(a[3]), fmt(a[0] * a[1] * a[3] / 100), fmt(ans))
    if kind == 'from_amount':
        return 'পৰীক্ষা: %s ৰ %s বছৰৰ সুত %s, গতিকে মুঠ %s।' % (fmt(ans), fmt(a[0]), fmt(ans * a[1] * a[0] / 100), a[2])
    if kind == 'basic':
        return 'পৰীক্ষা: %s x %s x %s/100 = %s, যি উত্তৰটো।' % (a[0], fmt(a[1]), fmt(a[2]), fmt(ans))
    return ''


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad, thin = [], []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en'][:60]))
            continue
        ans = answer(kind, a)
        key = q['options'][q['correct']]['en']
        try:
            kp = Fr(key.replace(',', '').replace('₹', '').replace('%', '').strip())
        except Exception:
            kp = None
        if kp is None or abs(kp - ans) > Fr(1, 50):
            bad.append((i, kind, fmt(ans), key))
            continue
        for o in q['options']:
            try:
                o['_val'] = Fr(o['en'].replace(',', '').replace('%', '').strip())
            except Exception:
                o['_val'] = None
        stray = [j for j, o in enumerate(q['options']) if j != q['correct'] and o['_val'] is not None
                 and abs(o['_val'] - ans) <= 1]
        if stray:
            used = {fmt(o['_val']) for j, o in enumerate(q['options']) if j not in stray and o['_val'] is not None}
            ds = []
            for cand in (ans * 2, ans / 2, ans + 1000, ans - 1000, ans * 3, ans / 3):
                if cand > 0 and abs(cand - ans) > 1 and fmt(cand) not in used and fmt(cand) not in [fmt(d) for d in ds]:
                    ds.append(cand)
            it = iter(ds)
            for j, o in enumerate(q['options']):
                if j in stray:
                    o['_val'] = next(it)
        if write:
            for o in q['options']:
                o['en'] = fmt(o['_val']) if o['_val'] is not None else o['en']
                o['as'] = o['en']
            body = text_of(kind, a, ans)
            chk = check_of(kind, a, ans)
            en = body + ' The other options miss the same test: ' + '; '.join(
                wrong_bits(kind, a, ans, q['options'], q['correct'])) + '. ' + chk
            as_ = (explain_as(kind, a, ans) + ' বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' +
                   '; '.join(wrong_as(kind, a, ans, q['options'], q['correct'])) + '। ' + check_as(kind, a, ans))
            q['explanation'] = {'en': en, 'as': as_}
            for o in q['options']:
                o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'mismatch', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
