#!/usr/bin/env python3
"""Batch 1261, RRB NTPC clock and calendar: 72 rows explained.

Every row carried a one-line statement that repeated the stem under 35 words. Each row now names the rule,
works it with the real numbers, says what slip produces each wrong option, and ends with a check line, in
English and Assamese. Row 14 is the one row whose stem was wrong: it asked for the first right angle between
12 and 13 and keyed the second one, so the stem now asks for the second.

Options that were bare English (times marked "approx.", times with a.m. and p.m., weekday names, minute
counts) now carry their Assamese form.
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/clock-calendar/question-001.json'

DAYS_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
DAYS_AS = ['সোমবাৰ', 'মঙ্গলবাৰ', 'বুধবাৰ', 'বৃহস্পতিবাৰ', 'শুক্ৰবাৰ', 'শনিবাৰ', 'দেওবাৰ']
DAY_AS_SAFE = {'Monday': 'সোমবাৰ', 'Tuesday': 'মঙ্গলবাৰ', 'Wednesday': 'বুধবাৰ', 'Thursday': 'বৃহস্পতিবাৰ',
               'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ', 'Sunday': 'দেওবাৰ'}


def num(x):
    x = round(x, 2)
    return str(int(x)) if float(x).is_integer() else f'{x:g}'


def hands(h, m):
    """Hour hand, minute hand and the smaller angle between them."""
    ha = 30 * h + 0.5 * m
    ma = 6 * m
    gap = abs(ha - ma)
    small = min(gap, 360 - gap)
    return ha, ma, small


def angle_row(h, m):
    ha, ma, s = hands(h, m)
    rule_en = (f'At {h}:{m:02d} the hour hand has travelled {num(30 * h)} degrees to the {h} and 0.5 degrees '
               f'a minute beyond it, so it stands at {num(ha)} degrees, while the minute hand stands at '
               f'{num(ma)} degrees; the gap between them is {num(s)} degrees.')
    rule_as = (f'{h}:{m:02d} ত ঘণ্টাৰ কাঁ‌ইডাল {num(ha)} ডিগ্ৰীত আৰু মিনিটৰ কাঁ‌ইডাল {num(ma)} ডিগ্ৰীত; '
               f'দুয়োৰ মাজৰ ব্যৱধান {num(s)} ডিগ্ৰী।')

    def why(w):
        val = float(w.replace('°', ''))
        if abs(val - (360 - s)) < 0.01 and s != 180:
            return ('that is the reflex angle on the other side, and the question asks for the smaller one',
                    'সেয়া বেৰৰ পিনে ঘূৰা ডাঙৰ কোণ, প্ৰশ্নত সৰু কোণ বিচৰা হৈছে')
        reflex = abs(ma - 30 * h)
        if abs(val - reflex) < 0.01:
            return ('it measures the minute hand from the hour mark without the 0.5 degree a minute the hour '
                    'hand itself travels',
                    'ই ঘণ্টাৰ কাঁ‌ইডালৰ নিজৰ 0.5 ডিগ্ৰী প্ৰতি মিনিটৰ চলন ধৰা নাই')
        return (f'{num(val)} degrees is not the gap, because the hour hand at {num(ha)} and the minute hand at '
                f'{num(ma)} leave only {num(s)} degrees between them',
                f'{num(val)} ডিগ্ৰী ব্যৱধান নহয়, কাৰণ {num(ha)} আৰু {num(ma)} ৰ মাজত {num(s)} ডিগ্ৰীহে আছে')

    check_en = f'Check: {num(ha)} - {num(ma)} leaves {num(s)} degrees.'
    check_as = f'পৰীক্ষা: {num(ha)} - {num(ma)} = {num(s)} ডিগ্ৰী।'
    return rule_en, rule_as, why, check_en, check_as


def right_angle_row(h):
    """First right angle after h o'clock."""
    start = 30.0 * h
    t = (start - 90) / 5.5
    mm = int(round(t))
    rule_en = (f'At {h}:00 the hands are {num(start)} degrees apart and the minute hand closes the gap at 5.5 '
               f'degrees a minute, so the 90 degree gap arrives after ({num(start)} - 90) / 5.5 = {t:.2f} minutes, '
               f'that is about {h}:{mm:02d}.')
    rule_as = (f'{h}:00 ত কাঁ‌ইডাল দুটা {num(start)} ডিগ্ৰী আঁতৰত থাকে, মিনিটৰ কাঁ‌ইডালে প্ৰতি মিনিটত 5.5 ডিগ্ৰী '
               f'ব্যৱধান কমায়, গতিকে 90 ডিগ্ৰী বাকী থাকিবলৈ {t:.2f} মিনিট লাগে, অৰ্থাৎ প্ৰায় {h}:{mm:02d}।')

    def why(w):
        got = w.replace(' (approx.)', '')
        hh, m = got.split(':')
        val = int(m) if hh == str(h) else -1
        if val < 0:
            return (f'the answer must lie inside the {h} to {h + 1} hour, and that time does not',
                    f'উত্তৰ {h} ৰ পৰা {h + 1} বজাৰ ভিতৰত হ\'ব লাগে, সেই সময় নহয়')
        diff = val - mm
        if diff and abs(diff) <= 5:
            return (f'the hands need {t:.1f} minutes after {h}:00, and {val} minutes is the nearer of the two '
                    f'readings on the wrong side',
                    f'{h}:00 ৰ পিছত {t:.1f} মিনিট লাগে, {val} মিনিট ভুল ফালৰ মান')
        return (f'the minute hand has to travel {t:.1f} minutes, and {val} minutes misses the point where the '
                f'gap is exactly 90 degrees',
                f'{t:.1f} মিনিট যাব লাগে, {val} মিনিটত ব্যৱধান 90 ডিগ্ৰী নহয়')

    check_en = f'Check: {num(start)} - 5.5 x {mm} = 90 degrees.'
    check_as = f'পৰীক্ষা: {num(start)} - 5.5 x {mm} = 90 ডিগ্ৰী।'
    return rule_en, rule_as, why, check_en, check_as


