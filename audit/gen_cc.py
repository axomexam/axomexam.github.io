#!/usr/bin/env python3
"""Explanations for the clock and calendar rows."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_cc as V

P = V.P
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
DAYS, DAYS_AS = V.DAYS, V.DAYS_AS
DAS = dict(zip(DAYS, DAYS_AS))


def numkey(s):
    m = re.match(r'^(-?[0-9.]+)', s.strip())
    return float(m.group(1)) if m else None


def show(x):
    return V.show(x)


def angle_cands(h, m, th):
    """The mistakes that produce the usual wrong values."""
    return {
        abs(30 * h - 6 * m): ('reading only the printed hour and minute marks, so the hour hand is left at '
                              f'{30 * h}° and the minute hand at {6 * m}°', 'কেৱল ঘণ্টা আৰু মিনিটৰ চিহ্ন পঢ়ি'),
        360 - th: ('the reflex angle on the other side, not the smaller angle', 'সৰু কোণটো নহৈ আনফালৰ প্ৰতিৱৰ্তী কোণ'),
        30 * h: ('the hour hand alone, with no minutes counted', 'কেৱল ঘণ্টাৰ কাঁ‌টা'),
        6 * m: ('the minute hand alone, with the hour hand ignored', 'কেৱল মিনিটৰ কাঁ‌টা'),
        30 * h + 0.5 * m: ('the hour hand position only', 'কেৱল ঘণ্টাৰ কাঁ‌টাৰ অৱস্থান'),
    }


OUT = {}
for i, q in enumerate(qs):
    kind, val, extra = V.ROWS[i]
    key = q['options'][q['correct']]['en']
    wrongs = [(j, q['options'][j]['en']) for j in range(4) if j != q['correct']]
    if kind == 'angle':
        h, m = extra
        hh, mm = 30 * h + 0.5 * m, 6 * m
        th = V.angle(h, m)
        en = (f'At {h}:{m:02d} the hour hand stands at 30 × {h} + 0.5 × {m} = {show(hh)}° from 12 and the minute hand '
              f'at 6 × {m} = {show(mm)}°, so the gap is {show(abs(hh - mm))}°; the angle asked for is the smaller of '
              f'that and its complement, which is {show(th)}°. ')
        as_ = (f'{h}:{m:02d} বজাত ঘণ্টাৰ কাঁ‌টা 12 ৰ পৰা 30 × {h} + 0.5 × {m} = {show(hh)}° ত আৰু মিনিটৰ কাঁ‌টা '
               f'6 × {m} = {show(mm)}° ত থাকে, গতিকে ব্যৱধান {show(abs(hh - mm))}°; সোধা কোণটো ইয়াৰ আৰু ইয়াৰ '
               f'পৰিপূৰকৰ সৰুটো, অৰ্থাৎ {show(th)}°। ')
        cands = angle_cands(h, m, th)
        hit, miss = [], []
        for j, o in wrongs:
            k = numkey(o)
            what = next(((a, b) for v, (a, b) in cands.items() if k is not None and abs(v - k) < 0.05), None)
            (hit if what else miss).append((j, o, what))
        if hit:
            en += 'The wrong values come from these mistakes: ' + '; '.join(
                f'option {L[j]}, {o}, is {w[0]}' for j, o, w in hit) + '. '
            as_ += 'ভুল মানবোৰ এই ভুলৰ পৰা আহে: ' + '; '.join(
                f'বিকল্প {L[j]} ({o}) — {w[1]}' for j, o, w in hit) + '। '
        if miss:
            en += ('The remaining options — ' + ', '.join(f'{L[j]} ({o})' for j, o, _ in miss) +
                   ' — are not any gap between the two hands at this time. ')
            as_ += 'বাকী বিকল্প — ' + ', '.join(f'{L[j]} ({o})' for j, o, _ in miss) + ' — দুয়োটা কাঁ‌টাৰ কোনো পঢ়াৰ লগত নিমিলে। '
        en += 'Check: the hour hand moves 0.5° a minute and the minute hand 6°, so the smaller gap is what the clock shows.'
        as_ += 'পৰীক্ষা: ঘণ্টাৰ কাঁ‌টাে মিনিটত 0.5° আৰু মিনিটৰ কাঁ‌টাে 6° আগবাঢ়ে, গতিকে সৰু ব্যৱধানটোৱেই ঘড়ীয়ে দেখুওৱা কোণ।'
    elif kind == 'tomorrow':
        t = re.search(r'today is (\w+)', q['q']['en']).group(1)
        en = (f'Tomorrow is one day after {t}, which is {DAYS[(DAYS.index(t) + 1) % 7]}, and the day after tomorrow is '
              f'one more day, so it is {val}. The week repeats every seven days, so two steps forward from {t} lands '
              f'two places along the list Monday to Sunday. ')
        as_ = (f'কাইলৈ {t} ৰ এদিন পিছৰ দিন, অৰ্থাৎ {DAS[DAYS[(DAYS.index(t) + 1) % 7]]}, আৰু পৰহিলৈ আৰু এদিন পিছৰ, '
               f'গতিকে {DAS[val]}। সপ্তাহ প্ৰতি সাত দিনে পুনৰ ঘূৰে, গতিকে {t} ৰ পৰা দুখোজ আগবাঢ়িলে দুটা ঘৰ আগবাঢ়ি যায়। ')
        others = [o for j, o in wrongs]
        en += ('The other choices are other weekdays: ' + ', '.join(
            f'option {L[j]} ({o}) is {DAYS[(DAYS.index(t) + (DAYS.index(o) - DAYS.index(t)) % 7) % 7]}'
            for j, o in wrongs) + ', none of them two days from today. ')
        as_ += 'আন বাছনিবোৰ আন দিন: ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + ', আজিৰ পৰা দুদিন পিছৰ নহয়। '
        en += f'Check: {t} plus one day plus one day is {val}.'
        as_ += f'পৰীক্ষা: {t} ৰ লগত এদিন আৰু এদিন যোগ কৰিলে {DAS[val]} পোৱা যায়।'
    elif kind in ('after', 'ago'):
        t = re.search(r'today is (\w+)', q['q']['en']).group(1)
        n = extra
        step = n % 7
        sign = '+' if kind == 'after' else '−'
        idx = (DAYS.index(t) + (step if kind == 'after' else -step)) % 7
        weeks = (n - step) // 7
        en = (f'{n} days is {weeks} whole weeks plus {step} odd days, and whole weeks change nothing, so only the '
              f'{step} odd days move the weekday. {t} {sign} {step} gives {val}, which is the answer. ')
        as_ = (f'{n} দিন = {weeks} সম্পূৰ্ণ সপ্তাহ আৰু {step} অতিৰিক্ত দিন; সম্পূৰ্ণ সপ্তাহে দিন সলনি নকৰে, গতিকে '
               f'কেৱল {step} দিনে বাৰ সলায়। {t} {sign} {step} = {DAS[val]}। ')
        cands = {}
        for d in DAYS:
            cands[d] = d
        en += ('The other options are other weekdays — ' + ', '.join(
            f'option {L[j]} ({o})' for j, o in wrongs) + ' — and each of them would need a different number of odd days. ')
        as_ += 'আন বাছনিবোৰ আন বাৰ: ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + '। '
        en += f'Check: {n} divided by 7 leaves {step}, and {t} moved by {step} lands on {val}.'
        as_ += f'পৰীক্ষা: {n} ক 7 ৰে হৰণ কৰিলে {step} বাকী থাকে, আৰু {t} ক {step} ঘৰ লৰালে {DAS[val]} পোৱা যায়।'
    elif kind == 'date':
        d, mo, y = extra
        jan1 = V.weekday_of(1, 1, y)
        doy = (V.datetime.date(y, mo, d) - V.datetime.date(y, 1, 1)).days
        en = (f'1 January {y} was a {DAYS[jan1]}, and {d}-{mo}-{y} is day {doy + 1} of the year, so it is {doy} days '
              f'after 1 January. {doy} days is {doy // 7} weeks and {doy % 7} odd days, so moving {doy % 7} places '
              f'from {DAYS[jan1]} gives {val}. ')
        as_ = (f'{y} চনৰ 1 জানুৱাৰী আছিল {DAS[DAYS[jan1]]}, আৰু {d}-{mo}-{y} বছৰৰ {doy + 1} নম্বৰ দিন, অৰ্থাৎ '
               f'1 জানুৱাৰীৰ পৰা {doy} দিন পিছত। {doy} দিন = {doy // 7} সপ্তাহ আৰু {doy % 7} অতিৰিক্ত দিন, গতিকে '
               f'{DAYS[jan1]} ৰ পৰা {doy % 7} ঘৰ লৰালে {DAS[val]} পোৱা যায়। ')
        en += ('The other options are other weekdays — ' + ', '.join(f'option {L[j]} ({o})' for j, o in wrongs)
               + ' — and none of them is the day this count reaches. ')
        as_ += 'আন বাছনিবোৰ আন বাৰ: ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + '। '
        en += f'Check: {doy} odd-day steps from {DAYS[jan1]} settle on {val}.'
        as_ += f'পৰীক্ষা: {DAYS[jan1]} ৰ পৰা {doy} দিনৰ হিচাপত {DAS[val]} পোৱা যায়।'
    elif kind == 'leap':
        y = extra
        if y % 400 == 0:
            why = 'divisible by 400, which settles it at once'
        elif y % 100 == 0:
            why = f'divisible by 100 but not by 400 ({y} ÷ 400 leaves {y % 400}), so the century rule rules it out'
        elif y % 4 == 0:
            why = 'divisible by 4 and not a century year, so the ordinary rule makes it one'
        else:
            why = f'not divisible by 4 ({y} ÷ 4 leaves {y % 4})'
        en = (f'A year is a leap year when it is divisible by 4, but a century year counts only when it is divisible '
              f'by 400. {y} is {why}. That makes it {"a leap year" if val == "Yes" else "not a leap year"}, '
              f'so the answer is {"yes" if val == "Yes" else "no"}. ')
        as_ = (f'বছৰ অধিবৰ্ষ হয় যদি 4 ৰে হৰণ যায়, কিন্তু শতিকা বছৰ কেৱল 400 ৰে হৰণ গলেহে অধিবৰ্ষ হয়। {y} '
               f'{"4 ৰে হৰণ যায়" if y % 4 == 0 else "4 ৰে হৰণ নাযায়"}, গতিকে ই {"অধিবৰ্ষ" if val == "Yes" else "অধিবৰ্ষ নহয়"}। ')
        en += ('The other choices — ' + ', '.join(f'option {L[j]} ({o})' for j, o in wrongs)
               + ' — are not answers to a divisibility test, which settles the year either way. ')
        as_ += 'আন বাছনি — ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + ' — হৰণযোগ্যতাৰ প্ৰশ্নৰ উত্তৰ নহয়। '
        en += (f'Check: {y} ÷ 4 leaves {y % 4}, ÷ 100 leaves {y % 100}, ÷ 400 leaves {y % 400}, and those three '
               f'remainders settle the year.')
        as_ += (f'পৰীক্ষা: {y} ÷ 4 ৰ ভাগশেষ {y % 4}, ÷ 100 ৰ {y % 100}, ÷ 400 ৰ {y % 400}; এই তিনিটা ভাগশেষেই '
                f'বছৰটো নিৰ্ণয় কৰে।')
    elif kind == 'odd':
        n = extra
        leaps = n // 4 - n // 100 + n // 400
        total = leaps * 2 + (n - leaps)
        en = (f'In {n} years there are {leaps} leap years and {n - leaps} ordinary years. A leap year leaves 2 odd days '
              f'and an ordinary year 1, so the total is {leaps} × 2 + {n - leaps} × 1 = {total}, and {total} divided by '
              f'7 leaves {val}. ')
        as_ = (f'{n} বছৰত {leaps} অধিবৰ্ষ আৰু {n - leaps} সাধাৰণ বছৰ আছে। অধিবৰ্ষই 2 অতিৰিক্ত দিন আৰু সাধাৰণ বছৰে 1 '
               f'দিয়ে, গতিকে মুঠ = {leaps} × 2 + {n - leaps} × 1 = {total}, আৰু {total} ক 7 ৰে হৰণ কৰিলে {val} বাকী থাকে। ')
        en += ('The other options — ' + ', '.join(f'option {L[j]} ({o})' for j, o in wrongs)
               + ' — are not the remainder of that total. ')
        as_ += 'আন বাছনি — ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + ' — সেই মুঠৰ ভাগশেষ নহয়। '
        en += f'Check: {total} odd days in {n} years reduce to {val}.'
        as_ += f'পৰীক্ষা: {n} বছৰৰ {total} অতিৰিক্ত দিন 7 ৰে ভাগ দিলে {val} থাকে।'
    elif kind == 'count':
        which = extra
        if which == 'coincide12':
            en = ('The minute hand gains 5.5° a minute on the hour hand, and in twelve hours it laps it 11 times, not '
                  '12, because the last meeting falls exactly at the end of the twelfth hour and is counted once. ')
            as_ = ('মিনিটৰ কাঁ‌টাে ঘণ্টাৰ কাঁ‌টাত মিনিটত 5.5° আগবাঢ়ে, আৰু বাৰ ঘণ্টাত 11 বাৰ পিছ পেলায়, 12 বাৰ নহয়, '
                   'কাৰণ শেষৰ মিলন বাৰ ঘণ্টাৰ শেষত পৰে আৰু এবাৰহে গণনা হয়। ')
        elif which == 'coincide24':
            en = ('The hands meet 11 times in twelve hours, and a day holds two such halves, so the count is 11 × 2 = 22. ')
            as_ = ('বাৰ ঘণ্টাত কাঁ‌টাদুটা 11 বাৰ মিলে, আৰু এদিনত এনে দুটা অংশ থাকে, গতিকে 11 × 2 = 22। ')
        elif which == 'right12':
            en = ('The hands are at a right angle twice in each hour except the two hours when a meeting and an '
                  'opposite fall on the same hour, which leaves 22 in twelve hours. ')
            as_ = ('প্ৰতি ঘণ্টাত কাঁ‌টাদুটা দুবাৰ সমকোণত থাকে, মাত্ৰ দুটা ঘণ্টাত মিলন আৰু বিপৰীত একে ঘণ্টাতে পৰে, গতিকে '
                   'বাৰ ঘণ্টাত 22। ')
        else:
            en = ('The hands lie in a straight line when they are opposite each other, which happens 11 times in '
                  'twelve hours, once in each hour except the hour of the meeting. ')
            as_ = ('কাঁ‌টাদুটা পোন ৰেখাত থাকে যেতিয়া ইটোৱে সিটোৰ বিপৰীতে থাকে, যি বাৰ ঘণ্টাত 11 বাৰ ঘটে। ')
        en += ('The other options — ' + ', '.join(f'option {L[j]} ({o})' for j, o in wrongs)
               + ' — count the wrong number of laps. ')
        as_ += 'আন বাছনি — ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + ' — ভুল সংখ্যক পাক গণনা কৰে। '
        en += f'Check: twelve hours of lapping gives {val}.'
        as_ += f'পৰীক্ষা: বাৰ ঘণ্টাৰ পাক গণনাত {val} পোৱা যায়।'
    else:  # coincide_at
        h = val
        mm = 60 * h / 11
        whole = int(mm)
        frac11 = round((mm - whole) * 11)
        en = (f'Between {h} and {h + 1} the hands start {30 * h}° apart, and the minute hand closes the gap at 5.5° a '
              f'minute, so they meet after {30 * h} ÷ 5.5 = {whole} and {frac11}/11 minutes, that is {h}:{whole:02d} '
              f'and {frac11}/11 of a minute past. ')
        as_ = (f'{h} আৰু {h + 1} ৰ মাজত আৰম্ভণিতে কাঁ‌টাদুটা {30 * h}° আঁতৰত থাকে, আৰু মিনিটৰ কাঁ‌টাে মিনিটত 5.5° ৰে '
               f'ব্যৱধান কমায়, গতিকে {30 * h} ÷ 5.5 = {whole} আৰু {frac11}/11 মিনিটৰ পিছত মিলে, অৰ্থাৎ {h}:{whole:02d} '
               f'আৰু {frac11}/11 মিনিটত। ')
        en += ('The other options — ' + ', '.join(f'option {L[j]} ({o})' for j, o in wrongs)
               + ' — round the same division to a whole minute and drop the fraction. ')
        as_ += 'আন বাছনি — ' + ', '.join(f'{L[j]} ({o})' for j, o in wrongs) + ' — একেই হৰণক পূৰ্ণ মিনিটলৈ ঘূৰাই ভগ্নাংশ পেলাই দিয়ে। '
        en += f'Check: {h}:{whole:02d} {frac11}/11 puts both hands on the same mark.'
        as_ += f'পৰীক্ষা: {h}:{whole:02d} {frac11}/11 ত দুয়োটা কাঁ‌টা একেই চিহ্নত থাকে।'
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-cc-1370.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), len({v[1] for v in OUT.values()}))
for i in (0, 6, 2, 45, 53, 61, 28, 77):
    print(i, '|', OUT[str(i)][0][:330])
