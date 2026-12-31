"""Rebuild the ratio-and-proportion explanations from each row's own numbers.

    python3 audit/gen_ratio.py <file.json> [--write]
"""
import json
import math
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    val = '%.2f' % float(fr)
    return val.rstrip('0').rstrip('.') if '.' in val else val


def ratio_txt(fr):
    fr = Fr(fr)
    return '%d:%d' % (fr.numerator, fr.denominator)


RATIO_KINDS = ('simplest', 'compound', 'duplicate', 'chain2')


def clean(t):
    return t.replace('₹', '').replace(',', '').strip()


def parse(t):
    t = t.strip()
    m = re.match(r'^₹?([\d,]+)$', t)
    if m:
        return ('n', Fr(int(m.group(1).replace(',', ''))))
    m = re.match(r'^(\d+)\s*:\s*(\d+)$', t)
    if m:
        return ('r', Fr(int(m.group(1))), Fr(int(m.group(2))))
    m = re.match(r'^(\d+)\s*:\s*(\d+)\s*=\s*(\d+)\s*:\s*(\d+)$', t)
    if m:
        return ('p', [Fr(int(x)) for x in m.groups()])
    try:
        return ('n', Fr(t))
    except Exception:
        return None


def solve(s):
    t = s.lower()
    n = [Fr(x) for x in re.findall(r'\d+(?:\.\d+)?', s)]
    if 'correct proportion' in t:
        return 'proportion', ()
    if 'exceeds' in t:
        m = re.search(r'([\d,]+) is divided among A, B and C in the ratio (\d+) : (\d+) : (\d+)', s)
        return 'share_diff', (Fr(int(m.group(1).replace(',', ''))), Fr(int(m.group(2))), Fr(int(m.group(3))),
                              Fr(int(m.group(4))))
    if 'in its simplest form' in t:
        m = re.search(r'ratio (\d+) : (\d+)', s)
        return 'simplest', (Fr(int(m.group(1))), Fr(int(m.group(2))))
    if 'divide' in t and "a's share" in t:
        m = re.search(r'Divide (\d+) among A, B and C in the ratio (\d+) : (\d+) : (\d+)', s, re.I)
        return 'share', (Fr(int(m.group(1))), Fr(int(m.group(2))), Fr(int(m.group(3))), Fr(int(m.group(4))))
    if 'mean proportional' in t:
        m = re.search(r'between (\d+) and (\d+)', s)
        return 'mean', (Fr(int(m.group(1))), Fr(int(m.group(2))))
    if 'third proportional' in t:
        m = re.search(r'to (\d+) and (\d+)', s)
        return 'third', (Fr(int(m.group(1))), Fr(int(m.group(2))))
    if 'fourth proportional' in t:
        m = re.search(r'to (\d+), (\d+) and (\d+)', s)
        return 'fourth', tuple(Fr(int(x)) for x in m.groups())
    if 'compound ratio' in t:
        m = re.search(r'of (\d+) : (\d+) and (\d+) : (\d+)', s)
        return 'compound', tuple(Fr(int(x)) for x in m.groups())
    if 'duplicate ratio' in t:
        m = re.search(r'of (\d+) : (\d+)', s)
        return 'duplicate', (Fr(int(m.group(1))), Fr(int(m.group(2))))
    if 'is added to both' in t:
        m = re.search(r'ratio (\d+) : (\d+)\. If (\d+) is added to both, the ratio becomes (\d+) : (\d+)', s)
        return 'add_both', tuple(Fr(int(x)) for x in m.groups())
    if 'incomes of a and b' in t:
        m = re.search(r'ratio (\d+) : (\d+) and their expenditures are in the ratio (\d+) : (\d+)', s, re.I)
        s_ = re.search(r'saves (\d+)', s)
        return 'income_exp', tuple(Fr(int(x)) for x in m.groups()) + (Fr(int(s_.group(1))),)
    if 'bag contains' in t:
        m = re.search(r'ratio (\d+) : (\d+) : (\d+)', s)
        v = re.search(r'total value is (\d+)', s)
        return 'coins', tuple(Fr(int(x)) for x in m.groups()) + (Fr(int(v.group(1))),)
    if 'a : b = ' in t and 'b : c = ' in t:
        m = re.search(r'a : b = (\d+) : (\d+) and b : c = (\d+) : (\d+)', s)
        g = [Fr(int(x)) for x in m.groups()]
        if 'then a : c' in t:
            return 'chain2', tuple(g)
        return 'chain3', tuple(g)
    return '?', (s,)