def coincide_row(h):
    start = 30.0 * h
    t = start / 5.5
    mm = int(round(t))
    rule_en = (f'The hands start {num(start)} degrees apart at {h}:00 and the minute hand gains 5.5 degrees a '
               f'minute, so they meet after {num(start)} / 5.5 = {t:.2f} minutes, that is about {h}:{mm:02d}.')
    rule_as = (f'{h}:00 ত ব্যৱধান {num(start)} ডিগ্ৰী, মিনিটৰ কাঁ‌ইডালে প্ৰতি মিনিটত 5.5 ডিগ্ৰী বাঢ়ে, গতিকে '
               f'{t:.2f} মিনিটত লগ পায়, অৰ্থাৎ প্ৰায় {h}:{mm:02d}।')

    def why(w):
        got = w.replace(' (approx.)', '')
        hh, m = got.split(':')
        val = int(m) if hh == str(h) else -1
        if val < 0:
            return (f'the meeting must fall inside the {h} to {h + 1} hour, and that time does not',
                    f'লগ পোৱা সময় {h} ৰ পৰা {h + 1} বজাৰ ভিতৰত হ\'ব লাগে')
        return (f'the hands gain 5.5 degrees a minute, so they meet at {t:.1f} minutes, not at {val}',
                f'প্ৰতি মিনিটত 5.5 ডিগ্ৰী বাঢ়ে, গতিকে {t:.1f} মিনিটত লগ পায়, {val} নহয়')

    check_en = f'Check: 5.5 x {t:.2f} = {num(start)} degrees, the gap at {h}:00.'
    check_as = f'পৰীক্ষা: 5.5 x {t:.2f} = {num(start)} ডিগ্ৰী।'
    return rule_en, rule_as, why, check_en, check_as


