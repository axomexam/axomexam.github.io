"""Batch 1076: clock and calendar answers, computed rather than trusted."""
import calendar
import datetime
import re

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def norm(s):
    return re.sub(r'\s+', ' ', str(s)).strip().lower().replace('°', ' deg')


def angle(h, m):
    a = abs(30 * h + 0.5 * m - 6 * m) % 360
    return min(a, 360 - a)


def fmt_num(x):
    return str(int(x)) if abs(x - round(x)) < 1e-9 else ('%g' % x)


def fmt_angle(x):
    return fmt_num(x) + '°'


def parse_time(s):
    m = re.search(r'(\d{1,2}):(\d{2})', s)
    return (int(m.group(1)), int(m.group(2))) if m else None


def weekday_of(y, m, d):
    return DAYS[datetime.date(y, m, d).weekday()]


def odd_days(years):
    leaps = years // 4 - years // 100 + years // 400
    return (years * 365 + leaps) % 7


def is_leap(y):
    return calendar.isleap(y)


def next_same_calendar(y):
    base = (weekday_of(y, 1, 1), is_leap(y))
    for k in range(1, 60):
        if (weekday_of(y + k, 1, 1), is_leap(y + k)) == base:
            return y + k
    return None


def solve(q):
    """Return (family, expected text, the options that carry it, extra numbers for the explanation)."""
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    low = s.lower()
    if re.search(r'A clock shows (\d{1,2}):(\d{2})', s):
        t = re.search(r'A clock shows (\d{1,2}):(\d{2})', s)
        h, m = int(t.group(1)), int(t.group(2))
        want = fmt_angle(angle(h % 12, m))
        return 'angle', want, match(opts, want), {'h': h, 'm': m}
    if 'angle between' in low or 'angle between hour and minute hands is' in low:
        t = re.search(r'at (\d{1,2}):(\d{2})', s)
        if t:
            h, m = int(t.group(1)), int(t.group(2))
        else:
            h = int(re.search(r'at (\d{1,2}) o\'clock', s).group(1))
            m = 0
        want = fmt_angle(angle(h % 12, m))
        return 'angle', want, match(opts, want), {'h': h, 'm': m}
    if 'will the hands of a clock be together' in low:
        h = int(re.search(r'between (\d+) and', s).group(1))
        num = 60 * h
        mm, frac = divmod(num, 11)
        want = '%d:%02d %d/11' % (h, mm, frac)
        return 'together', want, match(opts, want), {'h': h, 'mm': mm, 'frac': frac}
    if 'coincide' in low or 'straight line' in low or 'right angle' in low:
        if 'right angle' in low:
            want = '44' if 'day' in low else '22'
        elif 'straight' in low:
            want = '22' if 'day' in low else '11'
        else:
            want = '22' if 'day' in low else '11'
        if '12 hours' in low:
            want = '11'
        return 'count', want, match(opts, want), {}
    if 'mirror image' in low:
        h, m = parse_time(s)
        total = (12 * 60 - (h % 12) * 60 - m) % (12 * 60)
        want = '%d:%02d' % (total // 60 or 12, total % 60)
        return 'mirror', want, match(opts, want), {'h': h, 'm': m, 'total': total}
    if 'gains' in low and 'every hour' in low and 'what will it show' in low:
        g = int(re.search(r'gains (\d+) minutes', s).group(1))
        end = re.search(r'at (\d{1,2}) ([ap])\.m\.', s)
        hours = int(end.group(1)) if end.group(2) == 'p' else int(end.group(1)) + 12
        total = hours * 60 + g * hours
        want = '%d:%02d p.m.' % (total // 60, total % 60)
        return 'show', want, match(opts, want), {'g': g, 'hours': hours, 'total': total}
    if 'loses' in low and 'every hour' in low and 'what will it show' in low:
        g = int(re.search(r'loses (\d+) minutes', s).group(1))
        end = re.search(r'at (\d{1,2}) ([ap])\.m\.', s)
        hours = int(end.group(1)) if end.group(2) == 'p' else int(end.group(1)) + 12
        total = hours * 60 - g * hours
        want = '%d:%02d p.m.' % (total // 60, total % 60)
        return 'show', want, match(opts, want), {'g': g, 'hours': hours, 'total': total}
    if 'gains' in low and 'in a day' in low:
        g = int(re.search(r'gains (\d+) seconds', s).group(1))
        secs = 24 * g
        want = '%d minute%s' % (secs // 60, '' if secs == 60 else 's')
        return 'gain_day', want, match(opts, want), {'g': g, 'secs': secs}
    if 'loses' in low and 'in how many days' in low:
        l = int(re.search(r'loses (\d+) minutes in 24 hours', s).group(1))
        want = '%d days' % (60 // l)
        return 'lose_days', want, match(opts, want), {'l': l}
    if 'leap year' in low and 'following' in low:
        ys = [int(o) for o in opts]
        leap = [y for y in ys if is_leap(y)]
        want = str(leap[0]) if 'not a leap year' not in low else str([y for y in ys if y not in leap][0])
        return 'leap_pick', want, match(opts, want), {'years': ys}
    if 'days are there in a leap year' in low and 'odd' not in low:
        return 'days_leap', '366', match(opts, '366'), {}
    if 'century year is a leap year' in low:
        ys = [int(o) for o in opts]
        want = str([y for y in ys if is_leap(y)][0])
        return 'leap_pick', want, match(opts, want), {'years': ys}
    if 'how many leap years' in low:
        a, b = re.search(r'from (\d{4}) to (\d{4})', s).groups()
        n = sum(1 for y in range(int(a), int(b) + 1) if is_leap(y))
        return 'leap_count', str(n), match(opts, str(n)), {'a': int(a), 'b': int(b), 'n': n}
    if 'has 366 days' in low:
        ys = [int(o) for o in opts]
        want = str([y for y in ys if is_leap(y)][0])
        return 'leap_pick', want, match(opts, want), {'years': ys}
    if 'odd days' in low:
        if 'ordinary year' in low:
            want = '1'
        elif 'leap year' in low:
            want = '2'
        else:
            n = int(re.search(r'in (\d+) years', s).group(1))
            want = str(odd_days(n))
        return 'odd_days', want, match(opts, want), {'want': want}
    if re.search(r'On what day of the week did (\d+) (\w+) (\d{4}) fall', s):
        d, mon, y = re.search(r'(\d+) (\w+) (\d{4})', s).groups()
        mnum = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
                'october', 'november', 'december'].index(mon.lower()) + 1
        want = weekday_of(int(y), mnum, int(d))
        return 'date_day', want, match(opts, want), {'d': int(d), 'm': mnum, 'y': int(y)}
    if 'day after tomorrow' in low:
        day = re.search(r'today is (\w+)', low).group(1).capitalize()
        want = DAYS[(DAYS.index(day) + 2) % 7]
        return 'offset', want, match(opts, want), {'day': day, 'n': 2, 'step': 2}
    if low.startswith('if today is'):
        day = re.search(r'if today is (\w+)', low).group(1).capitalize()
        m = re.search(r'after (\d+) days', low) or re.search(r'(\d+) days ago', low)
        n = int(m.group(1))
        step = n % 7 if 'after' in low else -(n % 7)
        want = DAYS[(DAYS.index(day) + step) % 7]
        return 'offset', want, match(opts, want), {'day': day, 'n': n, 'step': step}
    if 'calendar of the year' in low:
        y = int(re.search(r'year (\d{4})', s).group(1))
        want = str(next_same_calendar(y))
        return 'repeat', want, match(opts, want), {'y': y, 'want_year': next_same_calendar(y)}
    if "leap year's calendar generally repeats" in low:
        return 'repeat28', '28', match(opts, '28'), {}
    if 'first and the last day of the year' in low:
        return 'firstlast', 'different', match(opts, 'different'), {}
    if re.search(r'If (\d+) (\w+) (\d{4}) is a (\w+), what day is', s):
        d, mon, y, day = re.search(r'If (\d+) (\w+) (\d{4}) is a (\w+)', s).groups()
        target = re.search(r'what day is (\d+) (\w+) (\d{4})', s)
        mnum = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
                'october', 'november', 'december'].index(mon.lower()) + 1
        t = datetime.date(int(target.group(3)),
                          ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
                           'october', 'november', 'december'].index(target.group(2).lower()) + 1, int(target.group(1)))
        gap = (t - datetime.date(int(y), mnum, int(d))).days
        want = DAYS[(DAYS.index(day.capitalize()) + gap) % 7]
        return 'given_day', want, match(opts, want), {'gap': gap, 'day': day}
    if 'first day of a non-leap year' in low:
        day = re.search(r'is a (\w+)', s).group(1).capitalize()
        return 'given_day', day, match(opts, day), {'gap': 364, 'day': day}
    if re.search(r'the 1st of a month is a (\w+)', s):
        day = re.search(r'the 1st of a month is a (\w+)', s).group(1).capitalize()
        n = int(re.search(r'month has (\d+) days', s).group(1))
        want = DAYS[(DAYS.index(day) + (n - 1)) % 7]
        return 'given_day', want, match(opts, want), {'gap': n - 1, 'day': day}
    if 'day after tomorrow' in low:
        day = re.search(r'today is (\w+)', low).group(1).capitalize()
        want = DAYS[(DAYS.index(day) + 2) % 7]
        return 'offset', want, match(opts, want), {'day': day, 'n': 2, 'step': 2}
    return None, None, None, {}


def match(opts, want):
    return [j for j, o in enumerate(opts) if norm(o) == norm(want)]
