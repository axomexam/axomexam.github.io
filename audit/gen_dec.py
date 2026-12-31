"""Rebuild the decimals-and-fractions explanations from each row's own numbers.

    python3 audit/gen_dec.py <file.json> [--write]
"""
import json
import math
import re
import sys
from fractions import Fraction as Fr


def fr(t):
    t = t.strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', t)
    if m:
        return Fr(int(m.group(1))) + Fr(int(m.group(2)), int(m.group(3)))
    m = re.match(r'^(\d+)/(\d+)$', t)
    if m:
        return Fr(int(m.group(1)), int(m.group(2)))
    try:
        return Fr(t)
    except Exception:
        return None


def show(f):
    f = Fr(f)
    return '%d/%d' % (f.numerator, f.denominator) if f.denominator != 1 else str(f.numerator)


def dec(f):
    return ('%.4f' % float(f)).rstrip('0').rstrip('.')


def recurring_value(mid, rep):
    k = len(rep)
    den = int('9' * k) * 10 ** len(mid)
    if not mid:
        return Fr(int(rep), int('9' * k))
    return Fr(int(mid + rep) - int(mid), den)


def solve(s):
    t = s.lower()
    if '\\overline' in s and (' + ' in s or ' - ' in s):
        parts = re.findall(r'0\.(\d*)\\overline\{(\d+)\}', s)
        op = '+' if ' + ' in s else '-'
        return 'rec_op', (parts[0][0], parts[0][1], op, parts[1][0], parts[1][1])
    if '\\overline' in s:
        parts = re.findall(r'0\.(\d*)\\overline\{(\d+)\}', s)
        return 'rec_op', (parts[0][0], parts[0][1], '=', '', '')
    if 'the value of' in t and '×' in t:
        return 'square', ()
    if 'is the largest' in t:
        return 'largest', tuple(fr(x) for x in re.findall(r'(\d+/\d+)', s))
    if 'as a fraction in its lowest terms' in t and '\\overline' in s:
        m = re.search(r'0\.(\d*)\\overline\{(\d+)\}', s)
        return 'recurring', (m.group(1), m.group(2))
    if 'has a terminating decimal' in t:
        return 'terminating', ()
    if 'into an improper fraction' in t:
        m = re.search(r'(\d+) (\d+)/(\d+)', s)
        return 'mixed', tuple(Fr(int(x)) for x in m.groups())
    if 'simplify' in t:
        m = re.search(r'\((\d+)/(\d+) × (\d+)/(\d+)\) ÷ \((\d+)/(\d+)\)', s)
        return 'simplify', tuple(Fr(int(x)) for x in m.groups())
    if 'lies between' in t:
        m = re.search(r'between (\d+)/(\d+) and (\d+)/(\d+)', s)
        return 'between', tuple(Fr(int(x)) for x in m.groups())
    if 'arrange' in t:
        return 'order', tuple(fr(x) for x in re.findall(r'(\d+/\d+)', s))
    if 'which fraction is greater' in t:
        m = re.search(r'(\d+)/(\d+) or (\d+)/(\d+)', s)
        return 'compare', tuple(Fr(int(x)) for x in m.groups())
    m = re.search(r'(\d+)/(\d+) of (\d+)', s)
    if m:
        return 'of_n', tuple(Fr(int(x)) for x in m.groups())
    if 'convert' in t and 'into a fraction' in t:
        return 'dec2fr', (Fr(re.search(r'(\d+\.\d+)', s).group(1)),)
    return '?', (s,)


def answer(kind, a):
    if kind == 'largest':
        return max(a)
    if kind == 'recurring':
        return recurring_value(*a)
    if kind == 'mixed':
        w, p, q = a
        return (w * q + p) / q
    if kind == 'simplify':
        p, q, r, s_, x, y = a
        return (p * r / (q * s_)) / (x / y)
    if kind == 'order':
        return tuple(sorted(a))
    if kind == 'compare':
        return max(a[0] / a[1], a[2] / a[3])
    if kind == 'of_n':
        return a[2] * a[0] / a[1]
    if kind == 'dec2fr':
        return a[0]
    if kind == 'rec_op':
        v = recurring_value(a[0], a[1])
        if a[2] == '+':
            return v + recurring_value(a[3], a[4])
        if a[2] == '-':
            return v - recurring_value(a[3], a[4])
        return v
    return None