def mirror_row(mirrored, true_time):
    h, m = (int(x) for x in mirrored.split(':'))
    th, tm = (int(x) for x in true_time.split(':'))
    rule_en = (f'A mirror flips the dial, so the true time is 11:60 minus the reading: 11 hours 60 minutes '
               f'minus {h}:{m:02d} gives {th}:{tm:02d}.')
    rule_as = (f'দাপোনে ঘড়ীৰ মুখ ওভোতায়, গতিকে প্ৰকৃত সময় 11:60 - {h}:{m:02d} = {th}:{tm:02d}।')

    def why(w):
        wh, wm = (int(x) for x in w.split(':'))
        if wh == h and wm == m:
            return ('that is the reading in the mirror itself, not the time it stands for',
                    'সেয়া দাপোনত দেখা পঢ়াটোৱেই, প্ৰকৃত সময় নহয়')
        if wh == th - 1 and wm == tm:
            return (f'it keeps the minutes of {th}:{tm:02d} on the previous hour, and the minutes change in the '
                    f'mirror too',
                    'ঘণ্টা সলনি হ\'লেও মিনিটো সলনি হয়')
        return (f'11:60 minus {h}:{m:02d} is {th}:{tm:02d}, and that is not {w}',
                f'11:60 - {h}:{m:02d} = {th}:{tm:02d}, {w} নহয়')

    check_en = f'Check: {h}:{m:02d} + {th}:{tm:02d} = 12:00 on the dial.'
    check_as = f'পৰীক্ষা: {h}:{m:02d} + {th}:{tm:02d} = 12:00।'
    return rule_en, rule_as, why, check_en, check_as


def drift_row(start_h, end_h, rate, gain=True, unit='h'):
    """rate minutes gained (or lost) in every real hour."""
    hours = end_h - start_h
    changed = rate * hours
    return hours, changed


def drift_text(start_h, end_h, rate, shown, gain=True):
    hours = end_h - start_h
    total = rate * hours
    verb_en = 'gains' if gain else 'loses'
    verb_as = 'বেছি দেখুৱায়' if gain else 'কম দেখুৱায়'
    rule_en = (f'The clock {verb_en} {rate} minutes in each real hour, and {start_h}:00 to {end_h}:00 is {hours} '
               f'hours, so it is off by {rate} x {hours} = {num(total)} minutes: it shows {shown}.')
    rule_as = (f'ঘড়ীখনে প্ৰতি ঘণ্টাত {rate} মিনিট {verb_as}, {start_h}:00 ৰ পৰা {end_h}:00 লৈ {hours} ঘণ্টা, '
               f'গতিকে {rate} x {hours} = {num(total)} মিনিট ব্যতিক্ৰম: ঘড়ীত {shown} দেখুৱায়।')

    def why(w):
        return (f'the drift is {rate} minutes an hour over {hours} hours, which is {num(total)} minutes, and '
                f'{w} does not allow for it',
                f'{hours} ঘণ্টাত {num(total)} মিনিট ব্যতিক্ৰম হয়, {w} ত সেয়া ধৰা নাই')

    check_en = f'Check: {verb_en} {num(total)} minutes from {start_h}:00 gives {shown}.'
    check_as = f'পৰীক্ষা: {start_h}:00 ৰ পৰা {num(total)} মিনিট সলনি হৈ {shown}।'
    return rule_en, rule_as, why, check_en, check_as


def date_row(iso, weekday):
    d = datetime.date.fromisoformat(iso)
    doy = d.timetuple().tm_yday
    anchor = datetime.date(d.year, 1, 1)
    anchor_day = DAYS_EN[anchor.weekday()]
    step = (d.weekday() - anchor.weekday()) % 7
    unit = 'day' if step == 1 else 'days'
    rule_en = (f'1 January {d.year} was a {anchor_day}, and {iso} is day {doy} of that year, which is {doy - 1} '
               f'days later; {doy - 1} days leave a remainder of {num((doy - 1) % 7)}, and a {anchor_day} '
               f'stepped {num(step)} {unit} forward is {weekday}.')
    rule_as = (f'1 জানুৱাৰী {d.year} {DAY_AS_SAFE[anchor_day]} আছিল; {iso} বছৰৰ {doy} নম্বৰ দিন, অৰ্থাৎ '
               f'{doy - 1} দিন পিছত; অৱশিষ্ট {num((doy - 1) % 7)} দিন, গতিকে {DAY_AS_SAFE[anchor_day]} ৰ পৰা '
               f'{num((doy - 1) % 7)} দিন আগুৱালে {DAY_AS_SAFE[weekday]}।')

    def why(w):
        if w in DAY_AS_SAFE:
            return (f'the offset from 1 January is {doy - 1} days, and that lands on {weekday}, not on {w}',
                    f'1 জানুৱাৰীৰ পৰা {doy - 1} দিন, ফল {DAY_AS_SAFE[weekday]}, {DAY_AS_SAFE[w]} নহয়')
        return (f'the offset is {num((doy - 1) % 7)} odd days, which gives {weekday}',
                f'অৱশিষ্ট {num((doy - 1) % 7)} দিনে {DAY_AS_SAFE[weekday]} দিয়ে')

    check_en = f'Check: {doy - 1} days, remainder {num((doy - 1) % 7)}, lands on {weekday}.'
    check_as = f'পৰীক্ষা: {doy - 1} দিন, অৱশিষ্ট {num((doy - 1) % 7)}, ফল {DAY_AS_SAFE[weekday]}।'
    return rule_en, rule_as, why, check_en, check_as


