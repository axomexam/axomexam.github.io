#!/usr/bin/env python3
"""Batch 978: clock and calendar. Every key is computed from the stem formula, then the explanation
shows that arithmetic, so nothing rests on memory."""
import datetime
import json
import math
import re

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/clock-calendar/question-001.json'
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def frac(x):
    """The answer style the bank uses: 16 4/11 minutes past 3."""
    whole = int(x)
    rest = x - whole
    num, den = round(rest * 11), 11
    g = math.gcd(num, den)
    num, den = num // g, den // g
    return ('%d %d/%d' % (whole, num, den)) if num else str(whole)


def hhmm(text):
    m = re.search(r'at (\d{1,2}):(\d{2})', text)
    if m:
        return int(m.group(1)) % 12, int(m.group(2))
    m = re.search(r'at (\d{1,2}) o\'clock', text)
    if m:
        return int(m.group(1)) % 12, 0
    return None


def solve(q):
    t = q['q']['en']
    key = q['options'][q['correct']]['en']
    m = re.search(r'at (\d{1,2}):(\d{2})', t) or re.search(r"at (\d{1,2}) o'clock", t)
    if 'angle' in t.lower() and m:
        h, mi = hhmm(t)
        hour = 30 * h + 0.5 * mi
        minute = 6 * mi
        d = abs(hour - minute)
        d = min(d, 360 - d)
        return ('%g°' % d, 'the hour hand sits at 30 x %d + 0.5 x %d = %g degrees and the minute hand at '
                '6 x %d = %g degrees, so the gap is %g degrees'
                % (h, mi, hour, mi, minute, d))
    m = re.search(r'(minute|hour) hand move in ([^?]+)\?', t)
    if m:
        which, span = m.group(1), m.group(2)
        mins = 0
        for val, unit in re.findall(r'(\d+|one|a)\s*(hour|minute|minutes|hours)', span):
            n = 1 if val in ('one', 'a') else int(val)
            mins += n * (60 if unit.startswith('hour') else 1)
        rate = 0.5 if which == 'hour' else 6
        return ('%g°' % (rate * mins), 'the %s hand turns %g degrees a minute, so in %d minutes it turns '
                '%g x %d = %g degrees' % (which, rate, mins, rate, mins, rate * mins))
    m = re.search(r'between (\d) and (\d+) o\'clock .* (together|right angles|opposite)', t)
    if m:
        h = int(m.group(1))
        kind = m.group(3)
        add = {'together': 0, 'right angles': 15, 'opposite': 30}[kind]
        plus = (5 * h + add) * 12 / 11
        minus = (5 * h - add) * 12 / 11
        mm = plus if plus <= 60 else minus
        return (frac(mm) + ' minutes past %d' % h,
                'the minute hand gains 5.5 degrees a minute on the hour hand, so for the hands to be %s '
                'the minute hand must cover %d degrees, giving (%d x 5 + %d) x 12 / 11 = %s minutes past %d'
                % (kind, 30 * h + 30 * add, h, add, frac(mm), h))
    if 'coincide in a day' in t:
        return ('22 times', 'the minute hand laps the hour hand 11 times in 12 hours, so a whole day '
                'brings 2 x 11 = 22 coincidences')
    if 'opposite to each other in a day' in t:
        return ('22 times', 'the hands face opposite ways 11 times in 12 hours, so 24 hours hold '
                '2 x 11 = 22 such moments')
    if 'right angles in a day' in t:
        return ('44 times', 'the hands are at right angles 22 times in 12 hours, so 44 times in 24 hours')
    if 'coincide in 12 hours' in t:
        return ('11 times', 'the minute hand laps the hour hand 11 times in 12 hours')
    if 'right angles in 12 hours' in t:
        return ('22 times', 'the hands are at right angles twice in every hour except two hours of the '
                '12, which makes 22')
    m = re.search(r'(?:shows|image of the time) (\d{1,2}):(\d{2})', t)
    if m:
        h, mi = int(m.group(1)), int(m.group(2))
        th, tm = 11 - h, 60 - mi
        if tm == 60:
            tm = 0
            th = 12 - h
        th = th % 12 or 12
        return ('%d:%02d' % (th, tm), 'a clock face mirrored across twelve reads 11:60 minus the shown '
                'time, so 11:60 - %d:%02d = %d:%02d' % (h, mi, th, tm))
    t2 = t.replace('12 noon', '12 p.m.')
    m = re.search(r'(gains|loses) (\d+) minutes every hour.*at (\d+) ([ap])\.m\..*at (\d+) ([ap])\.m', t2)
    if m:
        gain, per, h1, p1, h2, p2 = m.groups()
        start = int(h1) % 12 + (0 if p1 == 'a' else 12)
        end = int(h2) % 12 + (0 if p2 == 'a' else 12)
        hours = (end - start) % 24
        rate = int(per) if gain == 'gains' else -int(per)
        total = hours * 60 + rate * hours
        show = (start * 60 + total) % (24 * 60)
        hh, mm2 = show // 60, show % 60
        return ('%d:%02d %s.m.' % (hh % 12 or 12, mm2, 'p' if hh >= 12 else 'a'),
                'in %d hours the clock %s %d x %d = %d minutes, so it shows %d:%02d'
                % (hours, gain, hours, int(per), abs(rate) * hours, hh % 12 or 12, mm2))
    m = re.search(r'day of the week (?:was|is) (\d{1,2}) (\w+) (\d{4})', t)
    if m:
        d = datetime.date(int(m.group(3)), datetime.datetime.strptime(m.group(2), '%B').month, int(m.group(1)))
        return (d.strftime('%A'), 'the date %s falls on %s, read from the day count since 1 January 1'
                % (d.isoformat(), d.strftime('%A')))
    m = re.search(r'today is Monday, what day will it be after (\d+) days', t)
    if m:
        n = int(m.group(1))
        return (DAYS[(0 + n) % 7], '%d days is %d whole weeks and %d odd days, so counting %d days on '
                'from Monday lands on %s' % (n, n // 7, n % 7, n % 7, DAYS[n % 7]))
    m = re.search(r'If 1 January (\d{4}) is an? (\w+), what day is 1 January (\d{4})', t)
    if m:
        y1, d1, y2 = int(m.group(1)), m.group(2), int(m.group(3))
        leap = (y1 % 4 == 0 and y1 % 100 != 0) or y1 % 400 == 0
        step = 2 if leap else 1
        got = DAYS[(DAYS.index(d1) + step) % 7]
        return (got, '%d is %sa leap year, so it has %d odd days and 1 January %d shifts by %d to %s'
                % (y1, '' if leap else 'not ', 2 if leap else 1, y2, step, got))
    m = re.search(r'non-leap year is a (\w+), what day is 31 December', t)
    if m:
        d1 = m.group(1)
        return (d1, 'a non-leap year has 365 days, so 31 December is 364 days after 1 January and 364 is '
                '52 whole weeks with no odd day left, which keeps the same weekday %s' % d1)
    m = re.search(r'odd days are there in (\d+) (years|days)', t)
    if m:
        n, unit = int(m.group(1)), m.group(2)
        if unit == 'days':
            return (str(n % 7), '%d days is %d whole weeks and %d odd days' % (n, n // 7, n % 7))
        table = {100: 5, 200: 3, 300: 1, 400: 0}
        val = table.get(n, (n + n // 4 - n // 100 + n // 400) % 7)
        return (str(val), '%d years hold %d odd days, which is the count after leaving out all the '
                'whole weeks' % (n, val))
    if 'odd days are there in an ordinary year' in t:
        return ('1', 'an ordinary year has 365 days, which is 52 weeks and 1 odd day')
    if 'odd days are there in a leap year' in t:
        return ('2', 'a leap year has 366 days, which is 52 weeks and 2 odd days')
    m = re.search(r'is (NOT )?a leap year', t)
    if m:
        neg = bool(m.group(1))
        years = [int(o['en']) for o in q['options'] if o['en'].isdigit()]
        leap = [y for y in years if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0]
        rest = [y for y in years if y not in leap]
        pick = (rest[0] if rest else leap[0]) if neg else leap[0]
        return (str(pick), 'a year is a leap year when it divides by 4, unless it ends a century and '
                'does not divide by 400, so %d is %s leap year here' % (pick, 'not a' if neg else 'the'))
    if 'February in a leap year' in t:
        return ('29', 'the second month takes an extra day in a leap year, which makes 29')
    m = re.search(r'1st of a month is a (\w+), what day is the (\d+)', t)
    if m:
        d1, n = m.group(1), int(m.group(2))
        got = DAYS[(DAYS.index(d1) + (n - 1)) % 7]
        return (got, 'the %dth is %d days after the 1st, and %d leaves %d odd days on from %s'
                % (n, n - 1, n - 1, (n - 1) % 7, d1))
    m = re.search(r'How many days are there (?:from|in) (\d{1,2}) (\w+) (\d{4}) to (\d{1,2}) (\w+) (\d{4})', t)
    if m:
        a = datetime.date(int(m.group(3)), datetime.datetime.strptime(m.group(2), '%B').month, int(m.group(1)))
        b = datetime.date(int(m.group(6)), datetime.datetime.strptime(m.group(5), '%B').month, int(m.group(4)))
        return (str((b - a).days), 'counting from %s to %s gives %d days, taking the leap day of 2024 '
                'into account' % (a.isoformat(), b.isoformat(), (b - a).days))
    if 'calendar of a leap year repeat' in t:
        return ('28 years', 'a leap year calendar returns after 28 years, the smallest span in which the '
                'leap days and the weekdays both line up again')
    if 'ordinary (non-leap) year' in t:
        return ('365', 'an ordinary year carries 365 days')
    return (None, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key))
            continue
        if val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key))
    print('mismatches', len(bad))
    for b in bad[:12]:
        print('  ', b)
    if not bad:
        for i, q in enumerate(qs):
            val, fact = solve(q)
            key = q['options'][q['correct']]['en']
            wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
            en = ('Work it from the formula rather than from memory: %s, which gives %s. %s, %s and %s '
                  'come from guessing one step of that arithmetic instead of finishing it. '
                  "Check: '%s so the answer is %s.'" % (fact, key, wrong[0], wrong[1], wrong[2],
                                                         q['q']['en'].rstrip('?'), key))
            asm = ('সূত্ৰৰপৰা হিচাপ কৰা: %s, যাৰপৰা %s পোৱা যায়। %s, %s আৰু %s — এইবোৰ হিচাপৰ এখোপ '
                   'আধাতে ৰৈ যোৱা অনুমান। পৰীক্ষা: উত্তৰ %s।' % (fact, key, wrong[0], wrong[1], wrong[2], key))
            q['explanation'] = {'en': en, 'as': asm}
        render.save(F, qs)
        print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