def answer(kind, a):
    if kind == 'share_diff':
        D, p, q, r = a
        unit = D / (p + q + r)
        return (r - p) * unit
    if kind == 'simplest':
        return Fr(a[0], 1) / Fr(a[1], 1)
    if kind == 'share':
        D, p, q, r = a
        return D * p / (p + q + r)
    if kind == 'mean':
        return Fr(int(math.isqrt(int(a[0] * a[1]))))
    if kind == 'third':
        return a[1] ** 2 / a[0]
    if kind == 'fourth':
        return a[1] * a[2] / a[0]
    if kind == 'compound':
        return Fr(a[0] * a[2], a[1] * a[3])
    if kind == 'duplicate':
        return Fr(a[0] ** 2, a[1] ** 2)
    if kind == 'add_both':
        p, q, k, r, s_ = a
        x = k * (r - s_) / (s_ * p - r * q)
        return p * x
    if kind == 'income_exp':
        p, q, r, s_, S = a
        y = (p - q) / (r - s_)
        x = S / (p - r * y)
        return p * x
    if kind == 'coins':
        p, q, r, V = a
        x = V / (p + q / 2 + r / 4)
        return p * x
    if kind == 'chain2':
        return Fr(a[0] * a[2], a[1] * a[3])
    return None


def slips(kind, a):
    if kind == 'share_diff':
        D, p, q, r = a
        unit = D / (p + q + r)
        return [(('the largest share itself, C', 'সৰ্ববৃহৎ অংশ C'), r * unit),
                (('the smallest share itself, A', 'সৰ্বনিম্ন অংশ A'), p * unit),
                (('the difference counted on the total instead of the units', 'পাৰ্থক্য এককৰ সলনি মুঠৰ ওপৰত ধৰা'),
                 D * (r - p) / 100)]
    if kind == 'simplest':
        x, y = a
        g = math.gcd(int(x), int(y))
        return [(('the ratio divided by a smaller common factor', 'সৰু সাধাৰণ উৎপাদক এটাৰেহে হৰণ কৰা'),
                 Fr(x / (g * 2) if (g * 2) else x, y / (g * 2) if (g * 2) else y)),
                (('both terms divided by different numbers', 'দুয়ো পদ বেলেগ বেলেগ সংখ্যাৰে হৰণ কৰা'),
                 Fr(x / g, y / g + 1)),
                (('the ratio left with its common factor', 'সাধাৰণ উৎপাদক নোবোৱাকৈ ৰখা'), Fr(x / 2, y / 2))]
    if kind == 'share':
        D, p, q, r = a
        unit = D / (p + q + r)
        return [(('B share, not A', 'A ৰ সলনি B ৰ অংশ'), q * unit),
                (('C share, not A', 'A ৰ সলনি C ৰ অংশ'), r * unit),
                (('one unit only', 'মাত্ৰ এএকক'), unit)]
    if kind == 'mean':
        x, y = a
        return [(('the two numbers added', 'দুয়ো সংখ্যা যোগ কৰা'), x + y),
                (('half of their sum', 'সিহঁতৰ যোগফলৰ আধা'), (x + y) / 2),
                (('their product', 'সিহঁতৰ পূৰণফল'), x * y)]
    if kind == 'third':
        x, y = a
        return [(('the second number squared, not divided by the first', 'দ্বিতীয় সংখ্যাৰ বৰ্গ, প্ৰথমেৰে হৰণ নকৰা'),
                 y * y),
                (('the first number squared', 'প্ৰথম সংখ্যাৰ বৰ্গ'), x * x),
                (('the second number times the first', 'দ্বিতীয় x প্ৰথম'), y * x)]
    if kind == 'fourth':
        x, y, z = a
        return [(('the second and third added', 'দ্বিতীয় আৰু তৃতীয় যোগ কৰা'), y + z),
                (('the third divided by the second', 'তৃতীয়ক দ্বিতীয়ৰে হৰণ কৰা'), z / y),
                (('the first times the third over the second', 'প্ৰথম x তৃতীয় / দ্বিতীয়'), x * z / y)]
    if kind == 'compound':
        p, q, r, s_ = a
        return [(('the ratios added term by term', 'পদে পদে যোগ কৰা'), Fr(p + r, q + s_)),
                (('the second ratio turned upside down', 'দ্বিতীয় অনুপাত ওলোটা কৰা'), Fr(p * s_, q * r)),
                (('the cross terms multiplied', 'ক্ৰছ পদ পূৰণ কৰা'), Fr(p * q, r * s_))]
    if kind == 'duplicate':
        x, y = a
        return [(('the ratio unchanged', 'অনুপাত অপৰিৱৰ্তিত'), Fr(x, y)),
                (('both terms doubled, which is the same ratio', 'দুয়ো পদ দুগুণ, যি একেই অনুপাত'), Fr(2 * x, 2 * y)),
                (('only the first term squared', 'মাত্ৰ প্ৰথম পদৰ বৰ্গ'), Fr(x * x, y))]
    if kind == 'add_both':
        p, q, k, r, s_ = a
        x = k * (r - s_) / (s_ * p - r * q)
        return [(('the larger number', 'ডাঙৰ সংখ্যাটো'), q * x),
                (('the number added, read as the answer', 'যোগ কৰা সংখ্যাটোৱেই উত্তৰ বুলি ধৰা'), k),
                (('the smaller number plus the number added', 'সৰু সংখ্যা যোগ যোগ কৰা সংখ্যা'), p * x + k)]
    if kind == 'income_exp':
        p, q, r, s_, S = a
        y = (p - q) / (r - s_)
        x = S / (p - r * y)
        return [(('B income', 'B ৰ আয়'), q * x), (('the saving itself', 'সঞ্চয়টোৱেই'), S),
                (('the two savings added together', 'দুয়োৰে সঞ্চয় যোগ কৰা'), 2 * S)]
    p, q, r, V = a
    x = V / (p + q / 2 + r / 4)
    return [(('the 50-paise count', '50 পইচাৰ মুদ্ৰাৰ সংখ্যা'), q * x),
            (('the 25-paise count', '25 পইচাৰ মুদ্ৰাৰ সংখ্যা'), r * x),
            (('one unit only', 'মাত্ৰ এএকক'), x)]


