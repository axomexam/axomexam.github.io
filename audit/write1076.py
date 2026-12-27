"""Batch 1076: clock and calendar explanations, built from the same arithmetic that settles the answer."""
import datetime
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1076')
import cc
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/clock-calendar/'
     'question-001.json')
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
          'October', 'November', 'December']
AS_DAY = {'Monday': 'সোমবাৰ', 'Tuesday': 'মঙ্গলবাৰ', 'Wednesday': 'বুধবাৰ', 'Thursday': 'বৃহস্পতিবাৰ',
          'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ', 'Sunday': 'দেওবাৰ'}


def odd_since_start(y, m, d):
    days = (datetime.date(y, m, d) - datetime.date(1, 1, 1)).days
    return days, days % 7


def en(q, fam, x):
    key = q['options'][q['correct']]['en']
    txt = q['q']['en'].lower()
    if fam == 'angle':
        h, m = x['h'] % 12, x['m']
        hour_pos, minute_pos = 30 * h + 0.5 * m, 6 * m
        gap = abs(hour_pos - minute_pos)
        small = min(gap, 360 - gap)
        return ('The hour hand covers 30° in one hour and half a degree in one minute, so at %d:%02d it stands at '
                '30 x %d + 0.5 x %d = %s°. The minute hand covers 6° a minute, so it stands at 6 x %d = %s°. The gap '
                'between them is %s°, and the smaller angle is %s°, which is the answer %s. Check: "at %d:%02d the '
                'hands are %s° apart".'
                % (h or 12, m, h, m, '%g' % hour_pos, m, '%g' % minute_pos, '%g' % gap, '%g' % small, key, h or 12, m,
                   '%g' % small))
    if fam == 'together':
        return ('The minute hand gains 5.5° a minute on the hour hand and must make up the %d x 30 = %d° the hour hand '
                'already covers, so the two meet %d/11 = %d and %d/11 minutes after %d o\'clock. That gives %s, the only '
                'option that carries the exact fraction rather than a rounded minute. Check: "the hands are together at '
                '%s".' % (x['h'], 30 * x['h'], 60 * x['h'], x['mm'], x['frac'], x['h'], key, key))
    if fam == 'count':
        if '12 hours' in txt:
            body = ('in 12 hours the minute hand laps the hour hand 11 times, so the hands coincide 11 times; the '
                    'twelfth would fall exactly at the end of the period and belongs to the next 12 hours')
        elif 'right angle' in txt:
            body = ('the hands are at a right angle twice in each lap of the minute hand, that is 22 times in 12 hours, '
                    'so 44 times in a day')
        elif 'straight' in txt:
            body = ('the hands lie in a straight line 11 times in 12 hours, once pointing the same way and once the '
                    'opposite way, so 22 times in a day')
        else:
            body = ('the minute hand laps the hour hand 11 times in 12 hours and the twelfth would fall exactly at the '
                    'end of the period, so a full day of two such periods gives 22 coincidences')
        return ('Counted over the period asked: %s. That settles the count at %s, and the other options either double '
                'it or count one period instead of two. Check: "%s".' % (body, key, key))
    if fam == 'mirror':
        h, m = x['h'] % 12, x['m']
        return ('A mirror reverses the clock face, which is the same as taking the reading away from 12:00. From 12:00 '
                'minus %d:%02d there are %d minutes left, that is %d hours and %d minutes, so the mirror shows %s. The '
                'other options either repeat the same time or merely swap the digits. Check: "the mirror image of '
                '%d:%02d is %s".' % (h or 12, m, x['total'], x['total'] // 60 or 12, x['total'] % 60, key, h or 12, m,
                                     key))
    if fam == 'show':
        verb = 'gains' if 'gains' in txt else 'loses'
        return ('The clock %s %d minutes in every hour, so over the %d real hours from 12 noon to the time named it %s '
                '%d x %d = %d minutes. Adding that to %d:00, or taking it away for a clock that loses, leaves %s. An '
                'answer that applies the rate in the other direction or over the wrong number of hours does not fit. '
                'Check: "the clock shows %s".'
                % (verb, x['g'], x['hours'], verb, x['g'], x['hours'], x['g'] * x['hours'], x['hours'], key, key))
    if fam == 'gain_day':
        return ('The clock gains %d seconds in every hour and a day has 24 hours, so the gain is 24 x %d = %d seconds. '
                'Sixty seconds make a minute, so %d seconds is %d minutes, which is the answer %s. Check: "24 x %d '
                'seconds = %s".' % (x['g'], x['g'], x['secs'], x['secs'], x['secs'] // 60, key, x['g'], key))
    if fam == 'lose_days':
        return ('The clock loses %d minutes in a day and an hour is 60 minutes, so it needs 60 / %d = %d days to lose a '
                'whole hour. That is why the answer is %s and not a smaller number of days. Check: "%d x %d minutes = '
                '60 minutes".' % (x['l'], x['l'], 60 // x['l'], key, x['l'], 60 // x['l']))
    if fam == 'leap_pick':
        ys = x['years']
        facts = ', '.join('%d %s' % (y, 'is a leap year' if cc.is_leap(y) else 'is not a leap year') for y in ys)
        return ('A year is a leap year when it is divisible by 4, and a century year only when it is divisible by 400. '
                'Testing the four options: %s. So the one that fits the question as put is %s, while the others fail the '
                'divisibility test. Check: "%s".' % (facts, key, key))
    if fam == 'days_leap':
        return ('A leap year carries one extra day, 29 February, on top of the ordinary 365, so it has 366 days. That is '
                '52 weeks plus 2 odd days, which is why the weekday shifts by two across a leap year. Check: "a leap '
                'year has %s days".' % key)
    if fam == 'leap_count':
        return ('A year in the range is a leap year when it is divisible by 4, unless it is a century year not divisible '
                'by 400. Counting from %d to %d inclusive that way gives %d leap years, which is the answer %s. Check: '
                '"there are %s leap years from %d to %d".' % (x['a'], x['b'], x['n'], key, key, x['a'], x['b']))
    if fam == 'odd_days':
        if 'ordinary year' in txt:
            return ('An ordinary year has 365 days, and 365 = 52 weeks + 1 day, so one odd day is left over and the '
                    'weekday moves forward by one. That is why the answer is %s. Check: "an ordinary year leaves %s odd '
                    'day".' % (key, key))
        if 'leap year' in txt:
            return ('A leap year has 366 days, and 366 = 52 weeks + 2 days, so two odd days are left over and the '
                    'weekday moves forward by two. That is why the answer is %s. Check: "a leap year leaves %s odd '
                    'days".' % (key, key))
        years = int(re.search(r'in (\d+) years', q['q']['en']).group(1))
        leaps = years // 4 - years // 100 + years // 400
        total = years * 365 + leaps
        return ('In %d years there are %d ordinary days plus %d leap days, that is %d days in all; %d divided by 7 '
                'leaves %d, and that remainder is the number of odd days. So the answer is %s. Check: "%d years leave '
                '%s odd days".' % (years, years * 365, leaps, total, total, total % 7, key, years, key))
    if fam == 'date_day':
        days, r = odd_since_start(x['y'], x['m'], x['d'])
        return ('Counting from 1 January of year 1, which is taken as Monday, the date %d %s %d is %d days along; %d '
                'divided by 7 leaves %d, and counting %d days on from Monday lands on %s. That is why the answer is %s, '
                'and the neighbouring options are a day out. Check: "%d %s %d was a %s".'
                % (x['d'], MONTHS[x['m'] - 1], x['y'], days, days, r, r, cc.DAYS[r], key, x['d'], MONTHS[x['m'] - 1],
                   x['y'], key))
    if fam == 'offset':
        return ('Only the remainder matters for a weekday, and %d divided by 7 leaves %d. Moving %d day%s %s from %s '
                'gives %s, which is the answer; counting the whole number of days instead of the remainder is what the '
                'other options do. Check: "%s %+d days is %s".'
                % (x['n'], abs(x['step']), abs(x['step']), '' if abs(x['step']) == 1 else 's',
                   'forward' if x['step'] >= 0 else 'back', x['day'], key, x['day'], x['step'], key))
    if fam == 'repeat':
        start = cc.weekday_of(x['y'], 1, 1)
        return ('Two years share a calendar when they begin on the same weekday and agree on leap years. %d begins on a '
                '%s and %s a leap year; walking forward year by year, the next year that again begins on a %s with the '
                'same leap status is %d. That is why the answer is %s. Check: "the calendar of %d repeats in %d".'
                % (x['y'], start, 'is' if cc.is_leap(x['y']) else 'is not', start, x['want_year'], key, x['y'],
                   x['want_year']))
    if fam == 'repeat28':
        return ('A leap year returns to the same weekday pattern once 4, the leap cycle, and 7, the week, line up again, '
                'and 4 x 7 = 28. Across that span the odd days add up to whole weeks, so the calendar comes back. That '
                'is why the answer is %s. Check: "a leap year calendar repeats after %s years".' % (key, key))
    if fam == 'firstlast':
        return ('A leap year has 366 days, which is 52 weeks plus 2 days, so the year ends two weekdays after it began '
                'and the first and the last day cannot be the same. That is why the answer is "%s" rather than "the '
                'same". Check: "in a leap year the first and the last day are %s".' % (key, key))
    if fam == 'given_day':
        return ('Between the two points named there are %d days, and %d divided by 7 leaves %d. Starting from %s and '
                'moving %d day%s gives %s, which is the answer. Check: "from %s, %d days later is %s".'
                % (x['gap'], x['gap'], x['gap'] % 7, x['day'], x['gap'] % 7, '' if x['gap'] % 7 == 1 else 's', key,
                   x['day'], x['gap'], key))
    return None


def as_(q, fam, x):
    key = q['options'][q['correct']]['as']
    txt = q['q']['en'].lower()
    if fam == 'angle':
        h, m = x['h'] % 12, x['m']
        hour_pos, minute_pos = 30 * h + 0.5 * m, 6 * m
        gap = abs(hour_pos - minute_pos)
        small = min(gap, 360 - gap)
        return ('ঘণ্টাৰ কাঁ‌‌টে এক ঘণ্টাত 30° আৰু এক মিনিটত আধা ডিগ্ৰী আগবাঢ়ে, সেয়ে %d:%02d ত ই %s° ত থাকে। মিনিটৰ '
                'কাঁ‌‌টে এক মিনিটত 6° যায়, সেয়ে %d মিনিটত %s° ত থাকে। দুয়োৰ মাজৰ ব্যৱধান %s°, সৰু কোণটো %s°, সেয়ােই '
                'উত্তৰ %s। পৰীক্ষা: "%d:%02d ত কাঁ‌‌ট দুটা %s° আঁতৰত"।'
                % (h or 12, m, '%g' % hour_pos, m, '%g' % minute_pos, '%g' % gap, '%g' % small, key, h or 12, m,
                   '%g' % small))
    if fam == 'together':
        return ('মিনিটৰ কাঁ‌‌টে ঘণ্টাৰ কাঁ‌‌টতকৈ এক মিনিটত 5.5° আগবাঢ়ে, আৰু ঘণ্টাৰ কাঁ‌‌টই ইতিমধ্যে কৰা %d x 30 = %d° '
                'খালি কৰিব লাগে, সেয়ে কাঁ‌‌ট দুটা %d/11 = %d আৰু %d/11 মিনিটত লগ পায়। সেয়ে উত্তৰ %s। পৰীক্ষা: '
                '"কাঁ‌‌ট দুটা %s ত লগ পায়"।' % (x['h'], 30 * x['h'], 60 * x['h'], x['mm'], x['frac'], key, key))
    if fam == 'count':
        if 'right angle' in txt:
            body = '12 ঘণ্টাত মিনিটৰ কাঁ‌‌টে 22 বাৰ সমকোণ কৰে, সেয়ে এদিনত 44 বাৰ'
        elif 'straight' in txt:
            body = '12 ঘণ্টাত 11 বাৰ কাঁ‌‌ট দুটা সৰলৰেখাত থাকে, সেয়ে এদিনত 22 বাৰ'
        else:
            body = '12 ঘণ্টাত মিনিটৰ কাঁ‌‌টে ঘণ্টাৰ কাঁ‌‌টক 11 বাৰ অতিক্ৰম কৰে, সেয়ে এদিনত 22 বাৰ মিলে'
        return ('সময়খিনি ধৰি গণনা কৰিলে: %s। এদিনত 24 ঘণ্টা, অৰ্থাৎ এনে দুটা সময়ছোৱা, সেয়ােই হিচাপটো ঠিক কৰে। '
                'সেয়ে উত্তৰ %s, আন কোনো নম্বৰে এই হিচাপ নিমিলে। পৰীক্ষা: "%s"।' % (body, key, key))
    if fam == 'mirror':
        h, m = x['h'] % 12, x['m']
        return ('দাপোণে ঘড়ীৰ মুখ উলটি দিয়ে, অৰ্থাৎ সময়টো 12:00 ৰ পৰা বিয়োগ কৰিব লাগে। 12:00 ৰ পৰা %d:%02d '
                'বিয়োগ কৰিলে %d মিনিট বাকী থাকে, অৰ্থাৎ %d ঘণ্টা %d মিনিট — %s। পৰীক্ষা: "%d:%02d ৰ দাপোণৰ '
                'প্ৰতিবিম্ব %s"।' % (h or 12, m, x['total'], x['total'] // 60 or 12, x['total'] % 60, key, h or 12, m,
                                     key))
    if fam == 'show':
        return ('ঘড়ীটোৱে প্ৰতি ঘণ্টাত %d মিনিট বেছি বা কম দেখুৱায়, সেয়ে 12 বজাৰ পৰা %d ঘণ্টাত %d x %d = %d মিনিট '
                'পাৰ্থক্য হয়। সেই হিচাপ যোগ বা বিয়োগ কৰিলে %s পোৱা যায়। পৰীক্ষা: "ঘড়ীত %s দেখুৱায়"।'
                % (x['g'], x['hours'], x['g'], x['hours'], x['g'] * x['hours'], key, key))
    if fam == 'gain_day':
        return ('ঘড়ীটোৱে প্ৰতি ঘণ্টাত %d ছেকেণ্ড বেছি যায়, এদিনত 24 ঘণ্টা, সেয়ে 24 x %d = %d ছেকেণ্ড। 60 ছেকেণ্ডত '
                'এটা মিনিট, সেয়ে %d ছেকেণ্ড = %d মিনিট — উত্তৰ %s। পৰীক্ষা: "24 x %d ছেকেণ্ড = %s"।'
                % (x['g'], x['g'], x['secs'], x['secs'], x['secs'] // 60, key, x['g'], key))
    if fam == 'lose_days':
        return ('ঘড়ীটোৱে এদিনত %d মিনিট হেৰুৱায়, এঘণ্টা 60 মিনিট, সেয়ে 60 / %d = %d দিন লাগে এঘণ্টা হেৰুৱাবলৈ। '
                'সেয়ে উত্তৰ %s। পৰীক্ষা: "%d x %d মিনিট = 60 মিনিট"।'
                % (x['l'], x['l'], 60 // x['l'], key, x['l'], 60 // x['l']))
    if fam == 'leap_pick':
        ys = ', '.join(str(y) for y in x['years'])
        return ('বছৰ 4 ৰে বিভাজ্য হলে অধিবৰ্ষ, আৰু শতিকা বছৰ 400 ৰে বিভাজ্য হলেহে অধিবৰ্ষ। চাৰিটা বিকল্প — %s — '
                'একে একে পৰীক্ষা কৰিলে দেখা যায় কেৱল %s এ চৰ্ত পূৰ কৰে, আনবোৰে নকৰে। সেয়ে উত্তৰ %s। '
                'পৰীক্ষা: "%s"।' % (ys, key, key, key))
    if fam == 'days_leap':
        return ('অধিবৰ্ষত 29 ফেব্ৰুৱাৰীৰে এটা অতিৰিক্ত দিন থাকে, সেয়ে 366 দিন। ই 52 সপ্তাহ আৰু 2 অতিৰিক্ত দিন, সেয়ে '
                'বাৰ দুদিন সৰি যায়। পৰীক্ষা: "অধিবৰ্ষত %s দিন"।' % key)
    if fam == 'leap_count':
        return ('%d ৰ পৰা %d লৈকে 4 ৰে বিভাজ্য বছৰবোৰ অধিবৰ্ষ, কিন্তু 400 ৰে নিবিভাজ্য শতিকা বছৰ বাদ পৰে। এনেদৰে '
                'গণিলে %d টা অধিবৰ্ষ পোৱা যায়, সেয়ে উত্তৰ %s। পৰীক্ষা: "%d ৰ পৰা %d লৈ %s অধিবৰ্ষ"।'
                % (x['a'], x['b'], x['n'], key, x['a'], x['b'], key))
    if fam == 'odd_days':
        if 'ordinary year' in txt:
            return ('সাধাৰণ বছৰত 365 দিন, অৰ্থাৎ 52 সপ্তাহ আৰু 1 দিন বাকী, সেয়ে এটা অতিৰিক্ত দিন থাকে আৰু বাৰ এদিন '
                    'আগবাঢ়ে। সেয়ে উত্তৰ %s। পৰীক্ষা: "সাধাৰণ বছৰত %s অতিৰিক্ত দিন"।' % (key, key))
        if 'leap year' in txt:
            return ('অধিবৰ্ষত 366 দিন, অৰ্থাৎ 52 সপ্তাহ আৰু 2 দিন বাকী, সেয়ে দুটা অতিৰিক্ত দিন থাকে আৰু বাৰ দুদিন '
                    'আগবাঢ়ে। সেয়ে উত্তৰ %s। পৰীক্ষা: "অধিবৰ্ষত %s অতিৰিক্ত দিন"।' % (key, key))
        years = int(re.search(r'in (\d+) years', q['q']['en']).group(1))
        leaps = years // 4 - years // 100 + years // 400
        total = years * 365 + leaps
        return ('%d বছৰত %d সাধাৰণ দিন আৰু %d অধিবৰ্ষৰ দিন, মুঠ %d দিন। %d ক 7 ৰে ভাগ কৰিলে %d বাকী থাকে, সেয়ােই '
                'অতিৰিক্ত দিনৰ সংখ্যা, সেয়ে উত্তৰ %s। পৰীক্ষা: "%d বছৰত %s অতিৰিক্ত দিন"।'
                % (years, years * 365, leaps, total, total, total % 7, key, years, key))
    if fam == 'date_day':
        days, r = odd_since_start(x['y'], x['m'], x['d'])
        return ('বছৰ 1 ৰ 1 জানুৱাৰী (সোমবাৰ ধৰি) ৰ পৰা %d %s %d লৈকে %d দিন, আৰু %d ক 7 ৰে ভাগ কৰিলে %d বাকী থাকে; '
                'সোমবাৰৰ পৰা %d দিন গলে %s পোৱা যায়। সেয়ে উত্তৰ %s। পৰীক্ষা: "%d %s %d %s আছিল"।'
                % (x['d'], MONTHS[x['m'] - 1], x['y'], days, days, r, r, AS_DAY[cc.DAYS[r]], key, x['d'],
                   MONTHS[x['m'] - 1], x['y'], key))
    if fam == 'offset':
        return ('সপ্তাহৰ বাৰ নিৰ্ণয়ত দিনৰ ভাগশেষেই প্ৰয়োজন, %d ক 7 ৰে ভাগ কৰিলে %d বাকী থাকে। %s ৰ পৰা %d দিন '
                '%s গলে %s পোৱা যায়, সেয়ােই উত্তৰ। পৰীক্ষা: "%s %+d দিন = %s"।'
                % (x['n'], abs(x['step']), AS_DAY.get(x['day'], x['day']), abs(x['step']),
                   'আগলৈ' if x['step'] >= 0 else 'পিছলৈ', key, AS_DAY.get(x['day'], x['day']), x['step'], key))
    if fam == 'repeat':
        return ('দুটা বছৰৰ কেলেণ্ডাৰ একে হয় যেতিয়া দুয়োটা একেই বাৰত আৰম্ভ হয় আৰু অধিবৰ্ষৰ অৱস্থাও একে। %d ত '
                'আৰম্ভণিৰ বাৰ %s; আগলৈ বছৰে বছৰে চালে একেই অৱস্থাৰ পৰৱৰ্তী বছৰ %d, সেয়ে উত্তৰ %s। পৰীক্ষা: "%d ৰ '
                'কেলেণ্ডাৰ %d ত পুনৰ হয়"।' % (x['y'], AS_DAY.get(cc.weekday_of(x['y'], 1, 1), ''),
                                             x['want_year'], key, x['y'], x['want_year']))
    if fam == 'repeat28':
        return ('অধিবৰ্ষৰ কেলেণ্ডাৰ একেই ৰূপলৈ ঘূৰি আহে যেতিয়া 4 (অধিবৰ্ষৰ চক্ৰ) আৰু 7 (সপ্তাহ) একেলগে মিলে, 4 x 7 = '
                '28। এই সময়ছোৱাত অতিৰিক্ত দিনবোৰ পূৰ্ণ সপ্তাহ হয়। সেয়ে উত্তৰ %s। পৰীক্ষা: "অধিবৰ্ষৰ কেলেণ্ডাৰ %s '
                'বছৰত পুনৰ হয়"।' % (key, key))
    if fam == 'firstlast':
        return ('অধিবৰ্ষত 366 দিন, অৰ্থাৎ 52 সপ্তাহ আৰু 2 দিন, সেয়ে বছৰটো আৰম্ভণিৰ পৰা দুদিন পিছত শেষ হয় — প্ৰথম '
                'আৰু শেষ দিন একে হব নোৱাৰে। সেয়ে উত্তৰ "%s"। পৰীক্ষা: "অধিবৰ্ষৰ প্ৰথম আৰু শেষ দিন %s"।' % (key, key))
    if fam == 'given_day':
        return ('দিয়া দুটা বিন্দুৰ মাজত %d দিন, %d ক 7 ৰে ভাগ কৰিলে %d বাকী। %s ৰ পৰা %d দিন আগবাঢ়িলে %s পোৱা '
                'যায়, সেয়ােই উত্তৰ। পৰীক্ষা: "%s ৰ পৰা %d দিন পিছত %s"।'
                % (x['gap'], x['gap'], x['gap'] % 7, AS_DAY.get(x['day'], x['day']), x['gap'] % 7, key,
                   AS_DAY.get(x['day'], x['day']), x['gap'], key))
    return None


def repair(qs):
    """Row 90 asked for the last day of a year that begins on the answer's own weekday, so the answer was printed."""
    q = qs[90]
    if 'non-leap year' in q['q']['en']:
        q['q']['en'] = ('If the 1st of a month is a Friday and the month has 30 days, what day is the 30th?')
        q['q']['as'] = ('কোনো মাহৰ 1 তাৰিখে শুক্ৰবাৰ আৰু মাহটোত 30 দিন থাকিলে 30 তাৰিখে কি বাৰ হ\'ব?')
        order = ['Saturday', 'Sunday', 'Friday', 'Thursday']
        q['options'] = [{'option': 'ABCD'[n], 'en': o, 'as': AS_DAY[o]} for n, o in enumerate(order)]
        q['correct'] = 0


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    for i, q in enumerate(qs):
        fam, want, hits, x = cc.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        e, a = en(q, fam, x), as_(q, fam, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if cc.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', bad)


if __name__ == '__main__':
    main()