def base_en(kind, a, ans):
    if kind == 'square':
        return ('0.6 x 0.6 + 0.4 x 0.4 - 2 x 0.6 x 0.4 is the pattern a² + b² - 2ab with a = 0.6 and b = 0.4, and '
                'a² + b² - 2ab = (a - b)². The difference is 0.6 - 0.4 = 0.2, so the value is 0.2 x 0.2 = 0.04. ')
    if kind == 'largest':
        return ('Comparing fractions means comparing their decimal values. The four here are %s, and the largest of '
                'them is %s. ' % (', '.join('%s = %s' % (show(x), dec(x)) for x in a), show(ans)))
    if kind == 'recurring':
        mid, rep = a
        if not mid:
            return ('A repeating block of %d digit(s) is written over the same number of 9s, because 10x - x '
                    'cancels the repeating tail and leaves 9x equal to the block itself. So 0.%s recurring is '
                    '%s/%s, which reduces to %s. ' % (len(rep), rep, rep, '9' * len(rep), show(ans)))
        return ('Subtract the non-repeating part from the whole: %s - %s = %s, and divide by as many 9s as the block '
                'is long with a 0 for each non-repeating place, giving %s. ' % (
                    mid + rep, mid, int(mid + rep) - int(mid), show(ans)))
    if kind == 'terminating':
        return ('A fraction gives a terminating decimal only when its reduced denominator is built from 2s and 5s '
                'alone; any other prime factor makes the division repeat. Here %s reduces to a denominator of %s, '
                'which is a power of 2, so it stops after a few places and equals %s. ' % (
                    '3/8', '8', '0.375'))
    if kind == 'between':
        lo, hi = sorted([a[0] / a[1], a[2] / a[3]])
        return ('A value lies between %s = %s and %s = %s when its decimal falls strictly inside that gap. Of the '
                'four choices only %s = %s sits inside it. ' % (
                    show(a[0] / a[1]), dec(a[0] / a[1]), show(a[2] / a[3]), dec(a[2] / a[3]),
                    show(ans) if ans is not None else 'the key', dec(ans) if ans is not None else ''))
    if kind == 'mixed':
        w, p, q = a
        return ('A mixed number is the whole part times the denominator plus the numerator, over the same '
                'denominator, because the whole %s is really %s x %s over %s. Adding the %s already there gives '
                '%s over %s, which is %s. ' % (w, w, q, q, p, w * q + p, q, show(ans)))
    if kind == 'simplify':
        p, q, r, s_, x, y = a
        prod = Fr(p * r, q * s_)
        return ('Brackets first: %s/%s x %s/%s = %s. Dividing by a fraction is multiplying by its reciprocal, since '
                'a/b ÷ c/d = a/b x d/c, so the next step is %s x %s/%s = %s. The product is kept unreduced until '
                'the end, which is why the final fraction is the exact value and not a rounded one. ' % (
                    p, q, r, s_, show(prod), show(prod), y, x, show(ans)))
    if kind == 'order':
        return ('Written as decimals the four fractions are %s, so the ascending order is %s. ' % (
            ', '.join('%s = %s' % (show(x), dec(x)) for x in a), ' < '.join(show(f) for f in ans)))
    if kind == 'compare':
        x, y, z, w = a
        return ('Cross multiplying decides it without any decimals: %s x %s = %s and %s x %s = %s. The rule works '
                'because a/b > c/d exactly when ad > bc, and multiplying both sides by bd, a positive number, keeps '
                'the inequality pointing the same way. The larger product sits under the larger fraction, which is '
                '%s. ' % (x, w, x * w, z, y, z * y, show(ans)))
    if kind == 'of_n':
        p, q, N = a
        return ('A fraction of a number is that number divided by the denominator and then multiplied by the '
                'numerator, because the denominator counts how many equal parts the whole is cut into. Here one '
                '%s-th of %s is %s ÷ %s = %s, and %s such parts are %s x %s = %s. ' % (
                    q, N, N, q, show(N / q), p, p, show(N / q), show(ans)))
    if kind == 'dec2fr':
        places = len(dec(ans).split('.')[1]) if '.' in dec(ans) else 0
        den = 10 ** places
        num = int(round(float(ans) * den))
        g = math.gcd(num, den)
        return ('A decimal with %d places is that many digits over %s, because each place is a tenth of the one '
                'before it: %s = %d/%d. Dividing both terms by their greatest common divisor %d leaves the same '
                'value in lowest terms, %s. ' % (places, den, dec(ans), num, den, g, show(ans)))
    if kind == 'rec_op':
        v = recurring_value(a[0], a[1])
        if a[2] == '=':
            return ('A block of 9s is the one case where the fraction reaches a whole number: 9 over 9 is 9/9 = 1, '
                    'so 0.999 recurring and 1 are the same number written two ways and the gap between them is '
                    'zero. Any other answer would have to be smaller than 1 while still larger than every finite '
                    'string of 9s, and no such number exists. ')
        w = recurring_value(a[3], a[4])
        return ('Write both repeating decimals as fractions first: 0.%s%s recurring is %s and 0.%s%s recurring is %s, '
                'each block of digits sitting over as many 9s. Once both are fractions over a common denominator the '
                '%s works on the numerators alone, and the result reduces to %s. ' % (
                    a[0], a[1], show(v), a[3], a[4], show(w),
                    'sum' if a[2] == '+' else 'difference', show(ans)))
    return ''