def wrongs(kind, a, opts, key, ans):
    if kind == 'proportion':
        bits, bits_as = [], []
        for idx, o in enumerate(opts):
            if idx == key:
                continue
            v = o['_val']
            if v and v[0] == 'p':
                x, y, z, w = v[1]
                bits.append('%s fails because %s x %s = %s while %s x %s = %s' % (
                    o['en'], f(x), f(w), f(x * w), f(y), f(z), f(y * z)))
                bits_as.append('%s নহয়, কাৰণ %s x %s = %s কিন্তু %s x %s = %s' % (
                    o['as'], f(x), f(w), f(x * w), f(y), f(z), f(y * z)))
            else:
                bits.append('%s is not a pair of equal ratios' % o['en'])
                bits_as.append('%s সমান অনুপাতৰ যোৰ নহয়' % o['as'])
        return '; '.join(bits), '; '.join(bits_as)
    cands = slips(kind, a)
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        v = o['_val']
        name = None
        for nm, val in cands:
            if v is None or val is None:
                continue
            if v[0] == 'r' and val.denominator and isinstance(val, Fr):
                if Fr(v[1], v[2]) == Fr(val):
                    name = nm
                    break
            elif v[0] == 'n' and abs(Fr(v[1]) - Fr(val)) <= Fr(1, 100):
                name = nm
                break
        if name is None:
            if v is None:
                name = ('not a value this row can give', 'এই শাৰীয়ে দিব নোৱাৰা মান')
            elif v[0] == 'r':
                name = ('not the ratio this row asks for', 'শাৰীয়ে সোধা অনুপাত নহয়')
            else:
                name = ('off by %s from the value the row gives' % f(abs(Fr(v[1]) - Fr(ans))),
                        'শাৰীয়ে দিয়া মানৰ পৰা %s ব্যৱধানত' % f(abs(Fr(v[1]) - Fr(ans))))
        bits.append('%s is %s' % (o['en'], name[0]))
        bits_as.append('%s হৈছে %s' % (o['as'], name[1]))
    return '; '.join(bits), '; '.join(bits_as)


