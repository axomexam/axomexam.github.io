"""Write the explanations of the number-system file from each row's own numbers.

Every head writes its arithmetic with "=" so audit/numtrace.py can re-evaluate it, and every
wrong option is named by the quantity it equals: another member of the digit cycle, the LCM
without the adjustment, the count of multiples without the overlap removed, and so on.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import num as N

P = N.P
LETTER = 'ABCD'
ORD = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth'}


def join_nums(xs, sep=' and '):
    xs = list(xs)
    if len(xs) < 2:
        return ''.join(xs)
    return ', '.join(xs[:-1]) + sep + xs[-1]


def fmt(x):
    if isinstance(x, float) and abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return str(x)


def factor_text(n):
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    out = []
    for p, e in sorted(N.factor(n).items()):
        out.append(str(p) + (str(e).translate(sup) if e > 1 else ''))
    return ' × '.join(out)


def cycle_of(a, m):
    """the repeating remainders of a^k mod m, starting at k = 1"""
    seen, out, x = {}, [], a % m
    while x not in seen:
        seen[x] = len(out)
        out.append(x)
        x = x * a % m
    return out


def cands(q):
    s = q['q']['en'].lower()
    v = N.solve(q['q']['en'])[1]
    out = []
    if 'must be added' in s:
        n = int(re.search(r'to (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        r = n % L
        out += [(L, 'the LCM itself', 'LCM নিজেই'),
                (r, 'the remainder left by the division', 'হৰণৰ পৰা ৰোৱা ভাগশেষ'),
                (L - r + L, 'one whole LCM more than needed', 'প্ৰয়োজনতকৈ এটা LCM বেছি')]
    elif 'must be subtracted' in s:
        n = int(re.search(r'from (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        out += [(L, 'the LCM itself', 'LCM নিজেই'),
                (L - v, 'what would be added instead of subtracted', 'বিয়োগৰ সলনি যোগ কৰিবলগীয়া'),
                (v + L, 'one whole LCM more', 'এটা LCM বেছি')]
    elif 'leaves a remainder' in s:
        d = int(re.search(r'divided by (\d+)', s).group(1))
        r = int(re.search(r'remainder of (\d+)', s).group(1))
        out += [(999, 'the largest three-digit number', 'আটাইতকৈ ডাঙৰ তিনিঅংক সংখ্যা'),
                (v - d, 'one divisor lower', 'এটা হৰণকৰ্তা কম'),
                (v + d, 'one divisor higher', 'এটা হৰণকৰ্তা বেছি')]
    elif 'largest 4-digit' in s:
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        out += [(L, 'the LCM itself', 'LCM নিজেই'),
                (v + L, 'the next multiple up, which is over four digits', 'পৰৱৰ্তী গুণিতক, যি চাৰিঅংকৰ বাহিৰ'),
                (v - L, 'the previous multiple', 'পূৰ্বৰ গুণিতক')]
    elif 'remainder when' in s:
        a, b, m = [int(x) for x in re.search(r'when (\d+)\^(\d+) is divided by (\d+)', s).groups()]
        cyc = cycle_of(a, m)
        out += [(c, 'the member %d of the cycle %s' % (i + 1, ', '.join(map(str, cyc))),
                 'চক্ৰ %s ৰ %d নম্বৰ সদস্য' % (', '.join(map(str, cyc)), i + 1))
                for i, c in enumerate(cyc)]
    elif 'unit digit' in s:
        a, b = [int(x) for x in re.search(r'of (\d+)\^(\d+)', s).groups()]
        cyc = cycle_of(a, 10)
        out += [(c, 'the member %d of the cycle %s' % (i + 1, ', '.join(map(str, cyc))),
                 'চক্ৰ %s ৰ %d নম্বৰ সদস্য' % (', '.join(map(str, cyc)), i + 1))
                for i, c in enumerate(cyc)]
    elif 'number of positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        f = N.factor(n)
        out += [(2 ** len(f), 'two raised to the number of primes', 'মৌলিক উৎপাদকৰ সংখ্যা ঘাতত 2'),
                (v + 2, 'the count with two added', 'সংখ্যাত দুই যোগ'),
                (sum(f.values()), 'the sum of the exponents', 'ঘাতবোৰৰ যোগফল')]
    elif 'sum of all positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        out += [(n, 'the number itself, not the sum of its divisors', 'সংখ্যাটোৱে, ইয়াৰ উৎপাদকৰ যোগ নহয়'),
                (v // 2, 'half the sum', 'যোগফলৰ আধা'),
                (v + n, 'the sum counted with the number twice', 'সংখ্যাটো দুবাৰ গণনা কৰা যোগ')]
    elif 'zeros at the end' in s:
        n = int(re.search(r'end of (\d+)!', s).group(1))
        out += [(n // 5, 'the count from fives only, without the higher powers', 'কেৱল পাঁচৰ পৰা গণনা, উচ্চ ঘাত নোহোৱাকৈ'),
                (v + 1, 'one more zero', 'এটা শূন্য বেছি'),
                (v - 1, 'one zero less', 'এটা শূন্য কম')]
    elif 'highest power' in s:
        p, n = [int(x) for x in re.search(r'power of (\d+) that divides (\d+)!', s).groups()]
        out += [(n // p, 'the count from the first power only', 'কেৱল প্ৰথম ঘাতৰ পৰা গণনা'),
                (v + 1, 'one more', 'এক বেছি'),
                (v - 1, 'one less', 'এক কম')]
    elif 'sum of the first' in s:
        n = int(re.search(r'first (\d+)', s).group(1))
        out += [(n * n, 'the square of the count', 'সংখ্যাটোৰ বৰ্গ'),
                (n * (n + 1), 'twice the sum', 'যোগফলৰ দুগুণ'),
                (v - n, 'the sum short by the last number', 'শেষ সংখ্যাটো বাদ পৰা যোগ')]
    elif 'divisible by' in s and ' or ' in s:
        n = int(re.search(r'to (\d+) that', s).group(1))
        a, b = [int(x) for x in re.search(r'divisible by (\d+) or (\d+)', s).groups()]
        out += [(n // a + n // b, 'the two counts added without removing the overlap', 'দুয়ো গণনা যোগ, অধিক্ৰমণ নুবলোৱাকৈ'),
                (n // N.lcm_all([a, b]), 'only the numbers divisible by both', 'কেৱল দুয়োৰেেৰে বিভাজ্য সংখ্যা'),
                (n // a, 'only the multiples of the first number', 'কেৱল প্ৰথম সংখ্যাৰ গুণিতক')]
    else:
        out += [(11, 'the divisor asked about', 'সোধা হৰণকৰ্তা')]
    return out


def head_en(q, K):
    s = q['q']['en'].lower()
    v = N.solve(q['q']['en'])[1]
    if 'must be added' in s:
        n = int(re.search(r'to (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        r = n % L
        return ('The number must reach the next multiple of the LCM. The LCM of %s is %d, and %d/%d leaves %d over, '
                'so %d − %d = %d must be added, option %s.'
                % (join_nums(re.findall(r'\d+', s.split('divisible by')[1])), L, n, L, r, L, r, v, K))
    if 'must be subtracted' in s:
        n = int(re.search(r'from (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        return ('The number must fall back to the previous multiple of the LCM. The LCM of %s is %d, and %d/%d '
                'leaves %d over, so %d must be subtracted, option %s.'
                % (join_nums(re.findall(r'\d+', s.split('divisible by')[1])), L, n, L, v, v, K))
    if 'leaves a remainder' in s:
        d = int(re.search(r'divided by (\d+)', s).group(1))
        r = int(re.search(r'remainder of (\d+)', s).group(1))
        base = 999 - 999 % d
        return ('Such numbers are %d more than a multiple of %d. The largest multiple of %d under 1000 is %d, so the '
                'answer is %d − %d + %d = %d, option %s.' % (r, d, d, base, base, d, r, v, K))
    if 'largest 4-digit' in s:
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        return ('The number must be a multiple of the LCM, which is %d, and %d × %d = %d still has four digits while '
                '%d × %d = %d does not, so the answer is %d, option %s.'
                % (L, L, 9999 // L, v, L, 9999 // L + 1, L * (9999 // L + 1), v, K))
    if 'remainder when' in s:
        a, b, m = [int(x) for x in re.search(r'when (\d+)\^(\d+) is divided by (\d+)', s).groups()]
        cyc = cycle_of(a, m)
        step = b % len(cyc)
        idx = (step - 1) % len(cyc)
        return ('The remainders of powers of %d modulo %d repeat the cycle %s of length %d. Since %d = %d × %d + %d, '
                'the power sits at position %d of the cycle, which holds %d, option %s.'
                % (a, m, ', '.join(map(str, cyc)), len(cyc), b, len(cyc), b // len(cyc), step, step, cyc[idx], K))
    if 'unit digit' in s:
        a, b = [int(x) for x in re.search(r'of (\d+)\^(\d+)', s).groups()]
        cyc = cycle_of(a, 10)
        step = b % len(cyc)
        idx = (step - 1) % len(cyc)
        return ('Only the last digit matters, and the last digits of powers of %d repeat the cycle %s of length %d. '
                'Since %d = %d × %d + %d, the answer is the %s member of the cycle, %d, option %s.'
                % (a % 10, ', '.join(map(str, cyc)), len(cyc), b, len(cyc), b // len(cyc), step,
                   ORD.get(step, '%dth' % step), cyc[idx], K))
    if 'number of positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        f = N.factor(n)
        parts = [str(e + 1) for e in f.values()]
        return ('Write %d = %s, and each divisor is built by choosing one exponent for every prime, so the count is '
                '%s = %d, option %s.' % (n, factor_text(n), ' × '.join(parts), v, K))
    if 'sum of all positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        f = N.factor(n)
        parts, vals = [], []
        for p, e in sorted(f.items()):
            parts.append('(1 + ' + ' + '.join(str(p ** k) for k in range(1, e + 1)) + ')')
            vals.append(str((p ** (e + 1) - 1) // (p - 1)))
        return ('Write %d = %s. The divisors of each prime power add to %s, so the whole sum is %s = %d, option %s.'
                % (n, factor_text(n), ' and '.join(vals) if len(vals) == 2 else
                   ', '.join(vals[:-1]) + ' and ' + vals[-1], ' × '.join(vals), v, K))
    if 'zeros at the end' in s:
        n = int(re.search(r'end of (\d+)!', s).group(1))
        terms = [str(n // 5 ** k) for k in range(1, 10) if n // 5 ** k]
        return ('A trailing zero needs a pair of 2 and 5, and fives are scarcer, so count them: %s = %d, option %s.'
                % (' + '.join(terms), v, K))
    if 'highest power' in s:
        p, n = [int(x) for x in re.search(r'power of (\d+) that divides (\d+)!', s).groups()]
        terms = [str(n // p ** k) for k in range(1, 20) if n // p ** k]
        powers = [p ** k for k in range(1, 20) if n // p ** k]
        return ('Count how many numbers up to %d are divisible by each of %s: %s, and %s = %d, option %s.'
                % (n, join_nums([str(x) for x in powers]), join_nums(terms), ' + '.join(terms), v, K))
    if 'exactly divisible by 11' in s:
        opts = [o['en'] for o in q['options']]
        good = q['options'][q['correct']]['en']
        alts = ''.join(((' + ' if i % 2 == 0 else ' − ') if i else '') + ch for i, ch in enumerate(good))
        return ('A number is divisible by 11 when its alternating digit sum is a multiple of 11. For %s that sum is '
                '%s = 0, so it is the one, option %s.' % (good, alts.lstrip(), K))
    if 'sum of the first' in s:
        n = int(re.search(r'first (\d+)', s).group(1))
        return ('The first n natural numbers add to n(n + 1)/2, so %d × %d/2 = %d, option %s.'
                % (n, n + 1, v, K))
    n = int(re.search(r'to (\d+) that', s).group(1))
    a, b = [int(x) for x in re.search(r'divisible by (\d+) or (\d+)', s).groups()]
    L = N.lcm_all([a, b])
    return ('Up to %d there are %d multiples of %d, %d multiples of %d and %d multiples of both, so %d + %d − %d = %d, '
            'option %s.' % (n, n // a, a, n // b, b, n // L, n // a, n // b, n // L, v, K))


def head_as(q, K):
    s = q['q']['en'].lower()
    v = N.solve(q['q']['en'])[1]
    if 'must be added' in s:
        n = int(re.search(r'to (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        r = n % L
        return ('সংখ্যাটোৱে LCM ৰ পৰৱৰ্তী গুণিতক পাব লাগে। %s ৰ LCM %d, আৰু %d ক %d ৰে ভাগ কৰিলে %d ৰোৱে, গতিকে '
                '%d − %d = %d যোগ কৰিব লাগিব, বিকল্প %s.'
                % (join_nums(re.findall(r'\d+', s.split('divisible by')[1]), ' আৰু '), L, n, L, r, L, r, v, K))
    if 'must be subtracted' in s:
        n = int(re.search(r'from (\d+)', s).group(1))
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        return ('সংখ্যাটোৱে LCM ৰ পূৰ্বৰ গুণিতকলৈ নামিব লাগে। %s ৰ LCM %d, আৰু %d ক %d ৰে ভাগ কৰিলে %d ৰোৱে, গতিকে '
                '%d বিয়োগ কৰিব লাগিব, বিকল্প %s.'
                % (join_nums(re.findall(r'\d+', s.split('divisible by')[1]), ' আৰু '), L, n, L, v, v, K))
    if 'leaves a remainder' in s:
        d = int(re.search(r'divided by (\d+)', s).group(1))
        r = int(re.search(r'remainder of (\d+)', s).group(1))
        base = 999 - 999 % d
        return ('এনে সংখ্যা %d ৰ গুণিতকতকৈ %d বেছি। 1000 ৰ তলত %d ৰ আটাইতকৈ ডাঙৰ গুণিতক %d, গতিকে উত্তৰ '
                '%d − %d + %d = %d, বিকল্প %s.' % (d, r, d, base, base, d, r, v, K))
    if 'largest 4-digit' in s:
        L = N.lcm_all([int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])])
        return ('সংখ্যাটো LCM ৰ গুণিতক হ’ব লাগে, LCM %d, আৰু %d × %d = %d এতিয়াও চাৰিঅংক কিন্তু %d × %d = %d নহয়, '
                'গতিকে উত্তৰ %d, বিকল্প %s.'
                % (L, L, 9999 // L, v, L, 9999 // L + 1, L * (9999 // L + 1), v, K))
    if 'remainder when' in s:
        a, b, m = [int(x) for x in re.search(r'when (\d+)\^(\d+) is divided by (\d+)', s).groups()]
        cyc = cycle_of(a, m)
        step = b % len(cyc)
        idx = (step - 1) % len(cyc)
        return ('%d ৰ ঘাতবোৰক %d ৰে ভাগ কৰিলে ভাগশেষ %s চক্ৰত ঘূৰে, যি %d টা সদস্যৰ। %d = %d × %d + %d, গতিকে '
                'চক্ৰৰ %d নম্বৰ সদস্য %d, বিকল্প %s.'
                % (a, m, ', '.join(map(str, cyc)), len(cyc), b, len(cyc), b // len(cyc), step, step, cyc[idx], K))
    if 'unit digit' in s:
        a, b = [int(x) for x in re.search(r'of (\d+)\^(\d+)', s).groups()]
        cyc = cycle_of(a, 10)
        step = b % len(cyc)
        idx = (step - 1) % len(cyc)
        return ('কেৱল শেষ অংকটোৱে গণনা কৰে, আৰু %d ৰ ঘাতৰ শেষ অংক %s চক্ৰত ঘূৰে, যি %d টা সদস্যৰ। '
                '%d = %d × %d + %d, গতিকে %d নম্বৰ সদস্য %d, বিকল্প %s.'
                % (a % 10, ', '.join(map(str, cyc)), len(cyc), b, len(cyc), b // len(cyc), step, step, cyc[idx], K))
    if 'number of positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        f = N.factor(n)
        parts = [str(e + 1) for e in f.values()]
        return ('%d = %s, আৰু প্ৰতিটো উৎপাদক এটা মৌলিকৰ ঘাত বাছি লৈ গঠন হয়, গতিকে উৎপাদকৰ সংখ্যা %s = %d, বিকল্প %s.'
                % (n, factor_text(n), ' × '.join(parts), v, K))
    if 'sum of all positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        f = N.factor(n)
        vals = [str((p ** (e + 1) - 1) // (p - 1)) for p, e in sorted(f.items())]
        return ('%d = %s। প্ৰতিটো মৌলিক ঘাতৰ উৎপাদকবোৰৰ যোগ %s, গতিকে মুঠ যোগ %s = %d, বিকল্প %s.'
                % (n, factor_text(n), ' and '.join(vals) if len(vals) == 2 else
                   ', '.join(vals[:-1]) + ' and ' + vals[-1], ' × '.join(vals), v, K))
    if 'zeros at the end' in s:
        n = int(re.search(r'end of (\d+)!', s).group(1))
        terms = [str(n // 5 ** k) for k in range(1, 10) if n // 5 ** k]
        return ('শেষত শূন্য পাবলৈ 2 আৰু 5 ৰ যোৰ লাগে, আৰু 5 কম আছে, গতিকে পাঁচবোৰ গণনা কৰা হয়: %s = %d, বিকল্প %s.'
                % (' + '.join(terms), v, K))
    if 'highest power' in s:
        p, n = [int(x) for x in re.search(r'power of (\d+) that divides (\d+)!', s).groups()]
        terms = [str(n // p ** k) for k in range(1, 20) if n // p ** k]
        powers = [p ** k for k in range(1, 20) if n // p ** k]
        return ('%d লৈকে %s ৰে বিভাজ্য সংখ্যা গণনা কৰা হয়: %s, আৰু %s = %d, বিকল্প %s.'
                % (n, join_nums([str(x) for x in powers], ' আৰু '), join_nums(terms, ' আৰু '), ' + '.join(terms), v, K))
    if 'exactly divisible by 11' in s:
        good = q['options'][q['correct']]['en']
        alts = ''.join(((' + ' if i % 2 == 0 else ' − ') if i else '') + ch for i, ch in enumerate(good))
        return ('কোনো সংখ্যা 11 ৰে বিভাজ্য যদি তাৰ একান্তৰ অংকবোৰৰ যোগফল 11 ৰ গুণিতক হয়। %s ৰ বাবে সেই যোগ %s = 0, '
                'গতিকে ইয়েই শুদ্ধ, বিকল্প %s.' % (good, alts.lstrip(), K))
    if 'sum of the first' in s:
        n = int(re.search(r'first (\d+)', s).group(1))
        return ('প্ৰথম n টা স্বাভাৱিক সংখ্যাৰ যোগ n(n + 1)/2, গতিকে %d × %d/2 = %d, বিকল্প %s.'
                % (n, n + 1, v, K))
    n = int(re.search(r'to (\d+) that', s).group(1))
    a, b = [int(x) for x in re.search(r'divisible by (\d+) or (\d+)', s).groups()]
    L = N.lcm_all([a, b])
    return ('%d লৈকে %d ৰ %d টা গুণিতক, %d ৰ %d টা গুণিতক আৰু দুয়োৰে %d টা গুণিতক আছে, গতিকে '
            '%d + %d − %d = %d, বিকল্প %s.' % (n, a, n // a, b, n // b, n // L, n // a, n // b, n // L, v, K))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for q in qs:
        K = LETTER[q['correct']]
        v = N.solve(q['q']['en'])[1]
        cs = cands(q)
        pe, pa = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            x = int(re.match(r'\d+', o['en']).group(0))
            hit = next(((en, as_) for cv, en, as_ in cs[1:] if cv == x), None)
            if hit is None:
                if v is None:
                    en = 'a number whose alternating digit sum is not a multiple of 11'
                    as_ = 'যাৰ একান্তৰ অংকৰ যোগফল 11 ৰ গুণিতক নহয়'
                else:
                    d = x - v
                    en = '%d %s than the answer' % (abs(d), 'more' if d > 0 else 'less')
                    as_ = 'উত্তৰতকৈ %d %s' % (abs(d), 'বেছি' if d > 0 else 'কম')
            else:
                en, as_ = hit
            pe.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
            pa.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
        q['explanation'] = {
            'en': head_en(q, K) + ' The other options are other quantities of this row: %s.' % ', '.join(pe),
            'as': head_as(q, K) + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(pa),
        }
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
