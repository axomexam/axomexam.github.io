"""Solve and explain the partnership rows from their own numbers.

    python3 audit/gen_part.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from math import gcd


def num(s):
    return int(str(s).replace(',', ''))


def reduce_pair(a, b):
    g = gcd(int(a), int(b))
    return '%d:%d' % (int(a) // g, int(b) // g)


def solve(s):
    t = re.sub(r'(?<=\d),(?=\d)', '', s).replace('\u2019', "'").replace('\u20b9', '')
    m = re.search(r'A invests (\d+) and B (\d+) in a business\. After 6 months A withdraws half', t)
    if m:
        return 'withdraw', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'share profit in the ratio (\d+) : (\d+) : (\d+)\. If the third partner receives (\d+)', t)
    if m:
        return 'third_ratio', tuple(num(m.group(i)) for i in range(1, 5))
    m = re.search(r'A and B invest (\d+) and (\d+) respectively in a business\. If the total profit is (\d+), find A\'s share', t)
    if m:
        return 'two_cap', tuple(num(m.group(i)) for i in range(1, 4))
    m = re.search(r'A invests (\d+) for (\d+) months and B invests (\d+) for (\d+) months\. If the total profit is (\d+), find A\'s share', t)
    if m:
        return 'cap_time', tuple(num(m.group(i)) for i in range(1, 6))
    m = re.search(r'share profits in the ratio (\d+) : (\d+)\. If A\'s share is (\d+), find the total profit', t)
    if m:
        return 'ratio_total', tuple(num(m.group(i)) for i in range(1, 4))
    m = re.search(r'A invests (\d+) for (\d+) months and B invests (\d+)\. If their profit shares are in the ratio (\d+) : (\d+), for how many months did B invest', t)
    if m:
        return 'find_months', tuple(num(m.group(i)) for i in range(1, 6))
    m = re.search(r'A invests (\d+) for (\d+) months and B invests for (\d+) months\. If their profit shares are in the ratio (\d+) : (\d+), find B\'s investment', t)
    if m:
        return 'find_cap', tuple(num(m.group(i)) for i in range(1, 6))
    m = re.search(r'A, B and C invest (\d+), (\d+) and (\d+) respectively\. If the total profit is (\d+), find A\'s share', t)
    if m:
        return 'three_cap', tuple(num(m.group(i)) for i in range(1, 5))
    m = re.search(r'A starts a business with (\d+)\. After (\d+) months, B joins with (\d+)\. If the annual profit is (\d+), find A\'s share', t)
    if m:
        return 'late_join', tuple(num(m.group(i)) for i in range(1, 5))
    m = re.search(r'Find the ratio of the capitals of A and B if A invests (\d+) for (\d+) months and B invests (\d+) for (\d+) months', t)
    if m:
        return 'ratio_cap', tuple(num(m.group(i)) for i in range(1, 5))
    m = re.search(r'A is a working partner and B a sleeping partner\. A invests (\d+), B invests (\d+), and A receives a salary of (\d+) from a profit of (\d+)', t)
    if m:
        return 'working', tuple(num(m.group(i)) for i in range(1, 5))
    m = re.search(r'A invests (\d+) for the first (\d+) months and then (\d+) for the next (\d+) months\. B invests (\d+) for the whole year\. If the profit is (\d+)', t)
    if m:
        return 'changing', tuple(num(m.group(i)) for i in range(1, 7))
    return '?', (s,)


def answer(kind, a):
    if kind == 'withdraw':
        A, B = a
        return Fr(A * 6 + A * 6 // 2, B * 12)
    if kind == 'third_ratio':
        r1, r2, r3, s = a
        return Fr(s * (r1 + r2 + r3), r3)
    if kind == 'two_cap':
        A, B, P = a
        return Fr(P * A, A + B)
    if kind == 'cap_time':
        A, m, B, n, P = a
        return Fr(P * A * m, A * m + B * n)
    if kind == 'ratio_total':
        r1, r2, s = a
        return Fr(s * (r1 + r2), r1)
    if kind == 'find_months':
        A, m, B, p, q = a
        return Fr(q * A * m, p * B)
    if kind == 'find_cap':
        A, m, n, p, q = a
        return Fr(q * A * m, p * n)
    if kind == 'three_cap':
        A, B, C, P = a
        return Fr(P * A, A + B + C)
    if kind == 'late_join':
        A, k, B, P = a
        return Fr(P * A * 12, A * 12 + B * (12 - k))
    if kind == 'ratio_cap':
        A, m, B, n = a
        return (A * m, B * n)
    if kind == 'working':
        A, B, sal, P = a
        return Fr(sal) + Fr((P - sal) * A, A + B)
    if kind == 'changing':
        A, m1, A2, m2, B, P = a
        return Fr(P * (A * m1 + A2 * m2), (A * m1 + A2 * m2) + B * 12)
    return None


def text_of(kind, a):
    """The reduced working, as one English sentence."""
    if kind == 'withdraw':
        A, B = a
        return ('A keeps %s for six months and then half of it, %s, for the other six, so A\'s capital-months are '
                '%s x 6 + %s x 6 = %s, while B\'s are %s x 12 = %s. The ratio is %s.'
                % (A, A // 2, A, A // 2, A * 6 + A * 6 // 2, B, B * 12,
                   reduce_pair(A * 6 + A * 6 // 2, B * 12)))
    if kind == 'third_ratio':
        r1, r2, r3, s = a
        return ('The third partner holds %d of the %d parts, so one part is %s ÷ %d = %s and the whole profit is '
                '%d x %s = %s.' % (r3, r1 + r2 + r3, s, r3, s // r3, r1 + r2 + r3, s // r3,
                                   s * (r1 + r2 + r3) // r3))
    if kind == 'two_cap':
        A, B, P = a
        return ('Profit follows capital, and %s : %s reduces to %s, so A holds %d of the %d parts and takes '
                '%s x %d/%d = %s.' % (A, B, reduce_pair(A, B), A // gcd(A, B), (A + B) // gcd(A, B), P,
                                      A // gcd(A, B), (A + B) // gcd(A, B), P * A // (A + B)))
    if kind == 'cap_time':
        A, m, B, n, P = a
        return ('A partner\'s claim is capital x months: A = %s x %s = %s and B = %s x %s = %s, a ratio of %s. A '
                'therefore takes %s x %s/%s = %s.' % (A, m, A * m, B, n, B * n, reduce_pair(A * m, B * n), P,
                                                      (A * m) // gcd(A * m, B * n),
                                                      (A * m + B * n) // gcd(A * m, B * n), P * A * m // (A * m + B * n)))
    if kind == 'ratio_total':
        r1, r2, s = a
        return ('A holds %d of the %d parts, so one part is %s ÷ %d = %s and the total is %d x %s = %s.'
                % (r1, r1 + r2, s, r1, s // r1, r1 + r2, s // r1, s * (r1 + r2) // r1))
    if kind == 'find_months':
        A, m, B, p, q = a
        return ('The shares are capital x months, so %d : %d = %s x %s : %s x t, and t = %d x %s x %s ÷ (%d x %s) = %s.'
                % (p, q, A, m, B, q, A, m, p, B, q * A * m // (p * B)))
    if kind == 'find_cap':
        A, m, n, p, q = a
        return ('The shares are capital x months, so %d : %d = %s x %s : B x %s, and B = %d x %s x %s ÷ (%d x %s) = %s.'
                % (p, q, A, m, n, q, A, m, p, n, q * A * m // (p * n)))
    if kind == 'three_cap':
        A, B, C, P = a
        g = gcd(gcd(A, B), C)
        return ('The capitals %s : %s : %s reduce to %d : %d : %d, %d parts in all, so A takes %s x %d/%d = %s.'
                % (A, B, C, A // g, B // g, C // g, (A + B + C) // g, P, A // g, (A + B + C) // g,
                   P * A // (A + B + C)))
    if kind == 'late_join':
        A, k, B, P = a
        return ('A works all twelve months, so A = %s x 12 = %s, while B works only %d months: %s x %d = %s. The '
                'ratio is %s, and A takes %s x %s/%s = %s.' % (
                    A, A * 12, 12 - k, B, 12 - k, B * (12 - k), reduce_pair(A * 12, B * (12 - k)), P,
                    (A * 12) // gcd(A * 12, B * (12 - k)),
                    (A * 12 + B * (12 - k)) // gcd(A * 12, B * (12 - k)), P * A * 12 // (A * 12 + B * (12 - k))))
    if kind == 'ratio_cap':
        A, m, B, n = a
        return ('Capital-months are %s x %s = %s for A and %s x %s = %s for B, and %s : %s reduces to %s.'
                % (A, m, A * m, B, n, B * n, A * m, B * n, reduce_pair(A * m, B * n)))
    if kind == 'working':
        A, B, sal, P = a
        rest = P - sal
        return ('The salary comes off first: %s - %s = %s is left to share in the capital ratio %s, so A takes '
                '%s + %s x %s/%s = %s.' % (P, sal, rest, reduce_pair(A, B), sal, rest, A // gcd(A, B),
                                           (A + B) // gcd(A, B), sal + rest * A // (A + B)))
    if kind == 'changing':
        A, m1, A2, m2, B, P = a
        am = A * m1 + A2 * m2
        return ('A\'s capital-months are %s x %s + %s x %s = %s against B\'s %s x 12 = %s, a ratio of %s, so A takes '
                '%s x %s/%s = %s.' % (A, m1, A2, m2, am, B, B * 12, reduce_pair(am, B * 12), P, am // gcd(am, B * 12),
                                      (am + B * 12) // gcd(am, B * 12), P * am // (am + B * 12)))
    return ''


PROFIT = ('two_cap', 'cap_time', 'three_cap', 'late_join', 'changing')


def shares(kind, a):
    """Every partner's claim and the total, in the row's own units."""
    if kind == 'withdraw':
        A, B = a
        return {'A': A * 9, 'B': B * 12}, A * 9 + B * 12
    if kind == 'third_ratio':
        r1, r2, r3, s = a
        part = Fr(s, r3)
        return {'A': part * r1, 'B': part * r2, 'C': part * r3}, part * (r1 + r2 + r3)
    if kind == 'two_cap':
        A, B, P = a
        return {'A': Fr(P * A, A + B), 'B': Fr(P * B, A + B)}, Fr(P)
    if kind == 'cap_time':
        A, m, B, n, P = a
        return {'A': Fr(P * A * m, A * m + B * n), 'B': Fr(P * B * n, A * m + B * n)}, Fr(P)
    if kind == 'ratio_total':
        r1, r2, s = a
        part = Fr(s, r1)
        return {'A': Fr(s), 'B': part * r2}, part * (r1 + r2)
    if kind == 'three_cap':
        A, B, C, P = a
        t = A + B + C
        return {'A': Fr(P * A, t), 'B': Fr(P * B, t), 'C': Fr(P * C, t)}, Fr(P)
    if kind == 'late_join':
        A, k, B, P = a
        t = A * 12 + B * (12 - k)
        return {'A': Fr(P * A * 12, t), 'B': Fr(P * B * (12 - k), t)}, Fr(P)
    if kind == 'changing':
        A, m1, A2, m2, B, P = a
        t = A * m1 + A2 * m2 + B * 12
        return {'A': Fr(P * (A * m1 + A2 * m2), t), 'B': Fr(P * B * 12, t)}, Fr(P)
    if kind == 'working':
        A, B, sal, P = a
        rest = P - sal
        return {'A': Fr(sal) + Fr(rest * A, A + B), 'B': Fr(rest * B, A + B)}, Fr(P)
    return {}, None


def distractors(kind, a, ans):
    sh, total = shares(kind, a)
    if kind == 'working':
        cand = [Fr(a[2]), Fr(a[3] - a[2]) * Fr(a[0], a[0] + a[1]), sh['B'], ans / 2]
    elif kind in ('ratio_total', 'third_ratio'):
        cand = [Fr(a[-1]), total / 2, total * 2, ans / 2]
    elif kind == 'find_months':
        cand = [ans * 2, ans / 2, ans + 2, ans - 2]
    elif kind == 'find_cap':
        cand = [ans * 2, ans / 2, ans + 5000, ans - 5000]
    elif kind in PROFIT:
        cand = ([v for k, v in sh.items() if v != ans] +
                [total, ans * 2, ans / 2, ans * 3, total - ans, ans + 5000, ans - 5000])
    else:
        cand = []
    out = []
    for v in cand:
        if v is None or v == ans or v <= 0 or v in out or v.denominator != 1:
            continue
        out.append(v)
    return out[:3]


def fix_options(q, kind, a, ans):
    key = q['correct']
    ds = distractors(kind, a, ans)
    if len(ds) < 3:
        return False
    vals = [None] * 4
    vals[key] = ans
    it = iter(ds)
    for j in range(4):
        if j != key:
            vals[j] = next(it)
    for o, v in zip(q['options'], vals):
        o['en'] = str(int(v))
        o['as'] = str(int(v))
    return True


def explain(kind, a, ans):
    sh, total = shares(kind, a)
    body = text_of(kind, a)
    if kind in PROFIT or kind == 'working':
        check = ('Check: the shares add to the profit, %s + %s = %s, and %s is the share the stem asks for.'
                 % (int(sh['A']), int(sh['B']), int(total), int(ans)))
    elif kind == 'ratio_total':
        check = ('Check: A keeps %s of the %s parts, which is %s, the figure the stem gives.'
                 % (a[0], a[0] + a[1], int(sh['A'])))
    elif kind == 'third_ratio':
        check = ("Check: the third partner's %s of the %s parts is %s, the figure the stem gives."
                 % (a[2], a[0] + a[1] + a[2], int(sh['C'])))
    elif kind == 'find_months':
        check = ('Check: with t = %s the two claims are %s and %s, which stand in the ratio %s : %s.'
                 % (int(ans), a[0] * a[1], a[2] * int(ans), a[3], a[4]))
    elif kind == 'find_cap':
        check = ('Check: with B = %s the two claims are %s and %s, which stand in the ratio %s : %s.'
                 % (int(ans), a[0] * a[1], int(ans) * a[2], a[3], a[4]))
    elif kind == 'ratio_cap':
        check = ('Check: %s : %s already shares no common factor, so the capital ratio is %s.'
                 % (a[0] * a[1], a[2] * a[3], reduce_pair(a[0] * a[1], a[2] * a[3])))
    elif kind == 'withdraw':
        check = ("Check: A's %s against B's %s reduces to %s, the ratio the key gives."
                 % (a[0] * 9, a[1] * 12, reduce_pair(a[0] * 9, a[1] * 12)))
    else:
        check = ''
    return body, check


def wrong_bits(kind, a, ans, opts, key):
    sh, total = shares(kind, a)
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        v = o.get('_val')
        name = o['en']
        if kind in PROFIT:
            if v == sh.get('B'):
                bits.append("%s is B's share of the profit" % name)
            elif v == sh.get('C'):
                bits.append("%s is C's share" % name)
            elif v == total:
                bits.append("%s is the whole profit, not A's part of it" % name)
            elif v == ans * 2:
                bits.append("%s doubles A's share" % name)
            elif v == ans / 2:
                bits.append("%s halves A's share" % name)
            else:
                bits.append('%s is not the capital share the ratio gives' % name)
        elif kind == 'working':
            if v == a[2]:
                bits.append('%s is the salary alone, with no share of the profit' % name)
            elif v == sh.get('B'):
                bits.append("%s is B's share of the profit left after the salary" % name)
            elif v == Fr(a[3] - a[2]) * Fr(a[0], a[0] + a[1]):
                bits.append('%s shares the whole profit and forgets to take the salary off first' % name)
            else:
                bits.append("%s is not salary plus A's share" % name)
        elif kind in ('ratio_total', 'third_ratio'):
            if v == Fr(a[-1]):
                bits.append('%s is the share the stem already gives, not the total' % name)
            elif v == total / 2:
                bits.append('%s is half the total' % name)
            elif v == total * 2:
                bits.append('%s doubles the total' % name)
            elif v == sh.get('B'):
                bits.append("%s is B's share alone" % name)
            elif v == sh.get('A'):
                bits.append("%s is A's share alone, not the whole profit" % name)
            elif v == total - Fr(a[-1]):
                bits.append('%s is the total minus the share the stem gives' % name)
            elif v == total + Fr(a[-1]):
                bits.append('%s is the total plus that share, counted twice' % name)
            elif v == total - total / (a[0] + a[1] + a[2] if kind == 'third_ratio' else a[0] + a[1]):
                bits.append('%s is the total with one part knocked off' % name)
            else:
                bits.append('%s is not the sum of the parts' % name)
        elif kind == 'find_months':
            if v == ans * 2:
                bits.append('%s doubles the months' % name)
            elif v == ans / 2:
                bits.append('%s halves the months' % name)
            else:
                bits.append('%s does not make the claims stand in the ratio %s : %s' % (name, a[3], a[4]))
        elif kind == 'find_cap':
            if v == ans * 2:
                bits.append("%s doubles B's capital" % name)
            elif v == ans / 2:
                bits.append("%s halves B's capital" % name)
            else:
                bits.append('%s does not make the claims stand in the ratio %s : %s' % (name, a[3], a[4]))
        elif kind == 'ratio_cap':
            if name.replace(' ', '') == '%d:%d' % (a[0], a[2]):
                bits.append('%s is the bare capital ratio and ignores the months' % name)
            elif name.replace(' ', '') == '%d:%d' % (a[1], a[3]):
                bits.append('%s is the bare month ratio and ignores the capital' % name)
            else:
                bits.append('%s is not capital x months reduced' % name)
        elif kind == 'withdraw':
            bits.append('%s is not what the half-withdrawal leaves' % name)
        else:
            bits.append('%s is not the value the arithmetic gives' % name)
    return bits


def ratio_wrong(kind, a, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en'].replace(' ', '')
        if kind == 'ratio_cap':
            if name == '%d:%d' % (a[0], a[2]):
                bits.append('%s is the bare capital ratio and ignores the months' % o['en'])
            elif name == '%d:%d' % (a[1], a[3]):
                bits.append('%s is the bare month ratio and ignores the capital' % o['en'])
            elif ':' in name and all(x.isdigit() for x in name.split(':')) and gcd(*[int(x) for x in name.split(':')]) > 1:
                bits.append('%s keeps a common factor, so it is not the reduced ratio' % o['en'])
            else:
                bits.append('%s is not capital x months reduced' % o['en'])
        else:
            if name == '%d:%d' % (a[0], a[1]):
                bits.append('%s is the bare capital ratio and ignores that A withdrew half' % o['en'])
            elif name == '%d:%d' % (a[0] // 2, a[1]):
                bits.append('%s takes A at half his capital for the whole year' % o['en'])
            else:
                bits.append('%s is not what the half-withdrawal leaves' % o['en'])
    return bits


def ratio_wrong_as(kind, a, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en'].replace(' ', '')
        if kind == 'ratio_cap':
            if name == '%d:%d' % (a[0], a[2]):
                bits.append('%s মাত্ৰ মূলধনৰ অনুপাত, মাহবোৰ এৰি দিছে' % o['en'])
            elif name == '%d:%d' % (a[1], a[3]):
                bits.append('%s মাত্ৰ মাহৰ অনুপাত, মূলধন এৰি দিছে' % o['en'])
            else:
                bits.append('%s মূলধন x মাহৰ সৰল ৰূপ নহয়' % o['en'])
        else:
            if name == '%d:%d' % (a[0], a[1]):
                bits.append('%s মাত্ৰ মূলধনৰ অনুপাত, A ৰ আধা উলিওৱা কথাটো এৰি দিছে' % o['en'])
            else:
                bits.append('%s আধা উলিওৱাৰ পিছৰ অনুপাত নহয়' % o['en'])
    return bits


def check_as(kind, a, ans):
    if kind in PROFIT or kind == 'working':
        sh, total = shares(kind, a)
        return ('পৰীক্ষা: দুয়োৰে অংশ যোগ কৰিলে %s + %s = %s, আৰু প্ৰশ্নই সোধা অংশ %s।'
                % (int(sh['A']), int(sh['B']), int(total), int(ans)))
    if kind == 'ratio_total':
        return 'পৰীক্ষা: A ৰ %s ভাগ %s ভাগৰ পৰা %s হয়, যি প্ৰশ্নত দিয়া সংখ্যা।' % (a[0], a[0] + a[1], a[2])
    if kind == 'third_ratio':
        return 'পৰীক্ষা: তৃতীয় অংশীদাৰৰ %s ভাগ %s ভাগৰ পৰা %s হয়, যি প্ৰশ্নত দিয়া সংখ্যা।' % (a[2], a[0] + a[1] + a[2], a[3])
    if kind == 'find_months':
        return 'পৰীক্ষা: t = %s হ\'লে দাবী দুটা %s আৰু %s, যি %s : %s অনুপাত দিয়ে।' % (
            int(ans), a[0] * a[1], a[2] * int(ans), a[3], a[4])
    if kind == 'find_cap':
        return 'পৰীক্ষা: B = %s হ\'লে দাবী দুটা %s আৰু %s, যি %s : %s অনুপাত দিয়ে।' % (
            int(ans), a[0] * a[1], int(ans) * a[2], a[3], a[4])
    if kind == 'ratio_cap':
        return 'পৰীক্ষা: %s : %s ৰ সৰল ৰূপ %s, যি উত্তৰটো।' % (a[0] * a[1], a[2] * a[3],
                                                        reduce_pair(a[0] * a[1], a[2] * a[3]))
    if kind == 'withdraw':
        return 'পৰীক্ষা: A ৰ %s আৰু B ৰ %s ৰ অনুপাত %s, যি উত্তৰটো।' % (a[0] * 9, a[1] * 12,
                                                                reduce_pair(a[0] * 9, a[1] * 12))
    return ''


def explain_as(kind, a, ans):
    if kind == 'two_cap':
        return ('লাভ মূলধনৰ অনুপাতত ভাগ হয়, কাৰণ দুয়োৰে টকা একেই সময় ধৰি লগা হৈ থাকে। %s : %s ৰ সৰল ৰূপ %s, '
                'গতিকে A ৰ অংশ %s x %s/%s = %s।'
                % (a[0], a[1], reduce_pair(a[0], a[1]), a[2], a[0] // gcd(a[0], a[1]),
                   (a[0] + a[1]) // gcd(a[0], a[1]), int(ans)))
    if kind == 'cap_time':
        return ('অংশীদাৰৰ দাবী মূলধন x মাহ, কাৰণ যিজন বেছি মাহ ধৰি টকা ৰাখে তেওঁ বেছি সময়ৰ বাবে লাভত অংশীদাৰ হয়। '
                'A = %s x %s = %s, B = %s x %s = %s, অনুপাত %s, গতিকে A ৰ অংশ %s।'
                % (a[0], a[1], a[0] * a[1], a[2], a[3], a[2] * a[3],
                   reduce_pair(a[0] * a[1], a[2] * a[3]), int(ans)))
    if kind == 'ratio_total':
        return ('A ৰ ওচৰত %s ভাগৰ %s ভাগ আছে, গতিকে এভাগ %s ÷ %s = %s আৰু মুঠ %s ভাগ %s। দুয়োৰে অংশ যোগ কৰিলে '
                'মুঠ লাভেই ওলায়, সেয়ে উত্তৰটো মিলি যায়।'
                % (a[0] + a[1], a[0], a[2], a[0], a[2] // a[0], a[0] + a[1], int(ans)))
    if kind == 'third_ratio':
        return ('তৃতীয় অংশীদাৰৰ ওচৰত %s ভাগৰ %s ভাগ, গতিকে এভাগ %s আৰু মুঠ %s ভাগ %s। এভাগৰ পৰা গোটেই লাভ '
                'উলিয়াব পাৰি, কাৰণ অনুপাতৰ সদস্যবোৰৰ যোগফলেই মুঠ ভাগ।'
                % (a[0] + a[1] + a[2], a[2], a[3] // a[2], a[0] + a[1] + a[2], int(ans)))
    if kind == 'three_cap':
        g = gcd(gcd(a[0], a[1]), a[2])
        return ('তিনিও একেই সময় ধৰি টকা ৰখাৰ বাবে মূলধনৰ অনুপাতেই লাভৰ অনুপাত। %s : %s : %s সৰল হৈ '
                '%s : %s : %s, মুঠ %s ভাগ, গতিকে A ৰ অংশ %s x %s/%s = %s।'
                % (a[0], a[1], a[2], a[0] // g, a[1] // g, a[2] // g, (a[0] + a[1] + a[2]) // g, a[3],
                   a[0] // g, (a[0] + a[1] + a[2]) // g, int(ans)))
    if kind == 'late_join':
        return ('A এ বছৰৰ আৰম্ভণিৰ পৰা গোটেই বাৰ মাহ টকা ৰাখে: %s x 12 = %s, B এ পিছত যোগ দি মাত্ৰ %s মাহ: '
                '%s x %s = %s, সেয়ে B ৰ দাবী কম। অনুপাত %s, গতিকে A ৰ অংশ %s।'
                % (a[0], a[0] * 12, 12 - a[1], a[2], 12 - a[1], a[2] * (12 - a[1]),
                   reduce_pair(a[0] * 12, a[2] * (12 - a[1])), int(ans)))
    if kind == 'find_months':
        return ('অংশ মূলধন x মাহৰ অনুপাতত ভাগ হয়, গতিকে %s : %s = %s x %s : %s x t। হৰণ কৰি t উলিয়ালে t = %s।'
                % (a[3], a[4], a[0], a[1], a[2], int(ans)))
    if kind == 'find_cap':
        return ('অংশ মূলধন x মাহৰ অনুপাতত ভাগ হয়, গতিকে %s : %s = %s x %s : B x %s। B ৰ বাবে সমাধান কৰিলে '
                'B = %s।' % (a[3], a[4], a[0], a[1], a[2], int(ans)))
    if kind == 'ratio_cap':
        return ('মাহেৰে পূৰণ কৰাৰ পিছতহে দুয়োৰে টকা তুলনীয় হয়: A ৰ মূলধন-মাহ %s x %s = %s, B ৰ %s x %s = %s, '
                'আৰু %s : %s সৰল হৈ %s।'
                % (a[0], a[1], a[0] * a[1], a[2], a[3], a[2] * a[3], a[0] * a[1], a[2] * a[3],
                   reduce_pair(a[0] * a[1], a[2] * a[3])))
    if kind == 'working':
        return ('কৰ্মী অংশীদাৰে কামৰ বাবে দৰমহা পায়, আৰু সেই দৰমহা লাভৰ পৰা বাদ দিহে বাকী অংশ মূলধন অনুপাতত ভাগ '
                'হয়। %s - %s = %s বাকী থাকে, যি %s অনুপাতত ভাগ হয়, গতিকে A ৰ মুঠ আয় %s।'
                % (a[3], a[2], a[3] - a[2], reduce_pair(a[0], a[1]), int(ans)))
    if kind == 'changing':
        am = a[0] * a[1] + a[2] * a[3]
        return ('A ৰ মূলধন বছৰৰ মাজত সলনি হোৱাৰ বাবে দুয়ো সময়ছোৱা বেলেগে হিচাপি যোগ কৰা হয়: %s x %s + %s x %s = '
                '%s, B ৰ %s x 12 = %s, অনুপাত %s, গতিকে A ৰ অংশ %s।'
                % (a[0], a[1], a[2], a[3], am, a[4], a[4] * 12, reduce_pair(am, a[4] * 12), int(ans)))
    if kind == 'withdraw':
        return ('A এ বছৰৰ প্ৰথম ছমাহ %s ৰাখে আৰু পিছৰ ছমাহত তাৰ আধা %s, গতিকে A ৰ মূলধন-মাহ %s, B ৰ %s, '
                'আৰু অনুপাত %s।'
                % (a[0], a[0] // 2, a[0] * 9, a[1] * 12, reduce_pair(a[0] * 9, a[1] * 12)))
    return ''


def wrong_as(kind, a, ans, opts, key):
    sh, total = shares(kind, a)
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        v = o.get('_val')
        name = o['en']
        if kind in PROFIT:
            if v == sh.get('B'):
                bits.append('%s B ৰ অংশ' % name)
            elif v == total:
                bits.append('%s গোটেই লাভ, A ৰ ভাগ নহয়' % name)
            elif v == ans * 2:
                bits.append('%s উত্তৰৰ দুগুণ' % name)
            elif v == ans / 2:
                bits.append('%s উত্তৰৰ আধা' % name)
            else:
                bits.append('%s অনুপাতে নিদিয়া মান' % name)
        elif kind == 'working':
            if v == a[2]:
                bits.append('%s মাত্ৰ দৰমহা' % name)
            elif v == sh.get('B'):
                bits.append('%s B ৰ অংশ' % name)
            else:
                bits.append('%s দৰমহা বাদ নিদিয়াকৈ হিচাপ কৰা মান' % name)
        elif kind in ('ratio_total', 'third_ratio'):
            if v == Fr(a[-1]):
                bits.append('%s প্ৰশ্নত দিয়া অংশ, মুঠ নহয়' % name)
            elif v == total / 2:
                bits.append('%s মুঠৰ আধা' % name)
            elif v == total * 2:
                bits.append('%s মুঠৰ দুগুণ' % name)
            elif v == sh.get('B'):
                bits.append('%s মাত্ৰ B ৰ অংশ' % name)
            elif v == sh.get('A'):
                bits.append('%s মাত্ৰ A ৰ অংশ, গোটেই লাভ নহয়' % name)
            elif v == total - Fr(a[-1]):
                bits.append('%s মুঠৰ পৰা প্ৰশ্নত দিয়া অংশ বাদ দিয়া মান' % name)
            elif v == total + Fr(a[-1]):
                bits.append('%s মুঠৰ লগত সেই অংশ দুবাৰ যোগ কৰা মান' % name)
            elif v == total - total / (a[0] + a[1] + a[2] if kind == 'third_ratio' else a[0] + a[1]):
                bits.append('%s মুঠৰ পৰা এভাগ বাদ দিয়া মান' % name)
            else:
                bits.append('%s মুঠ নহয়' % name)
        elif kind in ('find_months', 'find_cap'):
            bits.append('%s ৰে দুয়ো দাবী %s : %s নহয়' % (name, a[3], a[4]))
        elif kind == 'ratio_cap':
            bits.append('%s মূলধন x মাহৰ সৰল ৰূপ নহয়' % name)
        else:
            bits.append('%s হিচাপৰ মান নহয়' % name)
    return bits


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    scaled, refixed, bad = [], [], []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed'))
            continue
        if kind in PROFIT and a[-1] >= 10 ** 7:
            old = a[-1]
            new = old // 1000
            a = a[:-1] + (new,)
            for field in ('en', 'as'):
                q['q'][field] = re.sub(r'(?<!\d)%d(?!\d)' % old, str(new), q['q'][field])
            scaled.append((i, old, new))
        ans = answer(kind, a)
        key = q['correct']
        if kind in ('ratio_cap', 'withdraw'):
            body, check = explain(kind, a, ans)
            bits = ratio_wrong(kind, a, q['options'], key)
            en = body + ' The other options fail the same test: ' + '; '.join(bits) + '. ' + check
            as_ = (explain_as(kind, a, ans) + ' বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' +
                   '; '.join(ratio_wrong_as(kind, a, q['options'], key)) + '। ' + check_as(kind, a, ans))
            q['explanation'] = {'en': en, 'as': as_}
            continue
        for o in q['options']:
            try:
                o['_val'] = Fr(o['en'].replace(',', '').replace('₹', '').strip())
            except Exception:
                o['_val'] = None
        ans = Fr(ans)
        if ans.denominator != 1:
            bad.append((i, 'not whole', str(ans)))
            continue
        stray = [j for j, o in enumerate(q['options']) if o['_val'] is not None and o['_val'] != ans
                 and abs(o['_val'] - ans) == 1]
        if q['options'][key]['_val'] != ans or stray or i in [x[0] for x in scaled]:
            if not fix_options(q, kind, a, ans):
                bad.append((i, 'no distractors'))
                continue
            refixed.append(i)
            for o in q['options']:
                o['_val'] = Fr(o['en'])
        body, check = explain(kind, a, ans)
        en = (body + ' The other options fail the same test: ' +
              '; '.join(wrong_bits(kind, a, ans, q['options'], key)) + '. ' + check)
        other = ''
        sh, total = shares(kind, a)
        if sh:
            pairs = [(k, v) for k, v in sh.items() if v != ans]
            if pairs:
                other = (' আনজনৰ অংশ %s হয়, আৰু দুয়োৰে যোগফল %s।'
                         % (' আৰু '.join('%s = %s' % (k, int(v)) for k, v in pairs), int(total)))
        as_ = (explain_as(kind, a, ans) + other + ' বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' +
               '; '.join(wrong_as(kind, a, ans, q['options'], key)) + '। ' + check_as(kind, a, ans))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('scaled', len(scaled), scaled[:3])
    print('options refixed', len(refixed))
    print('unresolved', bad)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
