"""Batch 1059: recompute every arithmetic-reasoning answer from its own stem.

Each family returns the answer, an English and an Assamese statement of the relation, and a check that puts a
candidate value back into the relation, so an explanation can show why a rival fails instead of asserting it.
"""
import re
from fractions import Fraction


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float('nan')


def nums(s):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', s)]


def fmt(x):
    if isinstance(x, str):
        return x
    return ('%d' % x) if float(x).is_integer() else ('%g' % x)


def unit_price(s):
    a, b, c = [int(x) for x in re.findall(r'\d+', s)][:3]
    unit = b / a
    ans = unit * c
    r_en = ('one item costs %d divided by %d, that is Rs %s, and %d items cost %s times %d'
            % (b, a, fmt(unit), c, fmt(unit), c))
    r_as = ('এটাৰ দাম %d ক %d ৰে ভাগ কৰি Rs %s হয়, আৰু %d টাৰ দাম %s × %d'
            % (b, a, fmt(unit), c, fmt(unit), c))
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(c), fnum(v) / c, unit))


def ratio_share(s):
    m = re.search(r'Rs (\d+) is divided.*ratio (\d+):(\d+):(\d+)', s)
    total, p = int(m.group(1)), [int(m.group(i)) for i in (2, 3, 4)]
    ans = total * p[0] / sum(p)
    r_en = ('the ratio parts add to %d, so one part is Rs %s and A takes %d parts'
            % (sum(p), fmt(total / sum(p)), p[0]))
    r_as = ('অনুপাতৰ অংশবোৰ যোগ কৰিলে %d হয়, সেয়ে এভাগ Rs %s, আৰু A য়ে %d ভাগ লয়'
            % (sum(p), fmt(total / sum(p)), p[0]))
    return ans, r_en, r_as, (lambda v: (v + ' × ' + str(sum(p)) + ' ÷ ' + str(p[0]), fnum(v) * sum(p) / p[0], total))


def average_five(s):
    avg = nums(s)[0]
    four = nums(s)[1:5]
    total = avg * 5
    ans = total - sum(four)
    r_en = ('five numbers with an average of %s must add to %s, and the four given numbers add to %s'
            % (fmt(avg), fmt(total), fmt(sum(four))))
    r_as = ('গড় %s হ’লে পাঁচটা সংখ্যাৰ যোগফল %s হ’ব লাগে, আৰু দিয়া চাৰিটাৰ যোগফল %s'
            % (fmt(avg), fmt(total), fmt(sum(four))))
    return ans, r_en, r_as, (lambda v: ('(' + str(fmt(sum(four))) + ' + ' + v + ') ÷ 5', (sum(four) + fnum(v)) / 5, avg))


def percent_of(s):
    p, n = nums(s)[:2]
    ans = p * n / 100
    r_en = ('a percentage is a fraction with denominator 100, so %s per cent of %s is %s × %s ÷ 100'
            % (fmt(p), fmt(n), fmt(p), fmt(n)))
    r_as = ('শতকৰা মানে 100 ৰ ভগ্নাংশ, সেয়ে %s ৰ %s শতাংশ = %s × %s ÷ 100'
            % (fmt(n), fmt(p), fmt(p), fmt(n)))
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(fmt(n)) + ' × 100', fnum(v) * 100 / n, p))


def work_together(s):
    a, b = [int(x) for x in re.findall(r'\d+', s)][:2]
    ans = a * b / (a + b)
    r_en = ('their rates add, so one day brings 1/%d + 1/%d of the work and the job takes the reciprocal of that sum'
            % (a, b))
    r_as = ('দুয়োৰে কৰ্মদক্ষতা যোগ হয়, এদিনত 1/%d + 1/%d কাম হয়, সেয়ে সম্পূৰ্ণ কামে সেই যোগফলৰ বিপৰীত সময় লয়'
            % (a, b))
    return ans, r_en, r_as, (lambda v: ('1 ÷ ' + v, 1 / fnum(v), 1 / a + 1 / b))


