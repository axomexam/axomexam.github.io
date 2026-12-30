#!/usr/bin/env python3
"""Clock and calendar: recompute every row."""
import datetime
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/clock-calendar/question-001.json'
qs = json.load(open(P, encoding='utf8'))
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
DAYS_AS = ['সোমবাৰ', 'মঙ্গলবাৰ', 'বুধবাৰ', 'বৃহস্পতিবাৰ', 'শুক্ৰবাৰ', 'শনিবাৰ', 'দেওবাৰ']


def angle(h, m):
    a = abs(30 * h + 0.5 * m - 6 * m) % 360
    return min(a, 360 - a)


def show(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def numkey(s):
    m = re.match(r'^(-?[0-9.]+)', s.strip())
    return float(m.group(1)) if m else None


def weekday_of(d, m, y):
    return datetime.date(y, m, d).weekday()


def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


ROWS = {}
for i, q in enumerate(qs):
    s = q['q']['en']
    if (m := re.search(r'clock (?:shows|at) (\d{1,2}):(\d{2})', s)):
        h, mi = int(m.group(1)), int(m.group(2))
        ROWS[i] = ('angle', angle(h, mi), (h, mi))
    elif (m := re.search(r'day after tomorrow', s)):
        ROWS[i] = ('tomorrow', DAYS[(DAYS.index(re.search(r'today is (\w+)', s).group(1)) + 2) % 7], None)
    elif (m := re.search(r'today is (\w+), what day will it be after (\d+) days', s)):
        ROWS[i] = ('after', DAYS[(DAYS.index(m.group(1)) + int(m.group(2))) % 7], int(m.group(2)))
    elif (m := re.search(r'today is (\w+), what day was it (\d+) days ago', s)):
        ROWS[i] = ('ago', DAYS[(DAYS.index(m.group(1)) - int(m.group(2))) % 7], int(m.group(2)))
    elif (m := re.search(r'What day of the week was (\d{1,2})-(\d{1,2})-(\d{4})', s)):
        d, mo, y = map(int, m.groups())
        ROWS[i] = ('date', DAYS[weekday_of(d, mo, y)], (d, mo, y))
    elif (m := re.search(r'Is (\d{4}) a leap year', s)):
        ROWS[i] = ('leap', 'Yes' if leap(int(m.group(1))) else 'No', int(m.group(1)))
    elif (m := re.search(r'odd days are there in (\d+) years', s)):
        n = int(m.group(1))
        ROWS[i] = ('odd', {100: 5, 200: 3, 300: 1, 400: 0}[n], n)
    elif 'coincide in 12 hours' in s:
        ROWS[i] = ('count', 11, 'coincide12')
    elif 'coincide in a day' in s:
        ROWS[i] = ('count', 22, 'coincide24')
    elif 'right angle in 12 hours' in s:
        ROWS[i] = ('count', 22, 'right12')
    elif 'straight line in 12 hours' in s:
        ROWS[i] = ('count', 11, 'straight12')
    elif (m := re.search(r'between (\d) and (\d) o\'clock will the hands .* coincide', s)):
        h = int(m.group(1))
        ROWS[i] = ('coincide_at', h, h)
    else:
        raise SystemExit(f'unparsed {i}: {s}')

if __name__ == '__main__':
    bad = []
    for i, q in enumerate(qs):
        kind, val, extra = ROWS[i]
        key = q['options'][q['correct']]['en']
        if kind == 'angle':
            got = numkey(key)
            ok = got is not None and abs(got - val) < 0.05
        elif kind == 'coincide_at':
            h = val
            mm = 60 * h / 11
            whole = int(mm)
            frac = mm - whole
            exp = f'{h}:{whole:02d}' if frac < 1e-9 else f'{h}:{whole:02d} {round(frac * 11)}/11'
            ok = key.replace(' ', '') == exp.replace(' ', '')
            val = exp
        elif kind == 'count':
            ok = numkey(key) == val
        elif kind == 'odd':
            ok = numkey(key) == val
        else:
            ok = key == val
        if not ok:
            bad.append((i, val, key))
    print('rows', len(ROWS), 'wrong', len(bad), bad[:8])