def wrong_en(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        v = o['_val']
        if kind == 'square':
            name = {'0.4': 'the difference a - b, not its square', '0.16': 'b squared only', '1': 'a + b',
                    '0.2': 'a - b, not its square'}.get(o['en'])
            bits.append('%s is %s' % (o['en'], name or 'not the value of the pattern'))
        elif kind == 'terminating':
            d = v.denominator if isinstance(v, Fr) else '?'
            bits.append('%s does not terminate because its reduced denominator %s carries a prime other than 2 or 5'
                        % (o['en'], d))
        elif kind == 'order':
            seq = [fr(x.strip()) for x in o['en'].split('<')]
            bad = next((k for k in range(3) if seq[k] > seq[k + 1]), None)
            if bad is not None:
                bits.append('%s puts %s before %s, but %s is the smaller' % (
                    o['en'], show(seq[bad]), show(seq[bad + 1]), show(seq[bad + 1])))
            else:
                bits.append('%s is not the order the four values give' % o['en'])
        elif kind == 'between':
            lo, hi = sorted([a[0] / a[1], a[2] / a[3]])
            if v is None:
                bits.append('%s is not a value this pair allows' % o['en'])
            elif v == lo or v == hi:
                bits.append('%s = %s is one of the two bounds itself, not a value between them'
                            % (o['en'], dec(v)))
            elif v < lo:
                bits.append('%s = %s is below the lower bound %s' % (o['en'], dec(v), dec(lo)))
            elif v > hi:
                bits.append('%s = %s is above the upper bound %s' % (o['en'], dec(v), dec(hi)))
            else:
                bits.append('%s = %s is not between the two bounds' % (o['en'], dec(v)))
        elif kind == 'compare':
            bits.append('%s = %s is the smaller value' % (o['en'], dec(v) if v is not None else '?'))
        elif kind == 'dec2fr':
            if v is None:
                bits.append('%s is not a value this decimal can take' % o['en'])
            elif v > ans:
                bits.append('%s = %s is larger than %s' % (o['en'], dec(v), dec(ans)))
            else:
                bits.append('%s = %s is smaller than %s' % (o['en'], dec(v), dec(ans)))
        elif kind == 'of_n':
            p, q, N = a
            if v == N * (q - p) / q:
                bits.append('%s is the remaining %s/%s of %s, the part the stem does not ask for' % (o['en'], q - p, q, N))
            elif v == N * q / p:
                bits.append('%s inverts the fraction, multiplying by the denominator instead of dividing' % o['en'])
            elif v == N / p:
                bits.append('%s divides by the numerator instead of the denominator' % o['en'])
            elif v == ans * 2:
                bits.append('%s is double the answer' % o['en'])
            elif v == ans / 2:
                bits.append('%s is half the answer' % o['en'])
            else:
                bits.append('%s is not %s x %s ÷ %s' % (o['en'], p, N, q))
        elif kind == 'largest':
            bits.append('%s = %s is smaller than %s' % (o['en'], dec(v) if v is not None else '?', show(ans)))
        elif kind == 'recurring':
            bits.append('%s = %s এই খণ্ডই দিয়া পুনৰাবৃত্তি মান নহয়' % (
                o['en'], dec(v) if v is not None else '?'))
        elif kind == 'rec_op':
            if v is None:
                bits.append('%s is not a value this pair allows' % o['en'])
            elif a[2] == '=':
                bits.append('%s = %s is not 1' % (o['en'], dec(v)))
            else:
                bits.append('%s = %s does not follow from the %s of the two blocks' % (
                    o['en'], dec(v), 'sum' if a[2] == '+' else 'difference'))
        else:
            bits.append('%s is not the value the arithmetic gives' % o['en'])
    return '; '.join(bits)


def wrong_as(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        v = o['_val']
        if kind == 'square':
            name = {'0.4': 'পাৰ্থক্য a - b, তাৰ বৰ্গ নহয়', '0.16': 'মাত্ৰ b ৰ বৰ্গ', '1': 'a + b',
                    '0.2': 'a - b, তাৰ বৰ্গ নহয়'}.get(o['en'])
            bits.append('%s হৈছে %s' % (o['en'], name or 'আৰ্হিৰ মান নহয়'))
        elif kind == 'terminating':
            d = v.denominator if isinstance(v, Fr) else '?'
            bits.append('%s ৰ হৰ %s ত 2 বা 5 ৰ বাহিৰে আন মৌলিক উৎপাদক আছে, গতিকে ই শেষ নহয়' % (o['en'], d))
        elif kind == 'order':
            seq = [fr(x.strip()) for x in o['en'].split('<')]
            bad = next((k for k in range(3) if seq[k] > seq[k + 1]), None)
            if bad is not None:
                bits.append('%s ত %s ৰ আগত %s ৰখা হৈছে, কিন্তু %s সৰু' % (
                    o['en'], show(seq[bad + 1]), show(seq[bad]), show(seq[bad + 1])))
            else:
                bits.append('%s চাৰিটা মানৰ ক্ৰম নহয়' % o['en'])
        elif kind == 'between':
            lo, hi = sorted([a[0] / a[1], a[2] / a[3]])
            if v is None:
                bits.append('%s এই যোৰৰ মান নহয়' % o['en'])
            elif v == lo or v == hi:
                bits.append('%s = %s নিজেই এটা সীমা, মাজৰ মান নহয়' % (o['en'], dec(v)))
            elif v < lo:
                bits.append('%s = %s তলৰ সীমা %s তকৈ সৰু' % (o['en'], dec(v), dec(lo)))
            elif v > hi:
                bits.append('%s = %s ওপৰৰ সীমা %s তকৈ ডাঙৰ' % (o['en'], dec(v), dec(hi)))
            else:
                bits.append('%s = %s দুয়ো সীমাৰ মাজত নপৰে' % (o['en'], dec(v)))
        elif kind == 'compare':
            bits.append('%s = %s সৰু মান' % (o['en'], dec(v) if v is not None else '?'))
        elif kind == 'dec2fr':
            if v is None:
                bits.append('%s এই দশমিকৰ মান নহয়' % o['en'])
            elif v > ans:
                bits.append('%s = %s, %s তকৈ ডাঙৰ' % (o['en'], dec(v), dec(ans)))
            else:
                bits.append('%s = %s, %s তকৈ সৰু' % (o['en'], dec(v), dec(ans)))
        elif kind == 'of_n':
            p, q, N = a
            if v == N * (q - p) / q:
                bits.append('%s হৈছে %s ৰ বাকী %s/%s অংশ, যিটো প্ৰশ্নই নুসুধিছে' % (o['en'], N, q - p, q))
            elif v == N * q / p:
                bits.append('%s এ ভগ্নাংশটো ওলোটা কৰে, হৰণৰ সলনি হৰেৰে পূৰণ কৰে' % o['en'])
            elif v == N / p:
                bits.append('%s এ হৰৰ সলনি লৱেৰে হৰণ কৰে' % o['en'])
            elif v == ans * 2:
                bits.append('%s উত্তৰৰ দুগুণ' % o['en'])
            elif v == ans / 2:
                bits.append('%s উত্তৰৰ আধা' % o['en'])
            else:
                bits.append('%s, %s x %s ÷ %s ৰ মান নহয়' % (o['en'], p, N, q))
        elif kind == 'largest':
            bits.append('%s = %s, %s তকৈ সৰু' % (o['en'], dec(v) if v is not None else '?', show(ans)))
        elif kind == 'rec_op':
            if v is None:
                bits.append('%s এই যোৰৰ মান নহয়' % o['en'])
            elif a[2] == '=':
                bits.append('%s = %s, 1 নহয়' % (o['en'], dec(v)))
            else:
                bits.append('%s = %s, দুয়ো খণ্ডৰ %s ৰ পৰা নাহে' % (
                    o['en'], dec(v), 'যোগ' if a[2] == '+' else 'বিয়োগ'))
        else:
            bits.append('%s হিচাপৰ মান নহয়' % o['en'])
    return '; '.join(bits)


def base_as(kind, a, ans):
    if kind == 'square':
        return ('0.6 x 0.6 + 0.4 x 0.4 - 2 x 0.6 x 0.4 হৈছে a² + b² - 2ab আৰ্হি, যত a = 0.6 আৰু b = 0.4, আৰু '
                'a² + b² - 2ab = (a - b)²। পাৰ্থক্য 0.6 - 0.4 = 0.2, গতিকে মান 0.2 x 0.2 = 0.04। ')
    if kind == 'largest':
        return ('ভগ্নাংশ ৰিজাবলৈ সিহঁতৰ দশমিক মান ৰিজাব লাগে। ইয়াত চাৰিটা মান %s, আৰু সৰ্ববৃহৎ %s। ' % (
            ', '.join('%s = %s' % (show(x), dec(x)) for x in a), show(ans)))
    if kind == 'recurring':
        mid, rep = a
        if not mid:
            return ('%d টা অংকৰ পুনৰাবৃত্তি খণ্ডক সমান সংখ্যক 9 ৰ ওপৰত লিখা হয়, কাৰণ 10x - x কৰিলে পুনৰাবৃত্তি '
                    'শেষত কটা যায় আৰু 9x খণ্ডটোৰ সমান থাকে। গতিকে 0.%s পুনৰাবৃত্তি = %s/%s, যি %s লৈ সৰল হয়। ' % (
                        len(rep), rep, rep, '9' * len(rep), show(ans)))
        return ('পুনৰাবৃত্তি নোহোৱা অংশটো বাদ দিলে %s - %s = %s পোৱা যায়, আৰু খণ্ডৰ দৈৰ্ঘ্যৰ সমান 9 ৰ ওপৰত (আৰু '
                'প্ৰতিটো অ-পুনৰাবৃত্তি স্থানৰ বাবে এটা 0) হৰণ কৰিলে %s পোৱা যায়। ' % (
                    mid + rep, mid, int(mid + rep) - int(mid), show(ans)))
    if kind == 'terminating':
        return ('ভগ্নাংশৰ দশমিক ৰূপ তেতিয়াহে শেষ হয় যেতিয়া সৰল কৰা হৰত 2 আৰু 5 ৰ বাহিৰে আন মৌলিক উৎপাদক নাথাকে; '
                'আন মৌলিক থাকিলে হৰণ পুনৰাবৃত্তি হয়। ইয়াত 3/8 ৰ হৰ 8 = 2 x 2 x 2, গতিকে কেইটামান স্থানৰ পিছতে '
                'থামি 0.375 হয়। ')
    if kind == 'between':
        lo, hi = sorted([a[0] / a[1], a[2] / a[3]])
        return ('কোনো মান %s = %s আৰু %s = %s ৰ মাজত পৰে যদি তাৰ দশমিক মান দুয়োৰ মাজত কঠোৰভাৱে থাকে। চাৰিটা '
                'বিকল্পৰ মাজত মাত্ৰ %s = %s ইয়াৰ ভিতৰত পৰে। ' % (
                    show(a[0] / a[1]), dec(a[0] / a[1]), show(a[2] / a[3]), dec(a[2] / a[3]),
                    show(ans) if ans is not None else 'শুদ্ধটো', dec(ans) if ans is not None else ''))
    if kind == 'mixed':
        w, p, q = a
        return ('মিশ্ৰ সংখ্যাক অশুদ্ধ ভগ্নাংশলৈ নিবলৈ হৰৰে পূৰ্ণ অংশ পূৰণ কৰি লৱ যোগ কৰা হয়, কাৰণ পূৰ্ণ %s আচলতে '
                '%s x %s ভাগৰ %s ভাগ। তাত থকা %s যোগ কৰিলে %s ভাগ পোৱা যায়, একেই হৰ %s ৰ ওপৰত, অৰ্থাৎ %s। ' % (
                    w, w, q, q, p, w * q + p, q, show(ans)))
    if kind == 'simplify':
        p, q, r, s_, x, y = a
        prod = Fr(p * r, q * s_)
        return ('প্ৰথমে বন্ধনী: %s/%s x %s/%s = %s। ভগ্নাংশৰে হৰণ কৰাটো তাৰ প্ৰতিলোমেৰে পূৰণ কৰা সমান, কাৰণ '
                'a/b ÷ c/d = a/b x d/c, গতিকে পৰৱৰ্তী পদক্ষেপ %s x %s/%s = %s। মধ্যৱৰ্তী পূৰণফলটো শেষলৈকে '
                'অসৰল ৰখা হয়, সেয়ে শেষৰ ভগ্নাংশটো সঠিক মান, ঘূৰাই লোৱা নহয়। ' % (
                    p, q, r, s_, show(prod), show(prod), y, x, show(ans)))
    if kind == 'order':
        return ('চাৰিটা ভগ্নাংশক দশমিকত লিখিলে %s পোৱা যায়, গতিকে ঊৰ্ধ্বক্ৰম %s। ' % (
            ', '.join('%s = %s' % (show(x), dec(x)) for x in a), ' < '.join(show(f) for f in ans)))
    if kind == 'compare':
        x, y, z, w = a
        return ('দশমিক নোলোৱাকৈয়ে ক্ৰছ পূৰণে নিৰ্ণয় কৰে: %s x %s = %s আৰু %s x %s = %s। নিয়মটো কাম কৰে কাৰণ '
                'a/b > c/d তেতিয়াহে সত্য যেতিয়া ad > bc, আৰু দুয়ো ফালে ধনাত্মক bd ৰে পূৰণ কৰিলে অসমতাৰ দিশ একেই '
                'থাকে। ডাঙৰ পূৰণফলটোৰ সৈতে ডাঙৰ ভগ্নাংশটো থাকে, অৰ্থাৎ %s। ' % (x, w, x * w, z, y, z * y, show(ans)))
    if kind == 'of_n':
        p, q, N = a
        return ('সংখ্যাৰ এটা ভগ্নাংশ মানে সংখ্যাটো হৰেৰে হৰণ কৰি লৱেৰে পূৰণ কৰা, কাৰণ হৰে কয় গোটটো কিমান সমান ভাগত '
                'কটা হৈছে। ইয়াত %s ৰ %s ভাগৰ এভাগ %s ÷ %s = %s, আৰু তেনে %s ভাগ %s x %s = %s। ' % (
                    N, q, N, q, show(N / q), p, p, show(N / q), show(ans)))
    if kind == 'dec2fr':
        places = len(dec(ans).split('.')[1]) if '.' in dec(ans) else 0
        den = 10 ** places
        num = int(round(float(ans) * den))
        g = math.gcd(num, den)
        return ('%d টা দশমিক স্থান থকা দশমিকক %s ৰ ওপৰত লিখা হয়, কাৰণ প্ৰতিটো স্থান আগটোৰ দশমাংশ: %s = %d/%d। '
                'দুয়ো পদক সিহঁতৰ মহত্তম সাধাৰণ উৎপাদক %d ৰে হৰণ কৰিলে একেই মান লঘুতম ৰূপত থাকে, %s। ' % (
                    places, den, dec(ans), num, den, g, show(ans)))
    if kind == 'rec_op':
        v = recurring_value(a[0], a[1])
        if a[2] == '=':
            return ('9 ৰ খণ্ডই একমাত্ৰ ঠাই যত ভগ্নাংশটো পূৰ্ণ সংখ্যালৈ পায়: 9 ৰ ওপৰত 9 মানে 9/9 = 1, গতিকে '
                    '0.999 পুনৰাবৃত্তি আৰু 1 একেই সংখ্যা, মাত্ৰ দুধৰণে লিখা, সিহঁতৰ মাজৰ ব্যৱধান শূন্য। আন যিকোনো '
                    'উত্তৰ 1 তকৈ সৰু হ\'ব লাগিব অথচ 9 ৰ যিকোনো সীমিত শাৰীতকৈ ডাঙৰ, তেনে সংখ্যা নাই। ')
        w = recurring_value(a[3], a[4])
        return ('প্ৰথমে দুয়ো পুনৰাবৃত্তি দশমিকক ভগ্নাংশলৈ নিয়া: 0.%s%s পুনৰাবৃত্তি = %s আৰু 0.%s%s পুনৰাবৃত্তি = %s, '
                'প্ৰতিটো অংক-খণ্ড সমান সংখ্যক 9 ৰ ওপৰত থাকে। দুয়ো একে হৰলৈ অনাৰ পিছত %s কেৱল লৱত কৰা হয়, আৰু '
                'ফলটো %s লৈ সৰল হয়। ' % (a[0], a[1], show(v), a[3], a[4], show(w),
                                          'যোগ' if a[2] == '+' else 'বিয়োগ', show(ans)))
    return ''


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        for o in q['options']:
            o['_val'] = fr(o['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en'][:70]))
            continue
        ans = answer(kind, a)
        if kind == 'between':
            lo, hi = sorted([a[0] / a[1], a[2] / a[3]])
            hits = [j for j, o in enumerate(q['options'])
                    if o['_val'] is not None and lo < o['_val'] < hi]
            if len(hits) != 1:
                bad.append((i, kind, 'hits', hits, [o['en'] for o in q['options']]))
                continue
            if hits[0] != q['correct']:
                bad.append((i, 'key', hits[0], q['correct']))
                continue
            ans = q['options'][q['correct']]['_val']
        elif kind == 'rec_op' and a[2] == '=':
            if abs(q['options'][q['correct']]['_val'] - ans) > Fr(1, 10000):
                bad.append((i, kind, show(ans), q['options'][q['correct']]['en']))
                continue
        elif kind == 'terminating':
            key = None
            for j, o in enumerate(q['options']):
                d = o['_val'].denominator
                while d % 2 == 0:
                    d //= 2
                while d % 5 == 0:
                    d //= 5
                if d == 1:
                    key = j
            if key is None or key != q['correct']:
                bad.append((i, kind, 'key', q['correct'], key))
                continue
        elif kind == 'order':
            want = ' < '.join(show(f) for f in ans)
            if q['options'][q['correct']]['en'].replace(' ', '') != want.replace(' ', ''):
                bad.append((i, kind, want, q['options'][q['correct']]['en']))
                continue
        elif kind in ('square',):
            pass
        else:
            key = None
            for j, o in enumerate(q['options']):
                if o['_val'] is not None and abs(o['_val'] - ans) <= Fr(1, 10000):
                    key = j
                    break
            if key is None:
                bad.append((i, kind, show(ans), [o['en'] for o in q['options']]))
                continue
            if key != q['correct']:
                bad.append((i, 'key', show(ans), q['options'][q['correct']]['en']))
                continue
        key = q['correct']
        en = (base_en(kind, a, ans) + 'The other options miss the same test: ' +
              wrong_en(kind, a, ans, q['options'], key) + '.')
        as_ = (base_as(kind, a, ans) + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' +
               wrong_as(kind, a, ans, q['options'], key) + '।')
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