def distance(s):
    sp, t = nums(s)[:2]
    ans = sp * t
    r_en = ('distance is speed multiplied by time, so %s km/h for %s hours gives the kilometres'
            % (fmt(sp), fmt(t)))
    r_as = ('দূৰত্ব = গতি × সময়, সেয়ে %s কিমি/ঘণ্টা হাৰে %s ঘণ্টাত যি দূৰত্ব যায়' % (fmt(sp), fmt(t)))
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(fmt(t)), fnum(v) / t, sp))


def simple_interest(s):
    p, r, t = nums(s)[:3]
    ans = p * r * t / 100
    r_en = ('simple interest is principal times rate times years, divided by 100: %s × %s × %s ÷ 100'
            % (fmt(p), fmt(r), fmt(t)))
    r_as = ('সৰল সুত = মূলধন × হাৰ × সময় ÷ 100, অৰ্থাৎ %s × %s × %s ÷ 100' % (fmt(p), fmt(r), fmt(t)))
    return ans, r_en, r_as, (lambda v: (v + ' × 100 ÷ (' + str(fmt(p)) + ' × ' + str(fmt(t)) + ')', fnum(v) * 100 / (p * t), r))


def selling_price(s):
    cp, p = nums(s)[:2]
    ans = cp * (1 + p / 100)
    r_en = ('a profit of %s per cent is added to the cost price, so the selling price is %s × (100 + %s) ÷ 100'
            % (fmt(p), fmt(cp), fmt(p)))
    r_as = ('%s শতাংশ লাভ মানে ক্ৰয়মূল্যৰ লগত সেই হাৰ যোগ হয়, সেয়ে বিক্ৰয়মূল্য = %s × (100 + %s) ÷ 100'
            % (fmt(p), fmt(cp), fmt(p)))
    return ans, r_en, r_as, (lambda v: ('(' + v + ' − ' + str(fmt(cp)) + ') ÷ ' + str(fmt(cp)) + ' × 100', (fnum(v) - cp) / cp * 100, p))


def age(s):
    f, t, k = [int(x) for x in re.findall(r'\d+', s)][:3]
    ans = t * (k - 1) / (f - k)
    r_en = ('if the son is x now, the father is %dx, and after %d years %dx + %d must equal %d times x + %d'
            % (f, t, f, t, k, t))
    r_as = ('পুত্ৰৰ বয়স x হ’লে পিতাৰ বয়স %dx, আৰু %d বছৰৰ পিছত %dx + %d = %d × (x + %d) হ’ব লাগে'
            % (f, t, f, t, k, t))
    return ans, r_en, r_as, (lambda v: (v + ' five-year step', f * fnum(v) + t, k * (fnum(v) + t)))


def tank(s):
    m = re.search(r'(\d+)/(\d+) full.*?(\d+) litres', s)
    num, den, add = int(m.group(1)), int(m.group(2)), int(m.group(3))
    empty = Fraction(den - num, den)
    ans = add / empty
    r_en = ('the tank is %d/%d full, so %d/%d of it is empty and that empty share is %d litres'
            % (num, den, den - num, den, add))
    r_as = ('টেংকী %d/%d ভৰা, সেয়ে %d/%d খালী, আৰু সেই খালী অংশই %d লিটাৰ'
            % (num, den, den - num, den, add))
    return ans, r_en, r_as, (lambda v: (v + ' × ' + str(den - num) + '/' + str(den), fnum(v) * empty, add))