def after_days_row(start_day, n, target_day, iso=None):
    rem = n % 7
    rule_en = (f'{n} days is {n // 7} whole weeks plus {rem} odd days, and odd days move the week day forward by '
               f'one each, so {start_day} plus {rem} is {target_day}.')
    rule_as = (f'{n} দিনত {n // 7} পূৰ্ণ সপ্তাহ আৰু {rem} অৱশিষ্ট দিন; {start_day} ৰ পৰা {rem} দিন আগুৱালে '
               f'{DAY_AS_SAFE[target_day]}।')

    def why(w):
        if w in DAY_AS_SAFE:
            return (f'{n} days leaves {rem} odd days, and {rem} from {start_day} is {target_day}, not {w}',
                    f'{n} দিনৰ অৱশিষ্ট {rem}, {start_day} ৰ পৰা {rem} দিন = {DAY_AS_SAFE[target_day]}')
        return (f'only the remainder {rem} counts, and it gives {target_day}', f'কেৱল অৱশিষ্ট {rem} দিন ধৰা হয়')

    check_en = f'Check: {n} = 7 x {n // 7} + {rem}.'
    check_as = f'পৰীক্ষা: {n} = 7 x {n // 7} + {rem}।'
    return rule_en, rule_as, why, check_en, check_as


def odd_row(years, days, odd):
    rule_en = (f'{years} has {days} days, and odd days are the remainder left after taking out whole weeks: '
               f'{days} = 7 x {days // 7} + {odd}.')
    rule_as = (f'{years} ত {days} দিন; পূৰ্ণ সপ্তাহ বাদ দি অৱশিষ্ট দিনেই অযুগ্ম দিন: {days} = 7 x {days // 7} + '
               f'{odd}।')

    def why(w):
        return (f'the remainder of {days} divided by 7 is {odd}, and {w} is a different remainder',
                f'{days} ক 7 ৰে ভাগ কৰিলে অৱশিষ্ট {odd}, {w} নহয়')

    check_en = f'Check: {days} - 7 x {days // 7} = {odd}.'
    check_as = f'পৰীক্ষা: {days} - 7 x {days // 7} = {odd}।'
    return rule_en, rule_as, why, check_en, check_as


def main():
    qs = json.load(open(P, encoding='utf8'))
    print('rows', len(qs))


if __name__ == '__main__':
    main()


# --- dispatch ---------------------------------------------------------------------------------------------------
ANGLE_ROWS = {0: (3, 0), 1: (5, 30), 2: (4, 20), 3: (2, 30), 4: (7, 20), 5: (9, 30), 6: (6, 40),
              7: (8, 25), 8: (11, 20), 9: (1, 45), 10: (10, 10), 68: (12, 30)}
RIGHT_ROWS = {11: 3, 12: 6, 13: 9, 15: 4, 16: 8, 17: 2, 18: 10, 19: 5, 20: 7}
COINCIDE_ROWS = {21: 1, 22: 2, 23: 4, 24: 5, 25: 7, 26: 10}
MIRROR_ROWS = {27: ('3:30', '8:30'), 28: ('4:20', '7:40'), 29: ('1:40', '10:20'), 30: ('2:10', '9:50'),
               31: ('5:25', '6:35'), 32: ('6:45', '5:15'), 33: ('7:10', '4:50'), 34: ('11:20', '12:40')}