def explain(kind, a, ans, opts, key):
    if kind == 'chain2':
        p, q, r, s_ = a
        en = ("The two links share b, so b must be made the same in both. Multiply a : b by %s and b : c by %s, "
              "which gives a : b = %s : %s and b : c = %s : %s with the same middle term. Reading the ends off gives "
              "a : c = %s : %s, and dividing both by their common factor leaves %s. ") % (
            f(r), f(q), f(p * r), f(q * r), f(q * r), f(s_ * q), f(p * r), f(s_ * q), ratio_txt(ans))
        as_ = ("দুয়ো লিঙ্কত b আছে, গতিকে দুয়োত b একেই কৰিব লাগে। a : b ক %s ৰে আৰু b : c ক %s ৰে পূৰণ কৰিলে a : b = "
               "%s : %s আৰু b : c = %s : %s পোৱা যায়, মাজৰ পদ একেই। মূৰ দুটা পঢ়িলে a : c = %s : %s, আৰু দুয়ো "
               "সাধাৰণ উৎপাদকেৰে হৰণ কৰিলে %s থাকে। ") % (
            f(r), f(q), f(p * r), f(q * r), f(q * r), f(s_ * q), f(p * r), f(s_ * q), ratio_txt(ans))
    elif kind == 'chain3':
        p, q, r, s_ = a
        en = ("Make the shared term b equal in both links: a : b becomes %s : %s and b : c becomes %s : %s, so the "
              "three terms read %s : %s : %s. The middle number has to be the same in both ratios, and that is why the "
              "first ratio is scaled by %s and the second by %s. ") % (
            f(p * r), f(q * r), f(q * r), f(s_ * q), f(p * r), f(q * r), f(s_ * q), f(r), f(q))
        as_ = ("দুয়ো লিঙ্কত সহভাগী পদ b সমান কৰো: a : b হয় %s : %s আৰু b : c হয় %s : %s, গতিকে তিনিও পদ %s : %s : %s। "
               "দুয়ো অনুপাতত মাজৰ সংখ্যা একেই হ'ব লাগে, সেয়ে প্ৰথম অনুপাত %s ৰে আৰু দ্বিতীয়টো %s ৰে পূৰণ কৰা "
               "হয়। ") % (f(p * r), f(q * r), f(q * r), f(s_ * q), f(p * r), f(q * r), f(s_ * q), f(r), f(q))
    elif kind == 'share_diff':
        D, p, q, r = a
        unit = D / (p + q + r)
        en = ("The three shares take %s + %s + %s = %s parts, so one part is %s ÷ %s = %s. C takes %s parts and A "
              "takes %s, so the excess is (%s - %s) x %s = %s. Comparing the two shares means comparing their parts, "
              "not the whole sum. ") % (
            f(p), f(q), f(r), f(p + q + r), f(D), f(p + q + r), f(unit), f(r), f(p), f(r), f(p), f(unit), f(ans))
        as_ = ("তিনিও অংশই %s + %s + %s = %s ভাগ লয়, গতিকে এভাগ %s ÷ %s = %s। C য়ে %s ভাগ আৰু A য়ে %s ভাগ লয়, "
               "গতিকে বেছি অংশ (%s - %s) x %s = %s। দুয়ো অংশ ৰিজাবলৈ সিহঁতৰ ভাগ ৰিজাব লাগে, গোটেই যোগফল নহয়। ") % (
            f(p), f(q), f(r), f(p + q + r), f(D), f(p + q + r), f(unit), f(r), f(p), f(r), f(p), f(unit), f(ans))
    elif kind == 'simplest':
        x, y = a
        g = math.gcd(int(x), int(y))
        en = ("A ratio stays the same when both terms are divided by the same number, and the simplest form uses the "
              "largest number that divides both. The highest common factor of %s and %s is %s, so %s ÷ %s = %s and %s "
              "÷ %s = %s, giving %s. ") % (f(x), f(y), f(g), f(x), f(g), f(x / g), f(y), f(g), f(y / g), ratio_txt(ans))
        as_ = ("দুয়ো পদ একেই সংখ্যাৰে হৰণ কৰিলে অনুপাত একেই থাকে, আৰু simplest ৰূপত দুয়োটাকে হৰণ কৰা আটাইতকৈ ডাঙৰ "
               "সংখ্যাটো লোৱা হয়। %s আৰু %s ৰ আটাইতকৈ ডাঙৰ সাধাৰণ উৎপাদক %s, গতিকে %s ÷ %s = %s আৰু %s ÷ %s = %s, "
               "অৰ্থাৎ %s। ") % (f(x), f(y), f(g), f(x), f(g), f(x / g), f(y), f(g), f(y / g), ratio_txt(ans))
    elif kind == 'share':
        D, p, q, r = a
        unit = D / (p + q + r)
        en = ("The ratio %s : %s : %s splits the money into %s + %s + %s = %s parts, so one part is %s ÷ %s = %s. A "
              "takes %s parts, which is %s x %s = %s. B and C take the other parts, and they are not what the question "
              "asks for. ") % (
            f(p), f(q), f(r), f(p), f(q), f(r), f(p + q + r), f(D), f(p + q + r), f(unit), f(p), f(p), f(unit), f(ans))
        as_ = ("%s : %s : %s অনুপাতে টকা %s + %s + %s = %s ভাগত ভগা হয়, গতিকে এভাগ %s ÷ %s = %s। A য়ে %s ভাগ লয়, "
               "অৰ্থাৎ %s x %s = %s। B আৰু C য়ে বাকী ভাগ লয়, প্ৰশ্নত সেয়া সোধা নাই। ") % (
            f(p), f(q), f(r), f(p), f(q), f(r), f(p + q + r), f(D), f(p + q + r), f(unit), f(p), f(p), f(unit), f(ans))
    elif kind == 'mean':
        x, y = a
        en = ("The mean proportional m between %s and %s satisfies m² = %s x %s = %s, so m is the square root of %s, "
              "which is %s. The mean proportional is a geometric mean, so it is smaller than half the sum and larger "
              "than the smaller number. ") % (f(x), f(y), f(x), f(y), f(x * y), f(x * y), f(ans))
        as_ = ("%s আৰু %s ৰ মাজৰ মধ্যমান m য়ে m² = %s x %s = %s মানে, গতিকে m = %s ৰ বৰ্গমূল = %s। মধ্যমান হৈছে "
               "জ্যামিতিক গড়, গতিকে সেয়া যোগফলৰ আধাতকৈ সৰু আৰু সৰু সংখ্যাতকৈ ডাঙৰ। ") % (
            f(x), f(y), f(x), f(y), f(x * y), f(x * y), f(ans))
    elif kind == 'third':
        x, y = a
        en = ("The third proportional to %s and %s is the number z with %s : %s = %s : z, so z = %s² ÷ %s = %s. The "
              "middle term is squared and divided by the first term; squaring the first term or multiplying the two "
              "given numbers answers a different question. ") % (f(x), f(y), f(x), f(y), f(y), f(y), f(x), f(ans))
        as_ = ("%s আৰু %s ৰ তৃতীয় সমানুপাতী z হ'লে %s : %s = %s : z, গতিকে z = %s² ÷ %s = %s। মাজৰ পদটোৰ বৰ্গ কৰি "
               "প্ৰথম পদেৰে হৰণ কৰা হয়; প্ৰথম পদৰ বৰ্গ বা দুয়ো সংখ্যাৰ পূৰণফলে আন প্ৰশ্নৰ উত্তৰ দিয়ে। ") % (
            f(x), f(y), f(x), f(y), f(y), f(y), f(x), f(ans))
    elif kind == 'fourth':
        x, y, z = a
        en = ("The fourth proportional w to %s, %s and %s satisfies %s : %s = %s : w, so w = %s x %s ÷ %s = %s. The "
              "second and third terms multiply and the first divides, which keeps the two ratios equal. ") % (
            f(x), f(y), f(z), f(x), f(y), f(z), f(y), f(z), f(x), f(ans))
        as_ = ("%s, %s আৰু %s ৰ চতুৰ্থ সমানুপাতী w য়ে %s : %s = %s : w মানে, গতিকে w = %s x %s ÷ %s = %s। দ্বিতীয় আৰু "
               "তৃতীয় পদ পূৰণ হয় আৰু প্ৰথমেৰে হৰণ, তেতিয়াহে দুয়ো অনুপাত সমান থাকে। ") % (
            f(x), f(y), f(z), f(x), f(y), f(z), f(y), f(z), f(x), f(ans))
    elif kind == 'compound':
        p, q, r, s_ = a
        en = ("A compound ratio multiplies the corresponding terms: %s : %s and %s : %s give %s x %s : %s x %s = %s : "
              "%s, which reduces to %s. Adding the terms instead of multiplying them is the slip this row invites. ") % (
            f(p), f(q), f(r), f(s_), f(p), f(r), f(q), f(s_), f(p * r), f(q * s_), ratio_txt(ans))
        as_ = ("যৌগিক অনুপাতত সংশ্লিষ্ট পদবোৰ পূৰণ হয়: %s : %s আৰু %s : %s ৰ পৰা %s x %s : %s x %s = %s : %s, যি %s "
               "লৈ সৰল হয়। পদবোৰ পূৰণ নকৰি যোগ কৰাটোৱেই ইয়াৰ সাধাৰণ ভুল। ") % (
            f(p), f(q), f(r), f(s_), f(p), f(r), f(q), f(s_), f(p * r), f(q * s_), ratio_txt(ans))
    elif kind == 'duplicate':
        x, y = a
        en = ("The duplicate ratio of %s : %s squares both terms, giving %s² : %s² = %s. Doubling both terms, %s : %s, "
              "is the same ratio as the one given and changes nothing, so it cannot be the duplicate. ") % (
            f(x), f(y), f(x), f(y), ratio_txt(ans), f(2 * x), f(2 * y))
        as_ = ("%s : %s ৰ দ্বিগুণ অনুপাতত দুয়ো পদৰ বৰ্গ কৰা হয়, গতিকে %s² : %s² = %s। দুয়ো পদ দুগুণ কৰিলে %s : %s হয়, "
               "যি দিয়া অনুপাতটোৱেই, একো সলনি নহয়, গতিকে সেয়া দ্বিগুণ অনুপাত নহয়। ") % (
            f(x), f(y), f(x), f(y), ratio_txt(ans), f(2 * x), f(2 * y))
    elif kind == 'add_both':
        p, q, k, r, s_ = a
        x = k * (r - s_) / (s_ * p - r * q)
        en = ("Let the two numbers be %sx and %sx. Adding %s to both gives (%sx + %s) : (%sx + %s) = %s : %s, and cross "
              "multiplying gives x = %s. The smaller number is %s x %s = %s. The same number is added to both, so the "
              "difference between the two numbers never changes, and that is what makes the equation solvable. ") % (
            f(p), f(q), f(k), f(p), f(k), f(q), f(k), f(r), f(s_), f(x), f(p), f(x), f(ans))
        as_ = ("দুয়ো সংখ্যা %sx আৰু %sx ধৰো। দুয়োত %s যোগ কৰিলে (%sx + %s) : (%sx + %s) = %s : %s, আৰু ক্ৰছ পূৰণ কৰিলে "
               "x = %s। সৰু সংখ্যাটো %s x %s = %s। দুয়োত একেই সংখ্যা যোগ হয়, গতিকে দুয়ো সংখ্যাৰ পাৰ্থক্য কেতিয়াও "
               "নসলনি, সেয়ে সমীকৰণটো সমাধান হয়। ") % (f(p), f(q), f(k), f(p), f(k), f(q), f(k), f(r), f(s_), f(x),
                                                        f(p), f(x), f(ans))
    elif kind == 'income_exp':
        p, q, r, s_, S = a
        y = (p - q) / (r - s_)
        x = S / (p - r * y)
        en = ("Let the incomes be %sx and %sx and the expenditures %sy and %sy. Each saving is the same, so %sx - %sy = "
              "%sx - %sy = %s, and the first two expressions being equal gives y = %s. Substituting back, %sx - %s = %s, "
              "so x = %s and A's income is %s x %s = %s. ") % (
            f(p), f(q), f(r), f(s_), f(p), f(r), f(q), f(s_), f(S), ('x' if y == 1 else '%s x' % f(y)), f(p),
            ('%sx' % f(r) if y == 1 else '%s x %sx' % (f(r), f(y))), f(S), f(x), f(p), f(x), f(ans))
        as_ = ("আয় %sx আৰু %sx, ব্যয় %sy আৰু %sy ধৰো। দুয়োৰে সঞ্চয় একেই, গতিকে %sx - %sy = %sx - %sy = %s, আৰু "
               "প্ৰথম দুটা ৰাশি সমান ধৰিলে y = %s পোৱা যায়। স্থাপন কৰিলে %sx - %s = %s, গতিকে x = %s আৰু A ৰ "
               "আয় %s x %s = %s। ") % (f(p), f(q), f(r), f(s_), f(p), f(r), f(q), f(s_), f(S),
                                        ('x' if y == 1 else '%s x' % f(y)), f(p),
                                        ('%sx' % f(r) if y == 1 else '%s x %sx' % (f(r), f(y))), f(S), f(x), f(p), f(x),
                                        f(ans))
    elif kind == 'coins':
        p, q, r, V = a
        x = V / (p + q / 2 + r / 4)
        en = ("The counts are %sx, %sx and %sx, but the value of each coin is not one rupee. The total value is %sx + "
              "%s x %sx + %s x %sx = %sx = %s, so x = %s and the 1-rupee coins number %s x %s = %s. Counting the coins "
              "without their values is the mistake this row invites. ") % (
            f(p), f(q), f(r), f(p), f(Fr(1, 2)), f(q), f(Fr(1, 4)), f(r), f(p + q / 2 + r / 4), f(V), f(x), f(p), f(x),
            f(ans))
        as_ = ("মুদ্ৰাৰ সংখ্যা %sx, %sx আৰু %sx, কিন্তু প্ৰতিটো মুদ্ৰাৰ মূল্য এক টকা নহয়। মুঠ মূল্য %sx + %s x %sx + %s x "
               "%sx = %sx = %s, গতিকে x = %s আৰু 1 টকাৰ মুদ্ৰা %s x %s = %s। মুদ্ৰাৰ মূল্য নধৰি মাত্ৰ সংখ্যা গণাটোৱেই "
               "ইয়াৰ ভুল। ") % (f(p), f(q), f(r), f(p), f(Fr(1, 2)), f(q), f(Fr(1, 4)), f(r),
                                f(p + q / 2 + r / 4), f(V), f(x), f(p), f(x), f(ans))
    else:
        v = opts[key]['_val']
        x, y, z, w = v[1]
        en = ("A proportion a : b = c : d holds only when the product of the extremes equals the product of the means, "
              "ad = bc. Testing %s : %s = %s : %s this way gives %s x %s = %s on one side and %s x %s = %s on the "
              "other, and the two agree, so this option is a true proportion. Every other option has to be tested the "
              "same way, and each one fails. ") % (
            f(x), f(y), f(z), f(w), f(x), f(w), f(x * w), f(y), f(z), f(y * z))
        as_ = ("a : b = c : d সমানুপাত তেতিয়াহে সত্য যেতিয়া প্ৰান্ত পদৰ পূৰণফল মধ্যপদৰ পূৰণফলৰ সমান, অৰ্থাৎ ad = bc। "
               "%s : %s = %s : %s ক এইদৰে পৰীক্ষা কৰিলে এফালে %s x %s = %s আৰু আনফালে %s x %s = %s, দুয়ো মিলে, গতিকে "
               "এইটোৱেই সত্য সমানুপাত। বাকী প্ৰতিটো বিকল্প একেইদৰে পৰীক্ষা কৰিলে বিফল হয়। ") % (
            f(x), f(y), f(z), f(w), f(x), f(w), f(x * w), f(y), f(z), f(y * z))

    w_en, w_as = wrongs(kind, a, opts, key, ans)
    if kind == 'proportion':
        check_en = 'Check: in %s the cross products are equal, and no other option balances.' % opts[key]['en']
        check_as = 'পৰীক্ষা: %s ত ক্ৰছ পূৰণফল দুটা সমান, আন কোনো বিকল্প নিমিলে।' % opts[key]['as']
    elif kind in ('chain2', 'chain3'):
        check_en = 'Check: the middle term is %s in both links, and the end terms give %s.' % (
            f(a[1] * a[2]), f(ans) if kind == 'chain2' else '%s : %s : %s' % (f(a[0] * a[2]), f(a[1] * a[2]), f(a[3] * a[1])))
        check_as = 'পৰীক্ষা: দুয়ো লিঙ্কত মাজৰ পদ %s, আৰু মূৰৰ পদে %s দিয়ে।' % (
            f(a[1] * a[2]), f(ans) if kind == 'chain2' else '%s : %s : %s' % (f(a[0] * a[2]), f(a[1] * a[2]), f(a[3] * a[1])))
    else:
        shown = ratio_txt(ans) if kind in RATIO_KINDS else f(ans)
        check_en = 'Check: the working gives %s, and no other option carries that value.' % shown
        check_as = 'পৰীক্ষা: হিচাপে %s দিয়ে, আৰু আন কোনো বিকল্পে সেই মান নিদিয়ে।' % shown
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en']))
            continue
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = parse(o['en'])
        key = None
        for idx, o in enumerate(q['options']):
            v = o['_val']
            if v is None:
                continue
            if kind == 'proportion':
                if v[0] == 'p' and v[1][0] * v[1][3] == v[1][1] * v[1][2]:
                    key = idx
                    break
            elif v[0] == 'r' and ans is not None and isinstance(ans, Fr):
                if Fr(v[1], v[2]) == Fr(ans):
                    key = idx
                    break
            elif v[0] == 'n' and ans is not None and abs(Fr(v[1]) - Fr(ans)) <= Fr(1, 100):
                key = idx
                break
        if key is None and kind == 'chain3':
            pa, pb, pc, pd = a
            want = [int(pa * pc), int(pb * pc), int(pd * pb)]
            g = math.gcd(math.gcd(want[0], want[1]), want[2])
            want = [w // g for w in want]
            for idx, o in enumerate(q['options']):
                if o['en'].count(':') == 2:
                    got = [int(x) for x in o['en'].split(':')]
                    g2 = math.gcd(math.gcd(got[0], got[1]), got[2])
                    if [x // g2 for x in got] == want:
                        key = idx
                        break
        if key is None:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        if key != q['correct']:
            bad.append((i, 'key', str(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