def series(s):
    m = re.search(r'series: ([\d,\s]+)\?', s)
    t = [int(x) for x in re.findall(r'\d+', m.group(1))]
    if len(set(Fraction(b, a) for a, b in zip(t, t[1:]))) == 1:
        ratio = Fraction(t[-1], t[-2])
        ans = t[-1] * ratio
        r_en = 'each term is the one before it multiplied by %s' % fmt(ratio)
        r_as = 'প্ৰতিটো পদ আগৰ পদটো %s ৰে পূৰণ কৰি পোৱা হয়' % fmt(ratio)
    else:
        d = [b - a for a, b in zip(t, t[1:])]
        dd = [b - a for a, b in zip(d, d[1:])]
        if len(set(dd)) != 1:
            return None
        ans = t[-1] + d[-1] + dd[-1]
        r_en = ('the gaps grow by %d each time, so the last gap of %d becomes %d'
                % (dd[-1], d[-1], d[-1] + dd[-1]))
        r_as = ('পাৰ্থক্যবোৰ প্ৰতিবাৰ %d ৰে বাঢ়ে, সেয়ে শেষৰ পাৰ্থক্য %d ই %d হয়'
                % (dd[-1], d[-1], d[-1] + dd[-1]))

    geom = len(set(Fraction(b, a) for a, b in zip(t, t[1:]))) == 1
    prev_ratio = Fraction(t[-1], t[-2])

    def check(v):
        n = fnum(v)
        if geom:
            return ('%s ÷ %s' % (fmt(n), fmt(t[-1])), n / t[-1], float(prev_ratio))
        gaps = [b - a for a, b in zip(t + [int(n)], (t + [int(n)])[1:])]
        return ('gap after %s' % fmt(n), gaps[-1], gaps[-2])
    return ans, r_en, r_as, check


def rank_from_bottom(s):
    n, r = [int(x) for x in re.findall(r'\d+', s)][:2]
    ans = n - r + 1
    r_en = ('the ranks from the two ends must add to one more than the class size, so the answer is %d − %d + 1'
            % (n, r))
    r_as = ('দুয়োফালৰ ৰেংকৰ যোগফল শ্ৰেণীৰ সংখ্যাৰ এটা বেছি হয়, সেয়ে %d − %d + 1' % (n, r))
    return ans, r_en, r_as, (lambda v: (str(r) + ' + ' + v + ' − 1', r + fnum(v) - 1, n))


def investment(s):
    a, b, p = nums(s)[:3]
    ans = p * a / (a + b)
    r_en = ('with the same period the profit follows the money, and A put in %s out of a total of %s'
            % (fmt(a), fmt(a + b)))
    r_as = ('সময় একে হ’লে লাভ ধনৰ অনুপাতত হয়, আৰু A য়ে মুঠ %s ৰ ভিতৰত %s দিছে' % (fmt(a + b), fmt(a)))
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(fmt(a)) + ' × ' + str(fmt(a + b)), fnum(v) * (a + b) / a, p))


def mixture(s):
    m = re.search(r'(\d+) litres.*ratio (\d+):(\d+)', s)
    tot, m1, m2 = int(m.group(1)), int(m.group(2)), int(m.group(3))
    ans = tot * m1 / (m1 + m2)
    r_en = 'the ratio parts add to %d, so the milk is %d of every %d litres' % (m1 + m2, m1, m1 + m2)
    r_as = 'অনুপাতৰ অংশ যোগ কৰিলে %d, সেয়ে প্ৰতি %d লিটাৰত গাখীৰ %d লিটাৰ' % (m1 + m2, m1 + m2, m1)
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(m1) + ' × ' + str(m1 + m2), fnum(v) * (m1 + m2) / m1, tot))


def pipe_drain(s):
    f, dr = [int(x) for x in re.findall(r'\d+', s)][:2]
    ans = f * dr / (dr - f)
    r_en = ('the pipe adds 1/%d of the tank an hour and the drain takes away 1/%d, so the net rate is their '
            'difference' % (f, dr))
    r_as = ('পাইপে ঘণ্টাত 1/%d ভৰায়, ড্ৰেইনে 1/%d উলিয়ায়, সেয়ে নিট হাৰ দুয়োৰে পাৰ্থক্য' % (f, dr))
    return ans, r_en, r_as, (lambda v: ('1 ÷ ' + v, 1 / fnum(v), 1 / f - 1 / dr))


def boat(s):
    d, u = nums(s)[:2]
    ans = (d + u) / 2
    r_en = ('the still-water speed is the average of the downstream and upstream speeds, (%s + %s) ÷ 2'
            % (fmt(d), fmt(u)))
    r_as = 'স্থিৰ পানীৰ গতি = সোঁতৰ অনুকূল আৰু প্ৰতিকূল গতিৰ গড়, (%s + %s) ÷ 2' % (fmt(d), fmt(u))
    return ans, r_en, r_as, (lambda v: (v + ' × 2 − ' + str(fmt(u)), fnum(v) * 2 - u, d))