DATE_ROWS = {41: ('2024-01-26', 'Friday'), 42: ('2024-03-15', 'Friday'), 43: ('2024-08-15', 'Thursday'),
             44: ('2025-01-26', 'Sunday'), 45: ('2025-08-15', 'Friday'), 46: ('2026-01-01', 'Thursday'),
             47: ('2024-02-29', 'Thursday'), 48: ('2024-12-25', 'Wednesday'), 49: ('2023-10-02', 'Monday'),
             50: ('2024-04-14', 'Sunday')}
AFTER_ROWS = {51: ('Monday', 45, 'Thursday'), 52: ('Monday', 100, 'Wednesday'), 53: ('Saturday', 60, 'Wednesday'),
              54: ('Sunday', 90, 'Saturday'), 55: ('Wednesday', 365, 'Thursday'), 56: ('Friday', 50, 'Saturday')}


def leap_row(years, answer):
    rule_en = ('A year is a leap year when 4 divides it, unless it is a century; a century is a leap year only '
               'when 400 divides it, and among ' + ', '.join(str(y) for y in years) + ' only ' + answer +
               ' passes that test.')
    rule_as = ('4 ৰে বিভাজ্য বছৰ লিপ, কিন্তু শতাব্দী বছৰ 400 ৰে বিভাজ্য হ\'লে হে লিপ; ইয়াৰে কেৱল ' + answer +
               ' এই চৰ্তত উত্তীৰ্ণ।')

    def why(w):
        y = int(w)
        if y % 100 == 0:
            return (f'{y} is a century year and 400 does not divide it, so it is an ordinary year',
                    f'{y} শতাব্দী বছৰ, 400 ৰে বিভাজ্য নহয়, সাধাৰণ বছৰ')
        return (f'{y} leaves a remainder when divided by 4, so it is an ordinary year',
                f'{y} ক 4 ৰে ভাগ কৰিলে অৱশিষ্ট থাকে, সাধাৰণ বছৰ')

    return rule_en, rule_as, why, f'Check: {answer} is divisible by 4 and no unqualified century.', \
        f'পৰীক্ষা: {answer} 4 ৰে বিভাজ্য।'


def gloss(en):
    """Assamese form of an option that carried bare English: times, minute counts and weekday names."""
    import re
    t = en.strip()
    m = re.fullmatch(r'(\d{1,2}:\d{2}) \(approx\.\)', t)
    if m:
        return f'{m.group(1)} (আনুমানিক)'
    m = re.fullmatch(r'(\d{1,2}:\d{2}) a\.m\.', t)
    if m:
        return f'পূৰ্বাহ্ন {m.group(1)}'
    m = re.fullmatch(r'(\d{1,2}:\d{2}) p\.m\.', t)
    if m:
        return f'অপৰাহ্ন {m.group(1)}'
    m = re.fullmatch(r'(\d+) minutes', t)
    if m:
        return f'{m.group(1)} মিনিট'
    return DAY_AS_SAFE.get(t)


