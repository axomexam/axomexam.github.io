"""Batch 1139: solve every clock and calendar row from its own stem and compare with the key."""
import datetime
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/clock-calendar/question-001.json'
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
          'September', 'October', 'November', 'December']
ANCHOR = datetime.date(2000, 1, 1)          # a Saturday


def angle(h, m):
    a = abs(30 * h - 5.5 * m)
    return min(a, 360 - a)


def together(h):
    """minutes after h o'clock when the hands coincide"""
    return 60 * h / 11


def weekday_of(d):
    return DAYS[d.weekday()]


def odd_days(d):
    return (d - ANCHOR).days % 7


def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def same_calendar(a, b):
    return leap(a) == leap(b) and datetime.date(a, 1, 1).weekday() == datetime.date(b, 1, 1).weekday()


def solve(i, stem, opts, key):
    """return (answer text, kind, numbers) or None when the row is not recognised"""
    s = stem
    m = re.search(r'angle .* at (\d+):(\d\d)', s)
    if m:
        h, mi = int(m.group(1)), int(m.group(2))
        a = angle(h % 12, mi)
        return ('%g°' % a, 'angle', dict(h=h, mi=mi, a=a, ha=30 * (h % 12) + 0.5 * mi, ma=6 * mi))
    m = re.search(r'angle .* at (\d+) o\'clock', s)
    if m:
        h = int(m.group(1))
        a = angle(h % 12, 0)
        return ('%g°' % a, 'angle', dict(h=h, mi=0, a=a, ha=30 * (h % 12), ma=0))
    m = re.search(r'between (\d+) and \d+ o\'clock will the hands .* together', s)
    if m:
        h = int(m.group(1))
        t = together(h)
        whole, frac = int(t), round((t - int(t)) * 11)
        return ('%d:%02d %d/11' % (h, whole, frac), 'together',
                dict(h=h, t=t, whole=whole, frac=frac))
    if 'coincide in a day' in s:
        return ('22', 'coincide_day', dict(n=22, per=11))
    if 'coincide in 12 hours' in s:
        return ('11', 'coincide_12', dict(n=11))
    if 'straight line' in s and 'in a day' in s:
        return ('22', 'straight_day', dict(n=22))
    if 'right angle in a day' in s:
        return ('44', 'right_day', dict(n=44))
    m = re.search(r'mirror image of the time (\d+):(\d\d)', s)
    if m:
        h, mi = int(m.group(1)), int(m.group(2))
        tot = 11 * 60 + 60 - (h * 60 + mi)
        tot %= 720
        return ('%d:%02d' % (tot // 60 or 12, tot % 60), 'mirror',
                dict(h=h, mi=mi, mh=tot // 60 or 12, mm=tot % 60))
    m = re.search(r'gains (\d+) minutes every hour.*at 12 noon, what will it show at (\d+) p\.m\.', s)
    if m:
        g, hrs = int(m.group(1)), int(m.group(2))
        gain = g * hrs
        return ('%d:%02d p.m.' % (hrs + gain // 60, gain % 60), 'gain_show',
                dict(g=g, hrs=hrs, gain=gain, h=hrs + gain // 60, mi=gain % 60))
    m = re.search(r'loses (\d+) minutes every hour.*at 12 noon, what will it show at (\d+) p\.m\.', s)
    if m:
        g, hrs = int(m.group(1)), int(m.group(2))
        loss = g * hrs
        tot = hrs * 60 - loss
        return ('%d:%02d p.m.' % (tot // 60, tot % 60), 'lose_show',
                dict(g=g, hrs=hrs, loss=loss, h=tot // 60, mi=tot % 60))
    m = re.search(r'gains (\d+) seconds every hour', s)
    if m:
        g = int(m.group(1))
        return ('%d minutes' % (g * 24 // 60), 'gain_day', dict(g=g, secs=g * 24, mins=g * 24 // 60))
    m = re.search(r'loses (\d+) minutes in 24 hours.*lose 1 hour', s)
    if m:
        g = int(m.group(1))
        return ('%d days' % (60 // g), 'lose_days', dict(g=g, days=60 // g))
    if 'How many days are there in a leap year' in s:
        return ('366', 'days_year', dict(n=366))
    m = re.search(r'How many leap years are there from (\d+) to (\d+)', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        n = sum(1 for y in range(a, b + 1) if leap(y))
        return (str(n), 'leap_count', dict(a=a, b=b, n=n))
    if re.search(r'is (a leap year|NOT a leap year)', s) or 'century year is a leap year' in s \
            or 'years has 366 days' in s:
        cands = [int(o['en']) for o in opts]
        neg = 'NOT' in s
        if 'century' in s:
            good = [y for y in cands if y % 100 == 0 and leap(y)]
        else:
            good = [y for y in cands if (not leap(y)) if neg] if neg else [y for y in cands if leap(y)]
        return (str(good[0]), 'leap_pick', dict(neg=neg, good=good, cands=cands))
    if 'odd days are there in an ordinary year' in s:
        return ('1', 'odd_year_plain', dict(n=365, od=1))
    if 'odd days are there in a leap year' in s:
        return ('2', 'odd_year_leap', dict(n=366, od=2))
    m = re.search(r'How many odd days are there in (\d+) years', s)
    if m:
        n = int(m.group(1))
        if n == 100:
            od = 5
        elif n == 200:
            od = 3
        elif n == 300:
            od = 1
        elif n == 400:
            od = 0
        else:
            od = (n + n // 4) % 7
        return (str(od), 'odd_years', dict(n=n, od=od))
    m = re.search(r'On what day of the week did (\d+) (\w+) (\d{4}) fall', s)
    if m:
        d, mon, y = int(m.group(1)), MONTHS.index(m.group(2)) + 1, int(m.group(3))
        dt = datetime.date(y, mon, d)
        return (weekday_of(dt), 'date_day',
                dict(y=y, mon=mon, d=d, day=weekday_of(dt), od=odd_days(dt), gap=(dt - ANCHOR).days))
    m = re.search(r'If today is (\w+), what day (will it be after|was it) (\d+) days( ago)?', s)
    if m:
        start, dirn, n = m.group(1), m.group(2), int(m.group(3))
        idx = DAYS.index(start)
        step = n % 7
        res = DAYS[(idx + step) % 7] if 'after' in dirn else DAYS[(idx - step) % 7]
        return (res, 'shift', dict(start=start, n=n, step=step, res=res, back='ago' in s))
    m = re.search(r'The calendar of the year (\d{4}) will repeat in which year', s)
    if m:
        y = int(m.group(1))
        r = next(z for z in range(y + 1, y + 60) if same_calendar(y, z))
        return (str(r), 'repeat', dict(y=y, r=r, leap=leap(y)))
    if 'leap year\'s calendar generally repeats' in s:
        return ('28', 'leap_repeat', dict(n=28))
    if 'first and the last day of the year are' in s:
        return ('different', 'first_last', dict(n=366, od=2))
    m = re.search(r'If (\d+) (\w+) (\d{4}) is a (\w+), what day is (\d+) (\w+) (\d{4})', s)
    if m:
        d1, m1, y1, wd = int(m.group(1)), MONTHS.index(m.group(2)) + 1, int(m.group(3)), m.group(4)
        d2, m2, y2 = int(m.group(5)), MONTHS.index(m.group(6)) + 1, int(m.group(7))
        gap = (datetime.date(y2, m2, d2) - datetime.date(y1, m1, d1)).days
        res = DAYS[(DAYS.index(wd) + gap) % 7]
        return (res, 'two_dates', dict(gap=gap, step=gap % 7, res=res, wd=wd, y1=y1, y2=y2,
                                       d1=d1, m1=m1, d2=d2, m2=m2))
    m = re.search(r'first day of an ordinary year is a (\w+), what day is the first day of the next year', s)
    if m:
        wd = m.group(1)
        res = DAYS[(DAYS.index(wd) + 365) % 7]
        return (res, 'generic_last', dict(wd=wd, res=res, gap=365))
    m = re.search(r'first day of a non-leap year is a (\w+), what is its last day', s)
    if m:
        wd = m.group(1)
        res = DAYS[(DAYS.index(wd) + 364) % 7]
        return (res, 'generic_last', dict(wd=wd, res=res, gap=364))
    m = re.search(r'1st of a month is a (\w+) and the month has (\d+) days, what day is the (\d+)', s)
    if m:
        wd, n, target = m.group(1), int(m.group(2)), int(m.group(3))
        gap = target - 1
        res = DAYS[(DAYS.index(wd) + gap) % 7]
        return (res, 'month_day', dict(wd=wd, n=n, target=target, gap=gap, step=gap % 7, res=res))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[1]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
