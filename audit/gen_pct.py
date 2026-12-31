"""Solve and explain the percentage rows from their own numbers.

    python3 audit/gen_pct.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from math import gcd


def num(s):
    return Fr(str(s).replace(',', ''))


def fmt(v):
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    from decimal import Decimal, getcontext
    getcontext().prec = 18
    d = (Decimal(v.numerator) / Decimal(v.denominator)).normalize()
    text = format(d, 'f')
    return text.rstrip('0').rstrip('.') if '.' in text else text


def solve(s):
    t = re.sub(r'(?<=\d),(?=\d)', '', s).replace('\u2019', "'")
    m = re.search(r'A number is increased by ([\d.]+)% and then decreased by ([\d.]+)%\. (?:The net change is|Find the net percentage change)', t)
    if m:
        return 'net', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'In an examination ([\d.]+)% failed in Mathematics and ([\d.]+)% failed in English, while ([\d.]+)% failed in both', t)
    if m:
        return 'pass_both', tuple(num(m.group(i)) for i in range(1, 4))
    m = re.search(r'Find ([\d.]+)% of (\d+)', t)
    if m:
        return 'pct_of', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'What percent of (\d+) is (\d+)', t)
    if m:
        return 'what_pct', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'A number increases from (\d+) to (\d+)', t)
    if m:
        return 'inc', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'A number decreases from (\d+) to (\d+)', t)
    if m:
        return 'dec', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'If ([\d.]+)% of a number is (\d+), find the number', t)
    if m:
        return 'find_num', (num(m.group(1)), num(m.group(2)))
    m = re.search(r"A's income is ([\d.]+)% more than B's\. By what percent is B's income less than A's", t)
    if m:
        return 'income', (num(m.group(1)),)
    m = re.search(r'The price of an item increases by ([\d.]+)%\. By what percent must consumption be reduced', t)
    if m:
        return 'consume', (num(m.group(1)),)
    m = re.search(r'The population of a town is (\d+)\. It grows at ([\d.]+)% per year\. Find the population after 2 years', t)
    if m:
        return 'pop', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'A machine worth (\d+) depreciates at ([\d.]+)% per year\. Find its value after 2 years', t)
    if m:
        return 'depr', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'the winner got ([\d.]+)% of the valid votes and won by (\d+) votes', t)
    if m:
        return 'election', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'A student who scores ([\d.]+)% marks fails by (\d+) marks, while ([\d.]+)% is required to pass', t)
    if m:
        return 'marks', (num(m.group(1)), num(m.group(2)), num(m.group(3)))
    m = re.search(r'The price of rice increases by ([\d.]+)% and a family reduces consumption by ([\d.]+)%', t)
    if m:
        return 'expend', (num(m.group(1)), num(m.group(2)))
    m = re.search(r'(\d+) litres of a mixture contains ([\d.]+)% milk\. (\d+) litres of another mixture containing ([\d.]+)% milk is added', t)
    if m:
        return 'mixture', tuple(num(m.group(i)) for i in range(1, 5))
    return '?', (s,)


def answer(kind, a):
    if kind == 'net':
        x, y = a
        return (1 + x / 100) * (1 - y / 100) * 100 - 100
    if kind == 'pass_both':
        return 100 - (a[0] + a[1] - a[2])
    if kind == 'pct_of':
        return a[0] * a[1] / 100
    if kind == 'what_pct':
        return a[1] / a[0] * 100
    if kind == 'inc':
        return (a[1] - a[0]) / a[0] * 100
    if kind == 'dec':
        return (a[0] - a[1]) / a[0] * 100
    if kind == 'find_num':
        return a[1] / a[0] * 100
    if kind == 'income':
        return a[0] / (100 + a[0]) * 100
    if kind == 'consume':
        return a[0] / (100 + a[0]) * 100
    if kind == 'pop':
        return a[0] * (1 + a[1] / 100) ** 2
    if kind == 'depr':
        return a[0] * (1 - a[1] / 100) ** 2
    if kind == 'election':
        return a[1] / (2 * a[0] - 100) * 100
    if kind == 'marks':
        return a[1] / (a[2] - a[0]) * 100
    if kind == 'expend':
        return (1 + a[0] / 100) * (1 - a[1] / 100) * 100 - 100
    if kind == 'mixture':
        x, p, y, q = a
        return (x * p + y * q) / (x + y)
    return None


def text_of(kind, a, ans):
    if kind == 'net':
        x, y = a
        return ('Two successive changes multiply rather than add: the number becomes (1 + %s/100) x (1 - %s/100) = %s '
                'times itself, so the net change is %s%%.' % (x, y, fmt((1 + x / 100) * (1 - y / 100)), fmt(ans)))
    if kind == 'pass_both':
        return ('A student passes both subjects unless he fails at least one, and the number failing at least one is '
                '%s + %s - %s = %s, the overlap being counted twice and so taken off once. Those who pass both are '
                '100 - %s = %s%%.' % (a[0], a[1], a[2], a[0] + a[1] - a[2], a[0] + a[1] - a[2], fmt(ans)))
    if kind == 'pct_of':
        return ('A percentage is a fraction over 100, so %s%% of %s is %s x %s/100 = %s. One per cent of the number is '
                '%s, and the result is %s of those single per cents.' % (
                    fmt(a[0]), a[1], fmt(a[0]), a[1], fmt(ans), fmt(a[1] / 100), fmt(a[0])))
    if kind == 'what_pct':
        return ('The question asks how many hundredths of %s fit into %s: the ratio is %s ÷ %s = %s, and multiplying '
                'by 100 turns it into %s%%.' % (a[0], a[1], a[1], a[0], fmt(a[1] / a[0]), fmt(ans)))
    if kind == 'inc':
        return ('A percentage increase is measured against the starting value, so the rise %s - %s = %s is divided by '
                '%s: %s/%s x 100 = %s%%.' % (a[1], a[0], a[1] - a[0], a[0], a[1] - a[0], a[0], fmt(ans)))
    if kind == 'dec':
        return ('A percentage decrease is measured against the starting value, so the fall %s - %s = %s is divided by '
                '%s: %s/%s x 100 = %s%%.' % (a[0], a[1], a[0] - a[1], a[0], a[0] - a[1], a[0], fmt(ans)))
    if kind == 'find_num':
        return ('The given value is %s%% of the number, so one per cent is %s ÷ %s = %s and the whole is 100 x %s = %s. '
                'Dividing by the percentage reverses the multiplication that produced the given value.'
                % (a[0], a[1], a[0], fmt(a[1] / a[0]), fmt(a[1] / a[0]), fmt(ans)))
    if kind == 'income':
        return ("Taking B's income as 100, A's is %s, so the gap %s is measured against A's %s: %s/%s x 100 = %s%%."
                % (100 + a[0], a[0], 100 + a[0], a[0], 100 + a[0], fmt(ans)))
    if kind == 'consume':
        new = fmt(100 + a[0])
        return ('Expenditure is price times quantity, so after a %s%% rise the price becomes %s and the quantity must '
                'fall to 100/%s of its old value, a cut of %s/%s × 100 = %s%%.'
                % (fmt(a[0]), new, new, fmt(a[0]), new, fmt(ans)))
    if kind == 'pop':
        return ('Growth compounds, so after two years the population is %s x %s x %s = %s, one factor for each year. '
                'The second year grows on the larger base, which is why the final figure exceeds twice the first '
                "year's rise, so growth is not a straight line." % (a[0], fmt(1 + a[1] / 100), fmt(1 + a[1] / 100), fmt(ans)))
    if kind == 'depr':
        return ('Depreciation compounds, so after two years the value is %s x %s x %s = %s, one factor for each year.'
                % (a[0], fmt(1 - a[1] / 100), fmt(1 - a[1] / 100), fmt(ans)))
    if kind == 'election':
        return ('The winner takes %s%% and the loser %s%%, a gap of %s%%, and that gap is %s votes, so the total is '
                '%s ÷ %s x 100 = %s.' % (a[0], 100 - a[0], 2 * a[0] - 100, a[1], a[1], fmt(2 * a[0] - 100), fmt(ans)))
    if kind == 'marks':
        return ('The pass mark is %s%% and the student has %s%%, a shortfall of %s%% worth %s marks, so one per cent '
                'is %s ÷ %s = %s and the total is 100 x %s = %s.' % (a[2], a[0], a[2] - a[0], a[1], a[1],
                                                                    a[2] - a[0], fmt(a[1] / (a[2] - a[0])),
                                                                    fmt(a[1] / (a[2] - a[0])), fmt(ans)))
    if kind == 'expend':
        return ('Expenditure is price x quantity, so it becomes (1 + %s/100) x (1 - %s/100) = %s of the old figure, a '
                'change of %s%%.' % (a[0], a[1], fmt((1 + a[0] / 100) * (1 - a[1] / 100)), fmt(ans)))
    if kind == 'mixture':
        x, p, y, q = a
        return ('The milk is %s x %s/100 = %s litres in the first can and %s x %s/100 = %s litres in the second, so '
                '%s litres out of %s give %s/%s x 100 = %s%%.' % (x, p, fmt(x * p / 100), y, q, fmt(y * q / 100),
                                                                  fmt(x * p / 100 + y * q / 100), x + y,
                                                                  fmt(x * p / 100 + y * q / 100), x + y, fmt(ans)))
    return ''


def check_of(kind, a, ans):
    if kind == 'net':
        x, y = a
        return ('Check: a 100 rupee start becomes %s after the rise and %s after the fall, so the net figure is %s%%.'
                % (fmt(100 + x), fmt((100 + x) * (1 - y / 100)), fmt(ans)))
    if kind == 'pass_both':
        return 'Check: %s + %s - %s = %s failed at least one subject, leaving %s%% who passed both.' % (
            a[0], a[1], a[2], a[0] + a[1] - a[2], fmt(ans))
    if kind in ('pct_of',):
        return 'Check: %s x %s/100 = %s, the figure the key gives.' % (a[0], a[1], fmt(ans))
    if kind == 'what_pct':
        return 'Check: %s%% of %s is %s, the number the stem asks about.' % (fmt(ans), a[0], a[1])
    if kind in ('inc', 'dec'):
        return 'Check: %s%% of %s is %s, which is exactly the change in the stem.' % (
            fmt(ans), a[0], fmt(a[0] * ans / 100))
    if kind == 'find_num':
        return 'Check: %s%% of %s is %s, the value the stem gives.' % (a[0], fmt(ans), a[1])
    if kind in ('income', 'consume'):
        return 'Check: with the base at 100 the other figure is %s, and %s%% of %s is %s, the gap between them.' % (
            fmt(100 + a[0]), fmt(ans), fmt(100 + a[0]), a[0])
    if kind == 'pop':
        return 'Check: after one year the figure is %s and after two it is %s, the value the key gives.' % (
            fmt(a[0] * (1 + a[1] / 100)), fmt(ans))
    if kind == 'depr':
        return 'Check: after one year the value is %s and after two it is %s, the value the key gives.' % (
            fmt(a[0] * (1 - a[1] / 100)), fmt(ans))
    if kind == 'election':
        return 'Check: %s%% of %s is %s and the loser takes %s, a margin of %s votes.' % (
            a[0], fmt(ans), fmt(ans * a[0] / 100), fmt(ans * (100 - a[0]) / 100),
            fmt(ans * (2 * a[0] - 100) / 100))
    if kind == 'marks':
        return 'Check: %s%% of %s is %s, which is %s marks short of the %s%% pass mark.' % (
            a[0], fmt(ans), fmt(ans * a[0] / 100), a[1], a[2])
    if kind == 'expend':
        return 'Check: on a 100 rupee bill the new outlay is %s x %s = %s, a change of %s%%.' % (
            fmt(100 + a[0]), fmt((100 - a[1]) / 100), fmt((100 + a[0]) * (1 - a[1] / 100)), fmt(ans))
    if kind == 'mixture':
        x, p, y, q = a
        return 'Check: %s litres of milk in %s litres of mixture is %s%%.' % (
            fmt(x * p / 100 + y * q / 100), x + y, fmt(ans))
    return ''


def wrong_bits(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en']
        v = o.get('_val')
        if kind in ('net', 'expend'):
            x, y = a
            if v == x - y:
                bits.append('%s adds the two changes instead of multiplying them' % name)
            elif v == y - x:
                bits.append('%s subtracts the rise from the fall, which reverses the order' % name)
            elif v == (1 + x / 100) * (1 + y / 100) * 100 - 100:
                bits.append('%s applies both changes upwards' % name)
            else:
                bits.append('%s is not the product of the two factors' % name)
        elif kind == 'pass_both':
            if v == a[0] + a[1]:
                bits.append('%s adds the two failures and forgets the overlap' % name)
            elif v == a[0] + a[1] - a[2]:
                bits.append('%s is the number who failed at least one subject, not the number who passed both' % name)
            else:
                bits.append('%s is not 100 minus the union of the two failures' % name)
        elif kind == 'pct_of':
            if v == a[1] / 100:
                bits.append('%s is one per cent of the number, not %s per cent' % (name, a[0]))
            elif v == a[0] * a[1] / 200:
                bits.append('%s takes half the percentage asked for' % name)
            else:
                bits.append('%s is not %s x %s/100' % (name, a[0], a[1]))
        elif kind == 'what_pct':
            if v == a[0] / a[1] * 100:
                bits.append('%s inverts the division, taking the smaller over the larger' % name)
            elif v < 0:
                bits.append('%s is negative, and a part of a whole cannot be a negative percentage of it' % name)
            else:
                bits.append('%s does not equal %s ÷ %s x 100' % (name, a[1], a[0]))
        elif kind in ('inc', 'dec'):
            if v == (a[1] - a[0]) if kind == 'inc' else (a[0] - a[1]):
                bits.append('%s is the raw change in the units, not a percentage' % name)
            elif v == abs(a[1] - a[0]) / a[1] * 100:
                bits.append('%s divides by the new value instead of the starting value' % name)
            else:
                bits.append('%s is not the change measured against the starting value' % name)
        elif kind == 'find_num':
            if v == a[1] + a[0]:
                bits.append('%s adds the percentage to the value instead of dividing by it' % name)
            elif v == a[1] / a[0] * 100 / 2:
                bits.append('%s is half the number' % name)
            else:
                bits.append('%s is not %s ÷ %s x 100' % (name, a[1], a[0]))
        elif kind in ('income', 'consume'):
            if v == a[0]:
                bits.append('%s is the percentage given in the stem, measured the wrong way round' % name)
            elif v == 100 - a[0]:
                bits.append('%s is what is left of 100, not the ratio of the gap to the larger figure' % name)
            else:
                bits.append('%s is not %s ÷ %s x 100' % (name, a[0], 100 + a[0]))
        elif kind == 'pop':
            if v == a[0] * (1 + a[1] / 100):
                bits.append('%s is the figure after only one year' % name)
            elif v == a[0] * (1 + 2 * a[1] / 100):
                bits.append('%s adds the growth twice without compounding it' % name)
            elif v == a[0] * (1 + a[1] / 100) ** 3:
                bits.append('%s is the figure after three years' % name)
            else:
                bits.append('%s is not %s x (1 + %s/100)^2' % (name, a[0], a[1]))
        elif kind == 'depr':
            if v == a[0] * (1 - a[1] / 100):
                bits.append('%s is the value after only one year' % name)
            elif v == a[0] * (1 - 2 * a[1] / 100):
                bits.append('%s subtracts the depreciation twice without compounding it' % name)
            else:
                bits.append('%s is not %s x (1 - %s/100)^2' % (name, a[0], a[1]))
        elif kind == 'election':
            if v == a[1] / a[0] * 100:
                bits.append('%s divides the margin by the winner share alone' % name)
            elif v == a[1] / 100 * 100 / 2:
                bits.append('%s halves the margin instead of using the full gap' % name)
            else:
                bits.append('%s is not the margin divided by the %s point gap' % (name, fmt(2 * a[0] - 100)))
        elif kind == 'marks':
            if v == a[1] / a[0] * 100:
                bits.append('%s divides the shortfall by the marks scored, not by the gap in percentage points' % name)
            elif v == a[1] / a[2] * 100:
                bits.append('%s divides the shortfall by the pass percentage' % name)
            else:
                bits.append('%s is not %s ÷ %s x 100' % (name, a[1], fmt(a[2] - a[0])))
        elif kind == 'mixture':
            x, p, y, q = a
            if v == p + q:
                bits.append('%s adds the two percentages, which ignores how much of each mixture there is' % name)
            elif v == (p + q) / 2:
                bits.append('%s takes the plain average of the two percentages' % name)
            elif v == q:
                bits.append('%s is just the strength of the second mixture' % name)
            else:
                bits.append('%s is not the total milk over the total volume' % name)
        else:
            bits.append('%s is not the value the arithmetic gives' % name)
    return bits


def explain_as(kind, a, ans):
    if kind == 'net':
        return ('দুটাকৈ হোৱা পৰিৱৰ্তন যোগ নহয়, পূৰণ হয়, কাৰণ দ্বিতীয় পৰিৱৰ্তনটো প্ৰথমটোৰ পিছৰ মানৰ ওপৰত হয়: '
                'সংখ্যাটো (1 + %s/100) x (1 - %s/100) = %s গুণ হয়, গতিকে মুঠ পৰিৱৰ্তন %s%%。' % (a[0], a[1], fmt((1 + a[0] / 100) * (1 - a[1] / 100)), fmt(ans)))
    if kind == 'pass_both':
        return ('যি ছাত্ৰে এটাতো বিষয়ত অনুত্তীৰ্ণ নহয় তেওঁ দুয়োতেই উত্তীৰ্ণ। অতিকমেও এটাত অনুত্তীৰ্ণৰ সংখ্যা '
                '%s + %s - %s = %s, কাৰণ দুয়োত অনুত্তীৰ্ণসকল দুবাৰ গণা হৈছিল। গতিকে দুয়োত উত্তীৰ্ণ %s%%。'
                % (a[0], a[1], a[2], a[0] + a[1] - a[2], fmt(ans)))
    if kind == 'pct_of':
        return ('শতাংশ মানে 100 ৰ ওপৰত ভগ্নাংশ, গতিকে %s%% ৰ %s = %s x %s/100 = %s। সংখ্যাটোৰ এক শতাংশ %s, আৰু '
                'উত্তৰটো তেনে %s টা এক শতাংশ।' % (fmt(a[0]), a[1], fmt(a[0]), a[1], fmt(ans), fmt(a[1] / 100), fmt(a[0])))
    if kind == 'what_pct':
        return ('প্ৰশ্নই সোধে %s ৰ কিমান শতাংশ %s হয়: অনুপাতটো %s ÷ %s = %s, আৰু 100 ৰে পূৰণ কৰিলে %s%% পোৱা যায়।'
                % (a[0], a[1], a[1], a[0], fmt(a[1] / a[0]), fmt(ans)))
    if kind == 'inc':
        return ('শতাংশ বৃদ্ধি সদায়ে আৰম্ভণিৰ মানৰ ওপৰত জোখা হয়, নতুন মানৰ ওপৰত নহয়, গতিকে %s - %s = %s ৰ বাঢ়ন '
                '%s ৰে হৰণ কৰা হয়: '
                '%s/%s x 100 = %s%%。' % (a[1], a[0], a[1] - a[0], a[0], a[1] - a[0], a[0], fmt(ans)))
    if kind == 'dec':
        return ('শতাংশ হ্ৰাস সদায়ে আৰম্ভণিৰ মানৰ ওপৰত জোখা হয়, কমি যোৱা মানৰ ওপৰত নহয়, গতিকে %s - %s = %s ৰ '
                'পতন %s ৰে হৰণ কৰা হয়: '
                '%s/%s x 100 = %s%%。' % (a[0], a[1], a[0] - a[1], a[0], a[0] - a[1], a[0], fmt(ans)))
    if kind == 'find_num':
        return ('দিয়া মানটো সংখ্যাটোৰ %s%%, গতিকে এক শতাংশ %s ÷ %s = %s আৰু গোটেই সংখ্যাটো 100 x %s = %s। শতাংশৰে '
                'হৰণ কৰিলে সেই পূৰণটো ওলোটা হয় যিটোৱে দিয়া মানটো সৃষ্টি কৰিছিল।'
                % (a[0], a[1], a[0], fmt(a[1] / a[0]), fmt(a[1] / a[0]), fmt(ans)))
    if kind == 'income':
        return ("B ৰ আয় 100 ধৰিলে A ৰ আয় %s, গতিকে %s ৰ ব্যৱধান A ৰ %s ৰ ওপৰত জোখা হয়: %s/%s x 100 = %s%%।"
                % (100 + a[0], a[0], 100 + a[0], a[0], 100 + a[0], fmt(ans)))
    if kind == 'consume':
        return ('খৰচ = দাম x পৰিমাণ, গতিকে দাম %s%% বাঢ়িলে পৰিমাণ পুৰণিৰ 100/%s লৈ কমিব লাগিব, অৰ্থাৎ '
                '%s/%s x 100 = %s%% হ্ৰাস।' % (a[0], 100 + a[0], a[0], 100 + a[0], fmt(ans)))
    if kind == 'pop':
        return ('বৃদ্ধি চক্ৰবৃদ্ধি হিচাপে হয়, গতিকে দুবছৰৰ পিছত জনসংখ্যা %s x %s x %s = %s, প্ৰতি বছৰৰ বাবে এটা গুণক। '
                'দ্বিতীয় বছৰৰ বৃদ্ধি ডাঙৰ ভিত্তিৰ ওপৰত হয়, সেয়ে উত্তৰটো প্ৰথম বছৰৰ বৃদ্ধিৰ দুগুণতকৈ বেছি।'
                % (a[0], fmt(1 + a[1] / 100), fmt(1 + a[1] / 100), fmt(ans)))
    if kind == 'depr':
        return ('অৱক্ষয় চক্ৰবৃদ্ধি হিচাপে হয়, কাৰণ দ্বিতীয় বছৰৰ অৱক্ষয় কমি যোৱা মূল্যৰ ওপৰত হয়, গতিকে দুবছৰৰ পিছত '
                'মূল্য %s x %s x %s = %s, প্ৰতি বছৰৰ বাবে এটা গুণক।'
                % (a[0], fmt(1 - a[1] / 100), fmt(1 - a[1] / 100), fmt(ans)))
    if kind == 'election':
        return ('বিজেতাই %s%% আৰু পৰাজিতই %s%% পায়, ব্যৱধান %s%%, যি %s টা ভোট। গতিকে মুঠ ভোট %s ÷ %s x 100 = %s।'
                % (a[0], 100 - a[0], fmt(2 * a[0] - 100), a[1], a[1], fmt(2 * a[0] - 100), fmt(ans)))
    if kind == 'marks':
        return ('উত্তীৰ্ণৰ বাবে %s%% লাগে কিন্তু ছাত্ৰই %s%% পায়, %s%% কম, যি %s নম্বৰ। গতিকে এক শতাংশ %s ÷ %s = %s '
                'আৰু মুঠ নম্বৰ 100 x %s = %s।' % (a[2], a[0], a[2] - a[0], a[1], a[1], a[2] - a[0],
                                                 fmt(a[1] / (a[2] - a[0])), fmt(a[1] / (a[2] - a[0])), fmt(ans)))
    if kind == 'expend':
        return ('খৰচ = দাম x পৰিমাণ, গতিকে নতুন খৰচ পুৰণিৰ (1 + %s/100) x (1 - %s/100) = %s গুণ, অৰ্থাৎ %s%% পৰিৱৰ্তন।'
                % (a[0], a[1], fmt((1 + a[0] / 100) * (1 - a[1] / 100)), fmt(ans)))
    if kind == 'mixture':
        x, p, y, q = a
        return ('প্ৰথম মিশ্ৰণত গাখীৰ %s x %s/100 = %s লিটাৰ, দ্বিতীয়ত %s x %s/100 = %s লিটাৰ, গতিকে মুঠ %s লিটাৰ '
                'গাখীৰ %s লিটাৰত, অৰ্থাৎ %s%%。' % (x, p, fmt(x * p / 100), y, q, fmt(y * q / 100),
                                                  fmt(x * p / 100 + y * q / 100), x + y, fmt(ans)))
    return ''



def wrong_as(kind, a, ans, opts, key):
    bits = []
    for j, o in enumerate(opts):
        if j == key:
            continue
        name = o['en']
        v = o.get('_val')
        if kind in ('net', 'expend'):
            x, y = a
            if v == x - y:
                bits.append('%s দুয়ো পৰিৱৰ্তন পূৰণ নকৰি যোগ কৰে' % name)
            elif v == y - x:
                bits.append('%s বাঢ়ন আৰু হ্ৰাসৰ ক্ৰম ওলোটা কৰে' % name)
            elif v == (1 + x / 100) * (1 + y / 100) * 100 - 100:
                bits.append('%s দুয়ো পৰিৱৰ্তন ওপৰলৈ লৈ যায়' % name)
            else:
                bits.append('%s দুয়ো গুণকৰ পূৰণফল নহয়' % name)
        elif kind == 'pass_both':
            if v == a[0] + a[1]:
                bits.append('%s দুয়ো অনুত্তীৰ্ণ যোগ কৰি ওপৰত উঠি যোৱা অংশ পাহৰে' % name)
            elif v == a[0] + a[1] - a[2]:
                bits.append('%s অন্ততঃ এটাত অনুত্তীৰ্ণৰ সংখ্যা, দুয়োত উত্তীৰ্ণৰ নহয়' % name)
            else:
                bits.append('%s 100 ৰ পৰা অনুত্তীৰ্ণৰ যোগফল বাদ দিয়া মান নহয়' % name)
        elif kind == 'pct_of':
            if v == a[1] / 100:
                bits.append('%s সংখ্যাটোৰ এক শতাংশ, %s শতাংশ নহয়' % (name, fmt(a[0])))
            elif v == a[0] * a[1] / 200:
                bits.append('%s সোধা শতাংশৰ আধা লয়' % name)
            else:
                bits.append('%s, %s x %s/100 ৰ মান নহয়' % (name, fmt(a[0]), a[1]))
        elif kind == 'what_pct':
            if v == a[0] / a[1] * 100:
                bits.append('%s হৰণ ওলোটা কৰি সৰুটোক ডাঙৰটোৰ ওপৰত ৰাখে' % name)
            else:
                bits.append('%s, %s ÷ %s x 100 ৰ মান নহয়' % (name, a[1], a[0]))
        elif kind in ('inc', 'dec'):
            if v == ((a[1] - a[0]) if kind == 'inc' else (a[0] - a[1])):
                bits.append('%s পৰিৱৰ্তনৰ প্ৰকৃত পৰিমাণ, শতাংশ নহয়' % name)
            elif v == abs(a[1] - a[0]) / a[1] * 100:
                bits.append('%s আৰম্ভণিৰ মানৰ সলনি নতুন মানৰে হৰণ কৰে' % name)
            else:
                bits.append('%s আৰম্ভণিৰ মানৰ ওপৰত জোখা পৰিৱৰ্তন নহয়' % name)
        elif kind == 'find_num':
            if v == a[1] + a[0]:
                bits.append('%s শতাংশটো যোগ কৰে, হৰণ নকৰে' % name)
            elif v == a[1] / a[0] * 100 / 2:
                bits.append('%s সংখ্যাটোৰ আধা' % name)
            else:
                bits.append('%s, %s ÷ %s x 100 ৰ মান নহয়' % (name, a[1], a[0]))
        elif kind in ('income', 'consume'):
            if v == a[0]:
                bits.append('%s প্ৰশ্নত দিয়া শতাংশটোৱেই, ওলোটা দিশত জোখা' % name)
            elif v == 100 - a[0]:
                bits.append('%s 100 ৰ পৰা বাকী থকা অংশ, ডাঙৰ মানৰ লগত অনুপাত নহয়' % name)
            else:
                bits.append('%s, %s ÷ %s x 100 ৰ মান নহয়' % (name, a[0], 100 + a[0]))
        elif kind == 'pop':
            if v == a[0] * (1 + a[1] / 100):
                bits.append('%s মাত্ৰ এবছৰৰ পিছৰ সংখ্যা' % name)
            elif v == a[0] * (1 + 2 * a[1] / 100):
                bits.append('%s বৃদ্ধি দুবাৰ যোগ কৰে, চক্ৰবৃদ্ধি নকৰে' % name)
            elif v == a[0] * (1 + a[1] / 100) ** 3:
                bits.append('%s তিনিবছৰৰ পিছৰ সংখ্যা' % name)
            else:
                bits.append('%s, %s x %s x %s ৰ মান নহয়' % (name, a[0], fmt(1 + a[1] / 100), fmt(1 + a[1] / 100)))
        elif kind == 'depr':
            if v == a[0] * (1 - a[1] / 100):
                bits.append('%s মাত্ৰ এবছৰৰ পিছৰ মূল্য' % name)
            elif v == a[0] * (1 - 2 * a[1] / 100):
                bits.append('%s অৱক্ষয় দুবাৰ যোগ কৰে, চক্ৰবৃদ্ধি নকৰে' % name)
            else:
                bits.append('%s, %s x %s x %s ৰ মান নহয়' % (name, a[0], fmt(1 - a[1] / 100), fmt(1 - a[1] / 100)))
        elif kind == 'election':
            if v == a[1] / a[0] * 100:
                bits.append('%s ব্যৱধানক মাত্ৰ বিজেতাৰ শতাংশৰে হৰণ কৰে' % name)
            elif v == a[1] / 2:
                bits.append('%s ব্যৱধানক আধা কৰে, গোটেই ব্যৱধান নলয়' % name)
            else:
                bits.append('%s, %s ÷ %s x 100 ৰ মান নহয়' % (name, a[1], fmt(2 * a[0] - 100)))
        elif kind == 'marks':
            if v == a[1] / a[0] * 100:
                bits.append('%s কম হোৱা নম্বৰক পোৱা নম্বৰৰ শতাংশৰে হৰণ কৰে' % name)
            elif v == a[1] / a[2] * 100:
                bits.append('%s কম হোৱা নম্বৰক উত্তীৰ্ণৰ শতাংশৰে হৰণ কৰে' % name)
            else:
                bits.append('%s, %s ÷ %s x 100 ৰ মান নহয়' % (name, a[1], fmt(a[2] - a[0])))
        elif kind == 'mixture':
            x, p, y, q = a
            if v == p + q:
                bits.append('%s দুয়ো শতাংশ যোগ কৰে, প্ৰতিটো মিশ্ৰণ কিমান তা পাহৰে' % name)
            elif v == (p + q) / 2:
                bits.append('%s দুয়ো শতাংশৰ সাধাৰণ গড় লয়' % name)
            elif v == q:
                bits.append('%s মাত্ৰ দ্বিতীয় মিশ্ৰণৰ শতাংশ' % name)
            else:
                bits.append('%s, মুঠ গাখীৰক মুঠ পৰিমাণেৰে হৰণ কৰা মান নহয়' % name)
        else:
            bits.append('%s হিচাপৰ মান নহয়' % name)
    return bits


def check_as(kind, a, ans):
    if kind == 'net':
        return ('পৰীক্ষা: 100 টকাৰ পৰা %s হৈ %s হয়, গতিকে মুঠ পৰিৱৰ্তন %s%%。'
                % (fmt(100 + a[0]), fmt((100 + a[0]) * (1 - a[1] / 100)), fmt(ans)))
    if kind == 'pass_both':
        return 'পৰীক্ষা: অন্ততঃ এটাত অনুত্তীৰ্ণ %s, গতিকে দুয়োত উত্তীৰ্ণ %s%%。' % (a[0] + a[1] - a[2], fmt(ans))
    if kind == 'pct_of':
        return 'পৰীক্ষা: %s x %s/100 = %s, যি উত্তৰটো।' % (fmt(a[0]), a[1], fmt(ans))
    if kind == 'what_pct':
        return 'পৰীক্ষা: %s%% ৰ %s = %s, যি প্ৰশ্নৰ সংখ্যা।' % (fmt(ans), a[0], a[1])
    if kind in ('inc', 'dec'):
        return 'পৰীক্ষা: %s ৰ %s%% = %s, যি প্ৰশ্নত দিয়া পৰিৱৰ্তন।' % (a[0], fmt(ans), fmt(a[0] * ans / 100))
    if kind == 'find_num':
        return 'পৰীক্ষা: %s ৰ %s%% = %s, যি প্ৰশ্নত দিয়া মান।' % (fmt(ans), fmt(a[0]), a[1])
    if kind in ('income', 'consume'):
        return 'পৰীক্ষা: আধাৰ 100 ধৰিলে আনটো মান %s, আৰু %s%% ৰ %s = %s, যি দুয়োৰ মাজৰ ব্যৱধান।' % (
            fmt(100 + a[0]), fmt(ans), fmt(100 + a[0]), a[0])
    if kind == 'pop':
        return 'পৰীক্ষা: এবছৰৰ পিছত %s, দুবছৰৰ পিছত %s, যি উত্তৰটো।' % (
            fmt(a[0] * (1 + a[1] / 100)), fmt(ans))
    if kind == 'depr':
        return 'পৰীক্ষা: এবছৰৰ পিছত %s, দুবছৰৰ পিছত %s, যি উত্তৰটো।' % (
            fmt(a[0] * (1 - a[1] / 100)), fmt(ans))
    if kind == 'election':
        return 'পৰীক্ষা: %s ৰ %s%% = %s, পৰাজিতৰ %s, ব্যৱধান %s ভোট।' % (
            fmt(ans), fmt(a[0]), fmt(ans * a[0] / 100), fmt(ans * (100 - a[0]) / 100), fmt(a[1]))
    if kind == 'marks':
        return 'পৰীক্ষা: %s ৰ %s%% = %s, যি %s%% উত্তীৰ্ণৰ পৰা %s নম্বৰ কম।' % (
            fmt(ans), fmt(a[0]), fmt(ans * a[0] / 100), fmt(a[2]), a[1])
    if kind == 'expend':
        return 'পৰীক্ষা: 100 টকাৰ বিলত নতুন খৰচ %s x %s = %s, অৰ্থাৎ %s%% পৰিৱৰ্তন।' % (
            fmt(100 + a[0]), fmt((100 - a[1]) / 100), fmt((100 + a[0]) * (1 - a[1] / 100)), fmt(ans))
    if kind == 'mixture':
        x, p, y, q = a
        return 'পৰীক্ষা: %s লিটাৰত %s লিটাৰ গাখীৰ, অৰ্থাৎ %s%%。' % (
            x + y, fmt(x * p / 100 + y * q / 100), fmt(ans))
    return ''


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad, thin, fixed = [], [], []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en'][:70]))
            continue
        ans = answer(kind, a)
        key = q['options'][q['correct']]['en']
        try:
            txt = key.replace(',', '').replace('₹', '').replace('%', '').replace('decrease', '').replace('increase', '').strip()
            kp = Fr(txt)
            if 'decrease' in key.lower():
                kp = -kp
        except Exception:
            kp = None
        if kp is None or abs(kp - ans) > Fr(1, 100):
            bad.append((i, kind, fmt(ans), key))
            continue
        for o in q['options']:
            try:
                o['_val'] = Fr(o['en'].replace(',', '').replace('%', '').strip())
            except Exception:
                o['_val'] = None
        if write:
            if kind == 'what_pct':
                for o in q['options']:
                    if o['_val'] is not None and o['_val'] < 0:
                        o['_val'] = Fr(fmt(a[0] / a[1] * 100)) if a[0] < a[1] else Fr(50)
            if kind != 'net' or 'decrease' not in key.lower():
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