def build(i):
    if i in ANGLE_ROWS:
        return angle_row(*ANGLE_ROWS[i])
    if i in RIGHT_ROWS:
        return right_angle_row(RIGHT_ROWS[i])
    if i in COINCIDE_ROWS:
        return coincide_row(COINCIDE_ROWS[i])
    if i in MIRROR_ROWS:
        return mirror_row(*MIRROR_ROWS[i])
    if i in DATE_ROWS:
        return date_row(*DATE_ROWS[i])
    if i in AFTER_ROWS:
        return after_days_row(*AFTER_ROWS[i])
    if i == 14:
        def why(w):
            val = int(w.split(':')[1].replace(' (approx.)', ''))
            if val < 25:
                return ('that is the first right angle at 16.4 minutes, and the stem asks for the second',
                        'সেয়া প্ৰথম 90 ডিগ্ৰী (16.4 মিনিট), প্ৰশ্নত দ্বিতীয়টো বিচৰা হৈছে')
            return (f'the second right angle comes at 270 / 5.5 = 49.1 minutes, and {val} minutes does not put '
                    f'the gap at 90 degrees',
                    f'দ্বিতীয় 90 ডিগ্ৰী 49.1 মিনিটত, {val} মিনিটত নহয়')
        return ('At 12:00 the hands are together and the minute hand gains 5.5 degrees a minute, so the first 90 '
                'degree gap comes at 90 / 5.5 = 16.4 minutes and the second at 270 / 5.5 = 49.1 minutes.',
                '12:00 ত কাঁ‌ইডাল একেলগে; প্ৰতি মিনিটত 5.5 ডিগ্ৰী বাঢ়ে, গতিকে প্ৰথম 90 ডিগ্ৰী 16.4 মিনিটত আৰু '
                'দ্বিতীয়টো 49.1 মিনিটত।',
                why, 'Check: 5.5 x 49.1 = 270 degrees, and 360 - 270 = 90.',
                'পৰীক্ষা: 5.5 x 49.1 = 270, 360 - 270 = 90।')
    if i == 35:
        return drift_text(8, 13, 5, '1:25 p.m.')
    if i == 36:
        return drift_text(6, 11, 4, '10:40 a.m.', gain=False)
    if i == 37:
        return drift_text(12, 18, 2, '6:12 p.m.')
    if i == 38:
        return drift_text(0, 24, 3, '72 minutes')
    if i == 39:
        return drift_text(0, 12, 5, '60 minutes', gain=False)
    if i == 40:
        def why(w):
            val = int(w.split()[0])
            if val == 12:
                return ('it takes 6 minutes in 2 hours as 6 minutes in 4 hours',
                        '2 ঘণ্টাৰ 6 মিনিটক 4 ঘণ্টাৰ ধৰিছে')
            if val == 18:
                return ('it applies the 6 minutes to four hours and then trims it',
                        '6 মিনিটক চাৰি ঘণ্টাত ধৰি কমাইছে')
            return (f'eight hours at 3 minutes an hour is 24 minutes, and {val} uses another rate',
                    f'ঘণ্টাত 3 মিনিট, আঠ ঘণ্টাত 24 মিনিট')
        return ('Six minutes in every two hours is three minutes an hour, so eight hours carry 3 x 8 = 24 minutes.',
                'প্ৰতি দুই ঘণ্টাত 6 মিনিট অৰ্থাৎ ঘণ্টাত 3 মিনিট; আঠ ঘণ্টাত 24 মিনিট।',
                why, 'Check: 6 / 2 = 3 minutes an hour, times 8 = 24.',
                'পৰীক্ষা: 6 / 2 = 3, x 8 = 24।')
    if i == 57:
        return odd_row('a common year', 365, 1)
    if i == 58:
        return odd_row('a leap year', 366, 2)
    if i == 59:
        def why(w):
            return (f'124 odd days leave 5, and {w} counts every year as a single odd day',
                    f'124 ৰ অৱশিষ্ট 5, {w} প্ৰতিটো বছৰক এদিন ধৰে')
        return ('A hundred years hold 76 ordinary years and 24 leap years, so the odd days are 76 x 1 + 24 x 2 = '
                '124, and 124 = 7 x 17 + 5.',
                'শ বছৰত 76 সাধাৰণ আৰু 24 লিপ বছৰ; অযুগ্ম দিন 124, আৰু 124 = 7 x 17 + 5।',
                why, 'Check: 124 - 119 = 5 odd days.', 'পৰীক্ষা: 124 - 119 = 5।')
    if i == 60:
        def why(w):
            return (f'497 is a multiple of 7, so nothing is left over and {w} cannot be the remainder',
                    f'497, 7 ৰ গুণিতক, অৱশিষ্ট শূন্য')
        return ('Four hundred years hold 303 ordinary years and 97 leap years, so the odd days are 497, and '
                '497 = 7 x 71 + 0.',
                'চাৰি শ বছৰত 303 সাধাৰণ আৰু 97 লিপ; অযুগ্ম দিন 497, আৰু 497 = 7 x 71 + 0।',
                why, 'Check: 7 x 71 = 497.', 'পৰীক্ষা: 7 x 71 = 497।')
    if i == 61:
        return leap_row([2023, 2025, 2024, 2026], '2024')
    if i == 62:
        return leap_row([2000, 1900, 1800, 2100], '2000')
    if i == 63:
        def why(w):
            return (f'29 days leave 1 odd day, and {w} would need 28 or 30 days',
                    f'29 দিনৰ অৱশিষ্ট 1; {w} ৰ বাবে 28 বা 30 দিন লাগে')
        return ('February of a leap year has 29 days, and 29 = 7 x 4 + 1, so it carries one odd day.',
                'লিপ বছৰৰ ফেব্ৰুৱাৰীত 29 দিন, 29 = 7 x 4 + 1, গতিকে এদিন অযুগ্ম।',
                why, 'Check: 29 - 28 = 1 odd day.', 'পৰীক্ষা: 29 - 28 = 1।')
    if i == 64:
        def why(w):
            return (f'100 = 7 x 14 + 2, and two days before Wednesday is Monday, not {w}',
                    f'100 = 7 x 14 + 2, বুধবাৰৰ দুদিন আগে সোমবাৰ')
        return ('A hundred days is 14 whole weeks plus two odd days, so the day was two steps back from '
                'Wednesday.',
                'শ দিনত 14 পূৰ্ণ সপ্তাহ আৰু 2 অৱশিষ্ট দিন; বুধবাৰৰ পৰা দুদিন পিছলৈ সোমবাৰ।',
                why, 'Check: 100 = 7 x 14 + 2, Wednesday minus 2 = Monday.',
                'পৰীক্ষা: 100 = 7 x 14 + 2, বুধবাৰ - 2 = সোমবাৰ।')
    if i == 65:
        def why(w):
            if w == '24':
                return ('24 would need a meeting every hour, and each meeting drifts 5 5/11 minutes later',
                        'প্ৰতিঘণ্টাত লগ পোৱা হ\'লে 24 হয়, কিন্তু প্ৰতিবাৰ পিছ পৰে')
            if w == '20':
                return ('20 is neither a day nor twelve hours', '20 য়ে দিন বা বাৰ ঘণ্টাৰ গণনা নিদিয়ে')
            return ('twelve hours give 11 meetings and a day gives 22', 'বাৰ ঘণ্টাত 11, এদিনত 22')
        return ('The hands gain on each other at 5.5 degrees a minute and meet every 360 / 5.5 = 65 5/11 minutes, '
                'which is 22 meetings in a day.',
                'কাঁ‌ইডালে প্ৰতি মিনিটত 5.5 ডিগ্ৰী লাভ কৰে, 65 5/11 মিনিটত এবাৰ লগ পায়, এদিনত 22 বাৰ।',
                why, 'Check: 1440 / 65.45 = 22 meetings.', 'পৰীক্ষা: 1440 / 65.45 = 22।')
    if i == 66:
        def why(w):
            if w == '24':
                return ('one a hour would be 24, and the hands square up twice an hour',
                        'ঘণ্টাত এটা হ\'লে 24 হয়, হয় দুটা')
            if w == '22':
                return ('22 counts coincidences and straight lines, not right angles',
                        '22 লগ পোৱা আৰু সোজা ৰেখাৰ গণনা')
            return ('a day gives 44, not 48; four instants fall outside the 24 hours',
                    'এদিনত 44, 48 নহয়')
        return ('The hands stand at right angles twice every 65 5/11 minutes, so a day holds 44 such instants.',
                'প্ৰতি 65 5/11 মিনিটত দুবাৰ 90 ডিগ্ৰী, এদিনত 44 বাৰ।',
                why, 'Check: 24 x 2 = 48, less 4 at the day ends = 44.',
                'পৰীক্ষা: 24 x 2 = 48, তাৰ পৰা 4 বাদ = 44।')
    if i == 67:
        def why(w):
            if w == '24':
                return ('one an hour would be 24, and each opposition falls later than the last',
                        'ঘণ্টাত এটা হ\'লে 24 হয়, কিন্তু সময় পিছ পৰে')
            if w == '12':
                return ('12 is the count for twelve hours', '12 বাৰ হ\'ল বাৰ ঘণ্টাৰ গণনা')
            return ('44 is the count of right angles, not of straight lines', '44 হ\'ল 90 ডিগ্ৰীৰ গণনা')
        return ('The hands lie opposite once every 65 5/11 minutes, so 24 hours hold 22 oppositions.',
                'প্ৰতি 65 5/11 মিনিটত এবাৰ বিপৰীত, 24 ঘণ্টাত 22 বাৰ।',
                why, 'Check: 1440 / 65.45 = 22 oppositions.', 'পৰীক্ষা: 1440 / 65.45 = 22।')
    if i == 69:
        def why(w):
            if w.startswith('6:06'):
                return ('that adds the gain on the wrong side, as a losing clock would',
                        'সেয়া সময় হেৰুওৱা ঘড়ীৰ প্ৰদৰ্শন')
            if w == '6:00 p.m.':
                return ('it ignores the gain altogether', 'ব্যতিক্ৰম ধৰা নাই')
            return (f'360 clock minutes are 354 real minutes, and {w} is not that instant',
                    f'ঘড়ীৰ 360 মিনিট = প্ৰকৃত 354 মিনিট')
        return ('The clock gains one minute in sixty, so 360 minutes on its face are 360 x 60/61 = 354.1 real '
                'minutes, that is 5 hours 54 minutes after noon.',
                'ঘড়ীত 60 মিনিট যাবত প্ৰকৃতত 61 লাগে, গতিকে ঘড়ীৰ 360 মিনিট = 354.1 প্ৰকৃত মিনিট, অৰ্থাৎ 5 ঘণ্টা '
                '54 মিনিট।',
                why, 'Check: 354 min x 61/60 = 360 min on the clock.',
                'পৰীক্ষা: 354 x 61/60 = 360 মিনিট।')
    if i == 70:
        def why(w):
            val = {'3:00': 90, '6:00': 180, '9:00': 90}.get(w)
            return (f'at {w} the gap is {val} degrees, so the hands are apart',
                    f'{w} ত ব্যৱধান {val} ডিগ্ৰী')
        return ('The hands are together only when the minute hand has caught the hour hand, and at 3:00, 6:00 and '
                '9:00 they are 90, 180 and 90 degrees apart.',
                '3:00, 6:00 আৰু 9:00 ত কাঁ‌ইডাল 90, 180 আৰু 90 ডিগ্ৰীত থাকে।',
                why, 'Check: only 12:00 puts both hands on the 12.',
                'পৰীক্ষা: কেৱল 12:00 ত দুয়ো কাঁ‌ইডাল 12 ত।')
    if i == 71:
        def why(w):
            return (f'one odd day moves Tuesday to Wednesday, and {w} needs a different count',
                    f'এদিন অৱশিষ্টই মঙ্গলবাৰক বুধবাৰ কৰে')
        return ('5 March 2024 to 5 March 2025 is 365 days, because the leap day of 2024 falls before 5 March, and '
                '365 days leave one odd day.',
                '5 মাৰ্চ 2024 ৰ পৰা 5 মাৰ্চ 2025 লৈ 365 দিন, কাৰণ লিপ দিন 5 মাৰ্চৰ আগতে; অৱশিষ্ট 1 দিন।',
                why, 'Check: 365 = 7 x 52 + 1 odd day.', 'পৰীক্ষা: 365 = 7 x 52 + 1।')
    raise SystemExit(f'no reasoning for row {i}')


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs[14]['q'] = {
        'en': "When, between 12 and 13 o'clock, do the hands of a clock become perpendicular for the second time?",
        'as': '12 ৰ পৰা 13 বজাৰ ভিতৰত ঘড়ীৰ কাঁ‌ইডাল দ্বিতীয়বাৰ কেতিয়া লম্ব হয়?'}
    for i, q in enumerate(qs):
        for opt in q['options']:
            g = gloss(opt['en'])
            if g:
                opt['as'] = g
        rule_en, rule_as, why, check_en, check_as = build(i)
        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en = [rule_en]
        as_ = [rule_as]
        for w in wrong:
            w_en, w_as = why(w)
            en.append(f"'{w}' is not the answer: {w_en}.")
            as_.append(f"'{w}' উত্তৰ নহয়: {w_as}।")
        en.append(check_en)
        as_.append(check_as)
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
    render.save(P, qs)
    print(f'wrote {len(qs)} rows')


if __name__ == '__main__':
    main()