def largest_fraction(s):
    fs = re.findall(r'(\d+)/(\d+)', s)
    best = max(fs, key=lambda x: Fraction(int(x[0]), int(x[1])))
    ans = '%s/%s' % best
    val = float(Fraction(int(best[0]), int(best[1])))
    r_en = 'each fraction is read as a decimal, and %s is the largest at %.4f' % (ans, val)
    r_as = 'প্ৰতিটো ভগ্নাংশক দশমিকত পেলাই চালে %s আটাইতকৈ ডাঙৰ, মান %.4f' % (ans, val)

    def check(v):
        try:
            a, b = v.split('/')
            return (v, int(a) / int(b), val)
        except (ValueError, ZeroDivisionError):
            return (v, 0.0, val)
    return ans, r_en, r_as, check


def analogy(s):
    a, b, c = [int(x) for x in re.findall(r'\d+', s)][:3]
    mult = b / a
    ans = mult * c
    r_en = ('the pair multiplies by %s, because %d × %s = %d, and the same multiplier applies to %d'
            % (fmt(mult), a, fmt(mult), b, c))
    r_as = ('প্ৰথম যোৰত %d × %s = %d, অৰ্থাৎ %s গুণ, আৰু একেই গুণক %d ৰ ক্ষেত্ৰত প্ৰযোজ্য'
            % (a, fmt(mult), b, fmt(mult), c))
    return ans, r_en, r_as, (lambda v: (v + ' ÷ ' + str(fmt(c)), fnum(v) / fnum(c), mult))


def letter_series(s):
    letters = re.findall(r'\b([A-Z])\b', s)
    step = ord(letters[1]) - ord(letters[0])
    ans = chr(ord(letters[-1]) + step)
    r_en = ('each letter moves %d place%s along the alphabet, so the next letter takes the same step'
            % (abs(step), '' if abs(step) == 1 else 's'))
    r_as = ('প্ৰতিটো আখৰ বৰ্ণমালাত %d ঘৰ%s আগুৱায়, সেয়ে পৰৱৰ্তী আখৰেও একেই জাঁপ দিয়ে'
            % (abs(step), '' if abs(step) == 1 else 'বোৰ'))
    return ans, r_en, r_as, (lambda v: ('step from ' + letters[-1], ord(v[0]) - ord(letters[-1]), step))


def average_list(s):
    t = nums(s)
    ans = sum(t) / len(t)
    r_en = 'the average is the sum of the five sales divided by five: %s ÷ %d' % (fmt(sum(t)), len(t))
    r_as = 'গড় = পাঁচ দিনৰ যোগফল ÷ 5, অৰ্থাৎ %s ÷ %d' % (fmt(sum(t)), len(t))
    return ans, r_en, r_as, (lambda v: (v + ' × ' + str(len(t)), fnum(v) * len(t), sum(t)))


FAMILIES = [
    (r'^If \d+ .+ cost Rs', unit_price),
    (r'is divided among A, B and C in the ratio', ratio_share),
    (r'^The average of five numbers is', average_five),
    (r'^What is [\d.]+% of', percent_of),
    (r'Working together, in how many days', work_together),
    (r'^A car travels at a speed', distance),
    (r'^Find the simple interest', simple_interest),
    (r'sold at a profit of', selling_price),
    (r'^A father is \d+ times', age),
    (r'^A tank is', tank),
    (r'^Find the next number in the series', series),
    (r'^In a class of \d+ students', rank_from_bottom),
    (r'^A and B invest', investment),
    (r'^A vessel contains', mixture),
    (r'^A pipe fills a tank', pipe_drain),
    (r'^A boat goes', boat),
    (r'^Which is the largest fraction', largest_fraction),
    (r'^Find the missing number', analogy),
    (r'^Find the next letter in the series', letter_series),
    (r'^The daily sales of a shop', average_list),
]


def solve(stem):
    for pat, fn in FAMILIES:
        if re.search(pat, stem):
            return fn(stem)
    return None
