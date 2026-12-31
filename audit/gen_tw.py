"""Rebuild the time-and-work explanations from each row's own arithmetic.

    python3 audit/gen_tw.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    return str(fr.numerator) if fr.denominator == 1 else '%d/%d' % (fr.numerator, fr.denominator)


def day_text(fr):
    fr = Fr(fr)
    whole = int(fr)
    rest = fr - whole
    if rest == 0:
        return '%d days' % whole
    hours = rest * 24
    if hours.denominator == 1:
        return '%d days %d hours' % (whole, int(hours))
    return '%d days %s hours' % (whole, f(hours))


def day_text_as(fr):
    fr = Fr(fr)
    whole = int(fr)
    rest = fr - whole
    if rest == 0:
        return '%d দিন' % whole
    hours = rest * 24
    if hours.denominator == 1:
        return '%d দিন %d ঘণ্টা' % (whole, int(hours))
    return '%d দিন %s ঘণ্টা' % (whole, f(hours))


def solve(stem):
    t = stem.lower()
    n = [int(x) for x in re.findall(r'\d+', stem)]
    if 'twice as efficient' in t:
        n = [2] + n
    if 'twice as efficient' in t and 'alone would take' in t:
        return 'eff_total_given', (Fr(2), Fr(n[1]))
    if 'times as efficient' in t and 'alone would take' in t:
        return 'eff_total_given', (Fr(n[0]), Fr(n[1]))
    if 'times as efficient' in t:
        return 'eff_together', (Fr(n[0]), Fr(n[1]))
    if 'times as fast' in t:
        return 'fast', (Fr(n[0]), Fr(n[1]))
    if 'men can complete' in t:
        return 'men', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'receive' in t:
        return 'wage', (Fr(n[1]), Fr(n[2]), Fr(n[0]))
    if 'fraction' in t:
        return 'fraction', (Fr(n[0]), Fr(n[1]))
    if 'a, b and c can do' in t:
        return 'three', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'alternate' in t:
        return 'alt', (Fr(n[0]), Fr(n[1]))
    if 'works alone for' in t:
        return 'first', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'together can finish' in t:
        return 'alone', (Fr(n[0]), Fr(n[1]))
    return 'two', (Fr(n[0]), Fr(n[1]))


def answer(kind, a):
    if kind == 'two':
        x, y = a
        return 1 / (1 / x + 1 / y)
    if kind == 'alone':
        T, x = a
        return 1 / (1 / T - 1 / x)
    if kind == 'eff_together':
        r, d = a
        return d / (r + 1)
    if kind == 'eff_total_given':
        r, T = a
        return T * (r + 1) / r
    if kind == 'fast':
        r, d = a
        return d / r
    if kind == 'men':
        m1, d1, m2 = a
        return m1 * d1 / m2
    if kind == 'wage':
        x, y, tot = a
        return tot * y / (x + y)
    if kind == 'fraction':
        d, k = a
        return k / d
    if kind == 'three':
        return 1 / sum(1 / v for v in a)
    if kind == 'alt':
        x, y = a
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        left = 1 - whole * cyc
        if left == 0:
            return Fr(whole * 2)
        if left <= 1 / x:
            return Fr(whole * 2) + left * x
        return Fr(whole * 2 + 1) + (left - 1 / x) * y
    x, y, k = a
    return (1 - k / x) * y


ERR_EN = {
    'sum of the two times': 'adding the two times, which counts the work twice',
    'difference of the two times': 'subtracting the two times, which has no rate behind it',
    'average of the two times': 'averaging the two times, which ignores who works faster',
    'product of the two times': 'multiplying the two times, which is not a time at all',
    'A alone': 'A working alone, with B left out',
    'efficiency added as time': 'adding the two efficiencies as if they were times',
    'rate added to time': 'adding a rate to a time',
    'B share': "taking B's share of the wages instead of A's",
    'half the total': 'splitting the money in half instead of by the work done',
    'fraction inverted': 'turning the fraction upside down',
    'part over the sum': 'putting the days over the days plus the part',
    'work over twice the days': 'halving the rate before dividing',
    'sum of the three times': 'adding the three times',
    'average of the three times': 'averaging the three times instead of adding their rates',
    'fastest alone': 'taking the fastest worker alone',
    'slowest alone': 'taking the slowest worker alone',
    'product of the three times': 'multiplying the three times',
    'stops at the last complete cycle': 'stopping at the last complete cycle, before the leftover day',
    'rounds up to the next whole day': 'rounding the exact time up to the next whole day',
    'part A finished': 'reporting the part A finished instead of the days B needs',
    'both from the start': 'letting both work from the first day',
    'men counted the wrong way': 'multiplying by the new number of men instead of dividing',
}
ERR_AS = {
    'sum of the two times': 'দুটা সময় যোগ কৰি, কামটো দুবাৰ গণি',
    'difference of the two times': 'দুটা সময় বিয়োগ কৰি, যাৰ পিছত কোনো হাৰ নাই',
    'average of the two times': 'দুটা সময়ৰ গড় লৈ, কোনে বেগাই কাম কৰে নাচাই',
    'product of the two times': 'দুটা সময় পূৰণ কৰি, যি সময়েই নহয়',
    'A alone': 'B এৰি A অকলেই কৰা যেন ধৰি',
    'efficiency added as time': 'দুয়োৰে কাৰ্যক্ষমতা সময় যেন ধৰি যোগ কৰি',
    'rate added to time': 'হাৰৰ লগত সময় যোগ কৰি',
    'B share': 'B ৰ অংশ ধৰি, A ৰ নধৰি',
    'half the total': 'টকা আধা আধা ভগাই, কামৰ অনুপাত নধৰি',
    'fraction inverted': 'ভগ্নাংশটো ওলোটা কৰি',
    'part over the sum': 'দিনক দিন যোগ অংশৰ ওপৰত ধৰি',
    'work over twice the days': 'হাৰ আধা কৰি পিছত হৰণ কৰি',
    'sum of the three times': 'তিনিটা সময় যোগ কৰি',
    'average of the three times': 'তিনিটা সময়ৰ গড় লৈ, হাৰৰ যোগফল নলৈ',
    'fastest alone': 'আটাইতকৈ কম সময়ৰ মানুহজন অকলে ধৰি',
    'slowest alone': 'আটাইতকৈ বেছি সময়ৰ মানুহজন অকলে ধৰি',
    'product of the three times': 'তিনিটা সময় পূৰণ কৰি',
    'stops at the last complete cycle': 'শেষ সম্পূৰ্ণ চক্ৰতে ৰৈ যাই, বাকী দিন নধৰি',
    'rounds up to the next whole day': 'সঠিক সময়ক পৰৱৰ্তী পূৰ্ণ দিনলৈ ঘূৰাই',
    'part A finished': 'A এ কৰা অংশকে উত্তৰ ধৰি, B ৰ দিন নধৰি',
    'both from the start': 'প্ৰথম দিনাৰে পৰা দুয়ো কাম কৰা যেন ধৰি',
    'men counted the wrong way': 'নতুন মানুহৰ সংখ্যাৰে হৰণ নকৰি পূৰণ কৰি',
}


def errors(kind, a):
    x, y = a[0], a[1]
    if kind == 'two':
        return [('sum of the two times', x + y), ('difference of the two times', abs(x - y)),
                ('average of the two times', (x + y) / 2), ('product of the two times', x * y)]
    if kind == 'alone':
        return [('sum of the two times', x + y), ('difference of the two times', abs(y - x)),
                ('average of the two times', (x + y) / 2), ('product of the two times', x * y)]
    if kind == 'eff_together':
        r, d = a
        return [('A alone', d / r), ('product of the two times', d * r),
                ('sum of the two times', d + r), ('efficiency added as time', d * r / (r + 1))]
    if kind == 'eff_total_given':
        r, T = a
        return [('A alone', T / r), ('product of the two times', T * r),
                ('sum of the two times', T + r), ('efficiency added as time', T * r / (r + 1))]
    if kind == 'fast':
        r, d = a
        return [('product of the two times', d * r), ('sum of the two times', d + r),
                ('difference of the two times', d - r)]
    if kind == 'men':
        m1, d1, m2 = a
        return [('men counted the wrong way', d1 * m2 / m1), ('sum of the two times', d1 * m1 / m2 * 2),
                ('difference of the two times', abs(m1 - m2) * d1 / m2)]
    if kind == 'wage':
        xx, yy, tot = a
        return [('B share', tot * xx / (xx + yy)), ('half the total', tot / 2),
                ('product of the two times', tot * xx * yy)]
    if kind == 'fraction':
        d, k = a
        return [('fraction inverted', Fr(d, k)), ('part over the sum', Fr(k, d + k)),
                ('work over twice the days', Fr(k, 2 * d))]
    if kind == 'three':
        t = list(a)
        return [('sum of the three times', sum(t)), ('average of the three times', sum(t) / 3),
                ('fastest alone', min(t)), ('slowest alone', max(t)), ('product of the three times', t[0] * t[1] * t[2])]
    if kind == 'alt':
        return [('sum of the two times', x + y), ('average of the two times', (x + y) / 2)]
    return [('part A finished', a[2] / a[0]), ('sum of the two times', a[0] + a[1]),
            ('both from the start', 1 / (1 / a[0] + 1 / a[1]))]


def unit(kind):
    return 'rupees' if kind == 'wage' else 'days'


def parse_option(txt, kind):
    t = txt.strip()
    m = re.match(r'(\d+)\s*days?\s*(\d+)?\s*hours?', t)
    if m:
        return Fr(int(m.group(1))) + (Fr(int(m.group(2)), 24) if m.group(2) else 0)
    m = re.match(r'(\d+)\s*দিন\s*(\d+)?\s*ঘণ্টা', t)
    if m:
        return Fr(int(m.group(1))) + (Fr(int(m.group(2)), 24) if m.group(2) else 0)
    tok = t.split()[0].replace(',', '')
    if '/' in tok:
        p, q = tok.split('/')
        try:
            return Fr(int(p), int(q))
        except Exception:
            return None
    try:
        return Fr(tok)
    except Exception:
        return None


def wrongs(kind, a, opts, key, ans, rate=None):
    cands = list(errors(kind, a))
    if kind == 'alt':
        x, y = a
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        cands += [('stops at the last complete cycle', Fr(whole * 2)),
                  ('rounds up to the next whole day', Fr(-(-ans.numerator // ans.denominator)))]
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        name = None
        for nm, v in cands:
            if o['_val'] is not None and Fr(v) == Fr(o['_val']):
                name = nm
                break
        if name:
            bits.append('%s comes from %s' % (o['en'], ERR_EN[name]))
            bits_as.append('%s %s পোৱা যায়' % (o['as'], ERR_AS[name]))
        elif kind == 'first' and o['_val']:
            left = 1 - a[2] / a[0]
            bits.append('%s would have B finish %s of the job, but only %s is left'
                        % (o['en'], f(o['_val'] / a[1]), f(left)))
            bits_as.append('%s দিনত B এ %s অংশ কৰিলেহেঁতেন, কিন্তু বাকী আছে মাত্ৰ %s অংশ'
                           % (o['as'], f(o['_val'] / a[1]), f(left)))
        elif kind == 'men' and o['_val']:
            bits.append('%s would need %s man-days, but the job is %s man-days'
                        % (o['en'], f(o['_val'] * a[2]), f(a[0] * a[1])))
            bits_as.append('%s ৰ বাবে %s মানুহ-দিন লাগিলহেঁতেন, কিন্তু কামটো %s মানুহ-দিনৰ'
                           % (o['as'], f(o['_val'] * a[2]), f(a[0] * a[1])))
        elif rate is not None and o['_val']:
            bits.append('%s would need a rate of %s of the work a day, but the row gives %s'
                        % (o['en'], f(1 / o['_val']), f(rate)))
            bits_as.append('%s ৰ বাবে দিনে %s অংশ হাৰ লাগিলহেঁতেন, কিন্তু শাৰীত %s অংশ দিয়া আছে'
                           % (o['as'], f(1 / o['_val']), f(rate)))
        else:
            bits.append('%s is a value this row never produces' % o['en'])
            bits_as.append('%s এই শাৰীয়ে কেতিয়াও নিদিয়ে' % o['as'])
    return '; '.join(bits), '; '.join(bits_as)


def explain(kind, a, ans, opts, key):
    x, y = a[0], a[1]
    if kind == 'two':
        r = 1 / x + 1 / y
        en = ("Work in work-per-day. A does 1/%s of the job a day and B does 1/%s, so together they do 1/%s + 1/%s = "
              "%s of the job a day. The job is finished when that daily total reaches one whole job, so the time is 1 "
              "divided by %s, which is %s days. The rates are added because both work on the same job at the same "
              "time; adding the two times instead would give a figure longer than either worker alone. ") % (
            x, y, x, y, f(r), f(r), f(ans))
        as_ = ("দিনে কিমান কাম হয় তাৰে ভাবো। A এ দিনে কামটোৰ 1/%s আৰু B এ 1/%s কৰে, গতিকে দুয়ো লগ হৈ দিনে 1/%s + "
               "1/%s = %s কৰে। এই হাৰেৰে কামটো 1 ÷ %s = %s দিনত শেষ হয়। হাৰবোৰ যোগ কৰা হৈছে কাৰণ "
               "দুয়ো একে কামতে একেলগে লাগে; সময়বোৰ যোগ কৰিলে যিকোনো এজনতকৈ বেছি সময় পোৱা যায়। ") % (
            x, y, x, y, f(r), f(r), f(ans))
    elif kind == 'alone':
        r = 1 / a[0]
        solo = 1 / ans
        en = ("Together the two workers finish 1/%s of the job a day, and A alone contributes 1/%s of it, so B alone "
              "must contribute 1/%s - 1/%s = %s of the job a day. Inverting that rate gives %s days for B. Only the "
              "rates are subtracted; the days themselves are never subtracted, because a rate is work per day and a "
              "day is not. ") % (a[0], a[1], a[0], a[1], f(r - solo), f(ans))
        as_ = ("দুয়ো লগ হৈ দিনে কামটোৰ 1/%s অংশ কৰে, ইয়াৰে A অকলেই 1/%s দিয়ে, গতিকে B অকলেই দিনে 1/%s - 1/%s = %s "
               "অংশ কৰিব লাগিব। এই হাৰ ওলোটা কৰিলে B ৰ বাবে %s দিন পোৱা যায়। মাত্ৰ হাৰবোৰ বিয়োগ কৰা হৈছে; দিনবোৰ "
               "কেতিয়াও বিয়োগ নহয়, কাৰণ হাৰ মানে দিনে কৰা কাম। ") % (
            a[0], a[1], a[0], a[1], f(r - solo), f(ans))
    elif kind == 'eff_together':
        r, d = a
        en = ("Efficiency is work per day, so A being %s times as efficient as B means A takes a %s of B's days. B "
              "needs %s days, so A needs %s days, and A's rate is %s of the job a day while B's is %s. Together the "
              "rate is %s + %s = %s, and inverting gives %s days. The ratio multiplies the rate, never the time. ") % (
            r, 'half' if r == 2 else 'fraction', d, f(d / r), f(r / d), f(1 / d), f(r / d), f(1 / d),
            f(r / d + 1 / d), f(ans))
        as_ = ("কাৰ্যক্ষমতা মানে দিনে কৰা কাম, গতিকে A এ B তকৈ %s গুণ বেছি কৰে অৰ্থাৎ A এ B ৰ সময়ৰ এটা ভগ্নাংশহে "
               "লয়। B এ %s দিন লয়, গতিকে A এ %s দিন লয়, আৰু A ৰ হাৰ দিনে %s অংশ, B ৰ %s অংশ। দুয়োৰে হাৰ %s + %s = "
               "%s, ওলোটা কৰিলে %s দিন। অনুপাতে হাৰহে পূৰণ কৰে, সময় কেতিয়াও নহয়। ") % (
            r, d, f(d / r), f(r / d), f(1 / d), f(r / d), f(1 / d), f(r / d + 1 / d), f(ans))
    elif kind == 'eff_total_given':
        r, T = a
        en = ("A is %s times as efficient as B, so A's rate is %s times B's rate and the joint rate is %s + 1 = %s "
              "times B's rate. The joint rate is 1/%s of the job a day, so B's rate is %s of the job a day and A's "
              "rate is %s. A alone therefore needs %s days. ") % (
            r, f(r), f(r), f(r + 1), T, f(Fr(1, T) / (r + 1)), f(Fr(r, T) / (r + 1)), f(ans))
        as_ = ("A এ B তকৈ %s গুণ কাৰ্যক্ষম, গতিকে A ৰ হাৰ B ৰ %s গুণ আৰু মিলিত হাৰ B ৰ হাৰৰ %s + 1 = %s গুণ। মিলিত "
               "হাৰ দিনে 1/%s অংশ, গতিকে B ৰ হাৰ দিনে %s অংশ আৰু A ৰ হাৰ %s। সেয়ে A অকলেই %s দিন লয়। ") % (
            r, f(r), f(r), f(r + 1), T, f(Fr(1, T) / (r + 1)), f(Fr(r, T) / (r + 1)), f(ans))
    elif kind == 'fast':
        r, d = a
        en = ("Speed here is work per day, so a worker who is %s times as fast finishes in one %s of the days. B "
              "takes %s days, so A takes %s divided by %s, which is %s days. Multiplying the days by the ratio would "
              "make the faster worker slower, which is the trap in this row. ") % (
            r, 'half' if r == 2 else 'same fraction', d, d, r, f(ans))
        as_ = ("ইয়াত বেগ মানে দিনে কৰা কাম, গতিকে %s গুণ বেগী মানুহজনে সময়ৰ %s অংশত শেষ কৰে। B এ %s দিন লয়, গতিকে "
               "A এ %s ÷ %s = %s দিন লয়। অনুপাতৰে দিন পূৰণ কৰিলে বেগী মানুহজন লেহেমীয়া হৈ পৰে, এই শাৰীৰ ফান্দ তাতে। ") % (
            r, f(Fr(1, 1) / r), d, d, r, f(ans))
    elif kind == 'men':
        m1, d1, m2 = a
        en = ("The job needs a fixed number of man-days: %s men for %s days is %s man-days, and that figure does not "
              "change with the size of the gang. With %s men the same %s man-days give %s divided by %s = %s days. "
              "Fewer men must mean more days, so any answer below %s days is wrong on its face. ") % (
            m1, d1, f(m1 * d1), m2, f(m1 * d1), f(m1 * d1), m2, f(ans), d1)
        as_ = ("কামটোৰ বাবে নিৰ্দিষ্ট মানুহ-দিন লাগে: %s জনে %s দিনত কৰিলে %s মানুহ-দিন, আৰু দলৰ আকাৰ সলনি হ'লেও "
               "এই সংখ্যা সলনি নহয়। %s জনৰ ক্ষেত্ৰত সেই %s মানুহ-দিনে %s ÷ %s = %s দিন দিয়ে। কম মানুহ মানে বেছি "
               "দিন, গতিকে %s দিনতকৈ কম যিকোনো উত্তৰেই ভুল। ") % (
            m1, d1, f(m1 * d1), m2, f(m1 * d1), f(m1 * d1), m2, f(ans), d1)
    elif kind == 'wage':
        xx, yy, tot = a
        en = ("Wages follow the work each person puts in, not the days they are employed, because both are employed "
              "for the whole job. A does 1/%s of the job a day and B does 1/%s, so the two rates are in the ratio %s "
              "to %s, which is %s to 1. Of %s the share of A is therefore %s x %s divided by %s, which is %s. ") % (
            xx, yy, f(1 / xx), f(1 / yy), f(yy / xx), tot, f(tot), f(yy / xx), f(yy / xx + 1), f(ans))
        as_ = ("মজুৰি প্ৰত্যেকৰে কৰা কামৰ অনুপাতত ভগা হয়, কামত থকা দিনৰ অনুপাতত নহয়, কাৰণ দুয়োৱে গোটেই কামটোতে "
               "আছে। A এ দিনে কামটোৰ 1/%s আৰু B এ 1/%s কৰে, গতিকে হাৰৰ অনুপাত %s : %s, অৰ্থাৎ %s : 1। %s ৰ পৰা A ৰ "
               "অংশ %s x %s ÷ %s = %s। ") % (
            xx, yy, f(1 / xx), f(1 / yy), f(yy / xx), tot, f(tot), f(yy / xx), f(yy / xx + 1), f(ans))
    elif kind == 'fraction':
        d, k = a
        en = ("The whole job is one unit and A finishes it in %s days, so A's rate is 1/%s of the job a day. In %s "
              "days A does %s x 1/%s = %s of the job. A part of a job is always below one, so any option above one, or "
              "with the days over the part, has the division the wrong way up. ") % (
            d, d, k, k, d, f(ans))
        as_ = ("গোটেই কাম এটা একক, A এ %s দিনত শেষ কৰে, গতিকে A ৰ হাৰ দিনে 1/%s অংশ। %s দিনত A এ %s x 1/%s = %s অংশ "
               "কৰে। কামৰ অংশ সদায় একতকৈ কম, গতিকে একতকৈ বেছি বা দিনক অংশৰ ওপৰত ৰখা যিকোনো "
               "বিকল্পতে হৰণ ওলোটা হৈছে। ") % (d, d, k, k, d, f(ans))
    elif kind == 'three':
        p, q, r = a
        lcm = 1
        for v in a:
            g = __import__('math').gcd(lcm, int(v))
            lcm = lcm * int(v) // g
        en = ("Work in work-per-day again. A does 1/%s, B 1/%s and C 1/%s of the job a day. In %s days A alone would "
              "finish %s jobs, B %s and C %s, so the three together finish %s jobs in %s days, which is %s of a job "
              "a day, and the job takes %s days. ") % (
            p, q, r, lcm, lcm // int(p), lcm // int(q), lcm // int(r),
            lcm // int(p) + lcm // int(q) + lcm // int(r), lcm,
            f(1 / p + 1 / q + 1 / r), f(ans))
        as_ = ("দিনে কৰা কামৰ হাৰেৰে ভাবো। A এ দিনে 1/%s, B এ 1/%s আৰু C এ 1/%s অংশ কৰে। %s দিনত A অকলেই %s কাম, B এ "
               "%s আৰু C এ %s কাম কৰিলেহেঁতেন, গতিকে তিনিও লগ হৈ %s দিনত %s কাম কৰে, অৰ্থাৎ দিনে %s অংশ, আৰু কামটো "
               "%s দিনত শেষ হয়। ") % (
            p, q, r, lcm, lcm // int(p), lcm // int(q), lcm // int(r),
            lcm // int(p) + lcm // int(q) + lcm // int(r), lcm,
            f(1 / p + 1 / q + 1 / r), f(ans))
    elif kind == 'alt':
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        left = 1 - whole * cyc
        en = ("One two-day cycle gives 1/%s + 1/%s = %s of the job. After %d complete cycles, that is %d days, %s of "
              "the job is done, so %s is left. A works the next day at 1/%s, and that covers the remainder, so the "
              "job ends %s after the start. The cycle is two days long and the last day is counted only for the part "
              "it still needs. ") % (
            x, y, f(cyc), whole, whole * 2, f(whole * cyc), f(left), x, day_text(ans))
        as_ = ("এটা দুই দিনৰ চক্ৰত 1/%s + 1/%s = %s অংশ কাম হয়। %d টা সম্পূৰ্ণ চক্ৰ, অৰ্থাৎ %d দিনত, কামটোৰ %s অংশ "
               "হয়, গতিকে %s বাকী থাকে। পৰৱৰ্তী দিনা A এ 1/%s হাৰেৰে কাম কৰে আৰু বাকীখিনি সেইদিনাই শেষ হয়, গতিকে "
               "আৰম্ভণিৰ পৰা %s পিছত কাম শেষ। চক্ৰটো দুই দিনৰ, আৰু শেষ দিনটো কেৱল প্ৰয়োজনীয় অংশৰ বাবেহে গণা হয়। ") % (
            x, y, f(cyc), whole, whole * 2, f(whole * cyc), f(left), x, day_text_as(ans))
    else:
        k = a[2]
        en = ("A works alone for %s days at 1/%s of the job a day, so A finishes %s of it and leaves %s. From then on "
              "B works at 1/%s a day, so the remainder needs %s x %s = %s days. The question asks only for the days "
              "after A leaves, so A's %s days are not added to the answer. ") % (
            k, x, f(k / x), f(1 - k / x), y, f(1 - k / x), y, f(ans), k)
        as_ = ("A এ %s দিন অকলে দিনে 1/%s হাৰেৰে কাম কৰে, গতিকে %s অংশ শেষ কৰি %s এৰি যায়। তাৰ পিছত B এ দিনে 1/%s "
               "হাৰেৰে কাম কৰে, গতিকে বাকীখিনিৰ বাবে %s x %s = %s দিন লাগে। প্ৰশ্নত A যোৱাৰ পিছৰ দিনহে সোধা হৈছে, "
               "গতিকে A ৰ %s দিন উত্তৰত যোগ নহয়। ") % (
            k, x, f(k / x), f(1 - k / x), y, f(1 - k / x), y, f(ans), k)

    rate = None
    if kind in ('two', 'three'):
        rate = sum(1 / v for v in a)
    elif kind == 'alone':
        rate = 1 / a[0] - 1 / a[1]
    elif kind == 'first':
        rate = 1 / a[1]
    elif kind == 'eff_together':
        rate = a[0] / a[1] + 1 / a[1]
    elif kind == 'fast':
        rate = 1 / ans
    w_en, w_as = wrongs(kind, a, opts, key, ans, rate)
    if kind == 'wage':
        check_en = ('Check: A does %s of the job and B %s, in the ratio %s to 1, and %s is that same split of %s.'
                    % (f(1 / a[0]), f(1 / a[1]), f(a[1] / a[0]), f(ans), f(a[2])))
        check_as = ('পৰীক্ষা: A এ %s অংশ আৰু B এ %s অংশ কৰে, অনুপাত %s : 1, আৰু %s হৈছে %s ৰ সেই একেই ভাগ।'
                    % (f(1 / a[0]), f(1 / a[1]), f(a[1] / a[0]), f(ans), f(a[2])))
    elif kind == 'men':
        check_en = 'Check: %s days with %s men is %s man-days, the same as %s men for %s days.' % (
            f(ans), a[2], f(ans * a[2]), a[0], a[1])
        check_as = 'পৰীক্ষা: %s দিনত %s জনে %s মানুহ-দিন, যিটো %s জনে %s দিনত কৰা মানুহ-দিনৰ সমান।' % (
            f(ans), a[2], f(ans * a[2]), a[0], a[1])
    elif kind == 'fraction':
        check_en = 'Check: %s of the job a day for %s days is %s, the part asked for.' % (f(Fr(1, int(a[0]))), f(a[1]), f(ans))
        check_as = 'পৰীক্ষা: দিনে %s অংশ হাৰেৰে %s দিনত %s অংশ হয়, যিটো সোধা হৈছে।' % (f(Fr(1, int(a[0]))), f(a[1]), f(ans))
    elif kind == 'eff_together':
        check_en = 'Check: A at %s a day plus B at %s a day is %s a day, and that rate fills the job in %s days.' % (
            f(a[0] / a[1]), f(Fr(1, int(a[1]))), f(a[0] / a[1] + Fr(1, int(a[1]))), f(ans))
        check_as = 'পৰীক্ষা: A ৰ দিনে %s আৰু B ৰ %s যোগ দিলে দিনে %s হয়, আৰু সেই হাৰে কাম %s দিনত শেষ হয়।' % (
            f(a[0] / a[1]), f(Fr(1, int(a[1]))), f(a[0] / a[1] + Fr(1, int(a[1]))), f(ans))
    elif kind == 'eff_total_given':
        check_en = 'Check: A at %s a day plus B at %s a day is 1/%s a day, which is the joint time in the stem.' % (
            f(Fr(int(a[0]), 1) / (a[0] + 1) / a[1] * 1), f(Fr(1, int(a[1])) / (a[0] + 1)), f(a[1]))
        check_as = 'পৰীক্ষা: A ৰ দিনে %s আৰু B ৰ %s যোগ দিলে দিনে 1/%s হয়, যিটো প্ৰশ্নত দিয়া মিলিত সময়।' % (
            f(Fr(int(a[0]), 1) / (a[0] + 1) / a[1] * 1), f(Fr(1, int(a[1])) / (a[0] + 1)), f(a[1]))
    elif kind == 'fast':
        check_en = 'Check: A takes %s days and B %s, so B takes %s times as long, which is the ratio in the stem.' % (
            f(ans), f(a[1]), f(a[0]))
        check_as = 'পৰীক্ষা: A এ %s দিন আৰু B এ %s দিন লয়, গতিকে B এ %s গুণ সময় লয়, যিটো প্ৰশ্নত দিয়া অনুপাত।' % (
            f(ans), f(a[1]), f(a[0]))
    elif kind == 'first':
        check_en = 'Check: A finishes %s in %s days and B finishes %s in %s days, and the two parts make one job.' % (
            f(a[2] / a[0]), f(a[2]), f(ans / a[1]), f(ans))
        check_as = 'পৰীক্ষা: A এ %s দিনত %s অংশ আৰু B এ %s দিনত %s অংশ কৰে, দুয়ো যোগ দিলে এটা সম্পূৰ্ণ কাম।' % (
            f(a[2]), f(a[2] / a[0]), f(ans), f(ans / a[1]))
    elif kind == 'alt':
        x2, y2 = a
        cyc = 1 / x2 + 1 / y2
        whole = int(1 // cyc)
        check_en = 'Check: %d complete cycles give %s of the job, and the leftover %s is finished inside the next day.' % (
            whole, f(whole * cyc), f(1 - whole * cyc))
        check_as = 'পৰীক্ষা: %d টা সম্পূৰ্ণ চক্ৰত %s অংশ হয়, আৰু বাকী %s অংশ পৰৱৰ্তী দিনাই শেষ হয়।' % (
            whole, f(whole * cyc), f(1 - whole * cyc))
    else:
        check_en = 'Check: %s of the job a day for %s days is exactly one job.' % (f(rate), f(ans))
        check_as = 'পৰীক্ষা: দিনে %s অংশ হাৰেৰে %s দিনত ঠিক এটা সম্পূৰ্ণ কাম হয়।' % (f(rate), f(ans))
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = parse_option(o['en'], kind)
        vals = [o['_val'] for o in q['options']]
        if Fr(ans) not in [v for v in vals if v is not None]:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        key = vals.index(Fr(ans))
        if key != q['correct']:
            bad.append((i, 'key', str(ans), q['options'][q['correct']]['en']))
            continue
        ex = explain(kind, a, ans, q['options'], key)
        kt_en, kt_as = q['options'][key]['en'], q['options'][key]['as']
        if '.' in kt_en:
            ex['en'] = ex['en'].replace(f(ans) + ' days', kt_en)
        if '.' in kt_as:
            ex['as'] = ex['as'].replace(f(ans) + ' দিন', kt_as)
        q['explanation'] = ex
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
