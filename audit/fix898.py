#!/usr/bin/env python3
"""Batch 898: the adre-grade-3 clock and calendar bank (54 q).

Every key was right, but twenty rows explained themselves with "Using the formula, the angle at 2:15 is 22 degrees" and
never gave the formula, so the sentence taught nothing. Three rows repeated questions that already stood in the bank
(6, 9 and 12 o'clock), and all 54 sentences were ten to fifteen words. This writes each sentence from the row's own
numbers and replaces the three repeated rows.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import clock as CK  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/clock-calendar/question-001.json'
DAYS = CK.DAYS

NEW = {
    39: ('How many degrees does the hour hand move in 20 minutes?', '২০ মিনিটত ঘণ্টাৰ কাঁ‌টাই কিমান ডিগ্ৰী আগবাঢ়ে?',
         [('10', '১০'), ('20', '২০'), ('5', '৫'), ('15', '১৫')]),
    40: ('At what time between 3 and 4 will the hands overlap?', '৩ আৰু ৪ ৰ মাজত কাঁ‌টাকেইখন কেতিয়া মিলে?',
         [('3:16 4/11', '৩:১৬ ৪/১১'), ('3:20', '৩:২০'), ('3:15', '৩:১৫'), ('3:10', '৩:১০')]),
    41: ('What is the angle between the hands at 11:30?', '১১:৩০ বজাত কাঁ‌টাকেইখনে কৰা কোণ কিমান?',
         [('165 degrees', '১৬৫ ডিগ্ৰী'), ('150 degrees', '১৫০ ডিগ্ৰী'), ('180 degrees', '১৮০ ডিগ্ৰী'),
          ('135 degrees', '১৩৫ ডিগ্ৰী')]),
}


AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def digits(text):
    """The bank keeps ASCII digits in Assamese too, so the gate can compare the two languages."""
    return text.translate(AS_DIGITS)


def whole_hour(h):
    k = min(h % 12, 12 - h % 12)
    if k == 0:
        return (f'The twelve hour marks cut the full turn of 360 degrees into equal parts, so neighbouring marks are '
                f'360 ÷ 12 = 30 degrees apart. At {h} o\'clock the minute hand is on 12 and the hour hand is on {h}, '
                f'which is the same mark, so the two hands cover each other and the angle is 0 degrees.',
                f'ঘড়াৰ বাৰটা ঘণ্টা-চিনে ৩৬০ ডিগ্ৰী সমান ভাগ কৰে, গতিকে দুটা ওচৰা-ওচৰি চিনৰ মাজত ৩৬০ ÷ ১২ = ৩০ ডিগ্ৰী। '
                f'{h} বজাত মিনিটৰ কাঁ‌টা ১২ ত আৰু ঘণ্টাৰ কাঁ‌টা {h} ত থাকে, অৰ্থাৎ একে চিনতে, গতিকে দুয়োখন কাঁ‌টাই '
                f'ইখন-সিখন ঢাকি ধৰে আৰু কোণ ০ ডিগ্ৰী হয়।')
    return (f'The twelve hour marks cut the full turn of 360 degrees into equal parts, so neighbouring marks are '
            f'360 ÷ 12 = 30 degrees apart. At {h} o\'clock the minute hand is on 12 and the hour hand is on {h}, which '
            f'is {k} mark{"s" if k > 1 else ""} away. The angle is therefore {k} × 30 = {k * 30} degrees, and that is '
            f'the smaller of the two angles the hands make.',
            f'ঘড়াৰ বাৰটা ঘণ্টা-চিনে ৩৬০ ডিগ্ৰী সমান ভাগ কৰে, গতিকে ওচৰা-ওচৰি চিনৰ মাজত ৩৬০ ÷ ১২ = ৩০ ডিগ্ৰী। '
            f'{h} বজাত মিনিটৰ কাঁ‌টা ১২ ত আৰু ঘণ্টাৰ কাঁ‌টা {h} ত থাকে, যিটো {k} চিন আঁতৰত। গতিকে কোণ {k} × ৩০ = '
            f'{k * 30} ডিগ্ৰী, আৰু এইটোৱেই কাঁ‌টাদু‌খনে কৰা সৰু কোণ।')


def minute_angle(h, m):
    hour = 30 * (h % 12) + 0.5 * m
    minute = 6 * m
    raw = abs(hour - minute)
    ang = CK.angle(h, m)
    part = 'half' if m == 30 else 'quarter'
    moved = 0.5 * m
    en = (f'The minute hand moves 6 degrees a minute, so at {h}:{m:02d} it stands at 6 × {m} = {minute:g} degrees from '
          f'12. The hour hand moves half a degree a minute, so it has gone past {h} by {part} of a mark and stands at '
          f'30 × {h} + {moved:g} = {hour:g} degrees. The difference is {raw:g} degrees, and the smaller angle between '
          f'the hands is {ang} degrees.')
    as_ = (f'মিনিটৰ কাঁ‌টা মিনিটত ৬ ডিগ্ৰী যায়, গতিকে {h}:{m:02d} বজাত ই ১২ ৰ পৰা ৬ × {m} = {minute:g} ডিগ্ৰীত থাকে। '
           f'ঘণ্টাৰ কাঁ‌টা মিনিটত আধা ডিগ্ৰী যায়, গতিকে {h} ৰ পৰা {moved:g} ডিগ্ৰী আগবাঢ়ি ৩০ × {h} + {moved:g} = '
           f'{hour:g} ডিগ্ৰীত থাকে। পাৰ্থক্য {raw:g} ডিগ্ৰী, আৰু কাঁ‌টাদু‌খৰ মাজৰ সৰু কোণ {ang} ডিগ্ৰী।')
    return en, as_


def main():
    d = json.load(open(P, encoding='utf8'))

    for i, (en, as_, opts) in NEW.items():
        d[i]['q'] = {'en': en, 'as': digits(as_)}
        d[i]['options'] = [{'en': w, 'as': digits(g)} for w, g in opts]
        d[i]['correct'] = 0

    for i, q in enumerate(d):
        s = q['q']['en']
        if (m := re.search(r"(?:at|shows) (\d+) o'clock", s)):
            en, as_ = whole_hour(int(m.group(1)))
        elif (m := re.search(r'at (\d+):(\d\d)', s)):
            en, as_ = minute_angle(int(m.group(1)), int(m.group(2)))
        elif 'overlap in 24 hours' in s:
            en = ('The minute hand gains 360 − 30 = 330 degrees on the hour hand in twelve hours, so the hands come '
                  'together once every 360 ÷ 330 = 12/11 hour. Twelve hours hold 12 ÷ (12/11) = 11 such meetings, and '
                  '24 hours hold twice as many, which is 22.')
            as_ = ('বাৰ ঘণ্টাত মিনিটৰ কাঁ‌টাই ঘণ্টাৰ কাঁ‌টাতকৈ ৩৬০ − ৩০ = ৩৩০ ডিগ্ৰী বেছি যায়, গতিকে কাঁ‌টাকেইখন '
                   'প্ৰতি ৩৬০ ÷ ৩৩০ = ১২/১১ ঘণ্টাত এবাৰ মিলে। বাৰ ঘণ্টাত ১২ ÷ (১২/১১) = ১১ বাৰ, আৰু ২৪ ঘণ্টাত '
                   'দুগুণ, অৰ্থাৎ ২২ বাৰ।')
        elif 'right angles in 24 hours' in s:
            en = ('The hands are 90 degrees apart twice in every 12/11-hour cycle, once going away and once coming back. '
                  'Twelve hours hold 11 cycles, which gives 22 right angles, and 24 hours give twice that, which is 44.')
            as_ = ('প্ৰতি ১২/১১ ঘণ্টাৰ চক্ৰত কাঁ‌টাকেইখন দুবাৰ ৯০ ডিগ্ৰী আঁতৰত থাকে — এবাৰ আঁতৰি যাওঁতে আৰু এবাৰ ঘূৰি '
                   'অহোঁতে। বাৰ ঘণ্টাত ১১ টা চক্ৰ, অৰ্থাৎ ২২ বাৰ, আৰু ২৪ ঘণ্টাত দুগুণ, অৰ্থাৎ ৪৪ বাৰ।')
        elif 'opposite directions in 24 hours' in s:
            en = ('The hands point opposite once in every 12/11-hour cycle, so twelve hours hold 11 oppositions. '
                  'Doubling for a full day gives 22 oppositions in 24 hours.')
            as_ = ('প্ৰতি ১২/১১ ঘণ্টাৰ চক্ৰত কাঁ‌টাকেইখন এবাৰ বিপৰীত দিশত থাকে, গতিকে বাৰ ঘণ্টাত ১১ বাৰ। এদিনৰ বাবে '
                   'দুগুণ কৰিলে ২৪ ঘণ্টাত ২২ বাৰ হয়।')
        elif (m := re.search(r'between (\d+) and (\d+) will the hands overlap', s)):
            h = int(m.group(1))
            mins = 60 * h / 11
            en = (f'At {h} o\'clock the hands are 30 × {h} = {30 * h} degrees apart. The minute hand closes the gap at '
                  f'6 − 0.5 = 5.5 degrees a minute, so it needs {30 * h} ÷ 5.5 = {60 * h}/11 = {int(mins)} {round((mins % 1) * 11)}/11 '
                  f'minutes. The hands therefore overlap at {h}:{int(mins)} {round((mins % 1) * 11)}/11.')
            as_ = (f'{h} বজাত কাঁ‌টাকেইখন ৩০ × {h} = {30 * h} ডিগ্ৰী আঁতৰত থাকে। মিনিটৰ কাঁ‌টাই মিনিটত ৬ − ০.৫ = ৫.৫ '
                   f'ডিগ্ৰী ব্যৱধান কমায়, গতিকে লাগে {30 * h} ÷ ৫.৫ = {60 * h}/১১ = {int(mins)} {round((mins % 1) * 11)}/১১ '
                   f'মিনিট। গতিকে কাঁ‌টাকেইখন {h}:{int(mins)} {round((mins % 1) * 11)}/১১ বজাত মিলে।')
        elif (m := re.search(r'today is (\w+), what day will it be after (\d+) days', s)):
            n = int(m.group(2))
            r = n % 7
            want = DAYS[(DAYS.index(m.group(1)) + n) % 7]
            en = (f'A week has 7 days, so only the remainder matters: {n} ÷ 7 leaves {r}. Counting {r} day'
                  f'{"s" if r != 1 else ""} forward from {m.group(1)} lands on {want}, so the day will be {want}.')
            as_ = (f'এসপ্তাহত ৭ দিন, গতিকে ভাগশেষেহে গুৰুত্বপূৰ্ণ: {n} ÷ ৭ ৰ ভাগশেষ {r}। {m.group(1)} ৰ পৰা {r} '
                   f'দিন আগবাঢ়িলে {want} পোৱা যায়, গতিকে সেইদিনা {want} হ\'ব।')
        elif (m := re.search(r'today is (\w+), what day was it (\d+) days ago', s)):
            n = int(m.group(2))
            r = n % 7
            want = DAYS[(DAYS.index(m.group(1)) - n) % 7]
            en = (f'A week has 7 days, so only the remainder matters: {n} ÷ 7 leaves {r}. Counting {r} day'
                  f'{"s" if r != 1 else ""} back from {m.group(1)} lands on {want}, so it was {want}.')
            as_ = (f'এসপ্তাহত ৭ দিন, গতিকে ভাগশেষেহে গুৰুত্বপূৰ্ণ: {n} ÷ ৭ ৰ ভাগশেষ {r}। {m.group(1)} ৰ পৰা {r} '
                   f'দিন পিছলৈ গলে {want} পোৱা যায়, গতিকে সেইদিনা {want} আছিল।')
        elif (m := re.search(r'If 1 January (\d{4}) was a (\w+), what day was 1 February', s)):
            want = DAYS[(DAYS.index(m.group(2)) + 31) % 7]
            en = (f'January has 31 days, so 1 February is 31 days after 1 January. Dividing, 31 ÷ 7 leaves 3, and '
                  f'three days after {m.group(2)} is {want}, so 1 February {m.group(1)} was a {want}.')
            as_ = (f'জানুৱাৰীত ৩১ দিন, গতিকে ১ ফেব্ৰুৱাৰী ১ জানুৱাৰীৰ ৩১ দিন পিছত। ৩১ ÷ ৭ ৰ ভাগশেষ ৩, আৰু '
                   f'{m.group(2)} ৰ তিনি দিন পিছত {want}, গতিকে ১ ফেব্ৰুৱাৰী {m.group(1)} তাৰিখে {want} আছিল।')
        elif (m := re.search(r'If 1 March falls on a (\w+), on which day does 1 April', s)):
            want = DAYS[(DAYS.index(m.group(1)) + 31) % 7]
            en = (f'March has 31 days, so 1 April comes 31 days after 1 March. Dividing, 31 ÷ 7 leaves 3, and three '
                  f'days after {m.group(1)} is {want}, so 1 April falls on a {want}.')
            as_ = (f'মাৰ্চত ৩১ দিন, গতিকে ১ এপ্ৰিল ১ মাৰ্চৰ ৩১ দিন পিছত পৰে। ৩১ ÷ ৭ ৰ ভাগশেষ ৩, আৰু {m.group(1)} ৰ '
                   f'তিনি দিন পিছত {want}, গতিকে ১ এপ্ৰিল {want} বাৰত পৰে।')
        elif 'days are there in a leap year' in s:
            en = ('A common year has 365 days, and a leap year adds the extra day of 29 February, so a leap year has '
                  '365 + 1 = 366 days. The extra day is what keeps the calendar in step with the earth\'s orbit.')
            as_ = ('সাধাৰণ বছৰত ৩৬৫ দিন থাকে, আৰু অধিবৰ্ষই ২৯ ফেব্ৰুৱাৰীৰ অতিৰিক্ত দিনটো যোগ কৰে, গতিকে অধিবৰ্ষত '
                   '৩৬৫ + ১ = ৩৬৬ দিন। এই অতিৰিক্ত দিনেই পঞ্জিকাক পৃথিৱীৰ কক্ষপথৰ লগত মিলাই ৰাখে।')
        elif 'odd days does a common year' in s:
            en = ('Odd days are the days left over after whole weeks are taken out. A common year has 365 days, and '
                  '365 ÷ 7 = 52 weeks with 1 day left, so a common year leaves 1 odd day.')
            as_ = ('পূৰ্ণ সপ্তাহ বাদ দিয়াৰ পিছত ৰৈ যোৱা দিনবোৰেই অযুগ্ম দিন। সাধাৰণ বছৰত ৩৬৫ দিন, আৰু ৩৬৫ ÷ ৭ = ৫২ '
                   'সপ্তাহত ১ দিন ৰয়, গতিকে সাধাৰণ বছৰত ১ টা অযুগ্ম দিন থাকে।')
        elif 'leap year of 366 days' in s:
            en = ('A leap year has 366 days. Dividing by 7, 366 ÷ 7 = 52 weeks with 2 days left, so a leap year leaves '
                  '2 odd days, one more than a common year.')
            as_ = ('অধিবৰ্ষত ৩৬৬ দিন থাকে। ৭ ৰে ভাগ কৰিলে ৩৬৬ ÷ ৭ = ৫২ সপ্তাহত ২ দিন ৰয়, গতিকে অধিবৰ্ষত ২ টা অযুগ্ম '
                   'দিন থাকে, সাধাৰণ বছৰতকৈ এটা বেছি।')
        elif 'Which of these is a leap year' in s:
            y = q['options'][q['correct']]['en']
            en = (f'A year is a leap year when it divides by 4, but a century year must also divide by 400. Of the four '
                  f'options only {y} divides by 4 without being a century year, so {y} is the leap year and the others '
                  f'are common years.')
            as_ = (f'বছৰ ৪ ৰে বিভাজ্য হ\'লে অধিবৰ্ষ, কিন্তু শতিকাৰ বছৰ ৪০০ ৰেও বিভাজ্য হ\'ব লাগে। চাৰিটা বিকল্পৰ '
                   f'মাজত কেৱল {y} শতিকাৰ বছৰ নহৈ ৪ ৰে বিভাজ্য, গতিকে {y} অধিবৰ্ষ আৰু বাকীবোৰ সাধাৰণ বছৰ।')
        elif 'Which of these is NOT a leap year' in s:
            y = q['options'][q['correct']]['en']
            en = (f'A century year is a leap year only when it divides by 400. {y} divides by 4 but not by 400, so it '
                  f'is a common year and not a leap year, while the other options divide by 4 and are leap years.')
            as_ = (f'শতিকাৰ বছৰ ৪০০ ৰে বিভাজ্য হ\'লেহে অধিবৰ্ষ হয়। {y} ৪ ৰে বিভাজ্য কিন্তু ৪০০ ৰে নহয়, গতিকে ই '
                   f'সাধাৰণ বছৰ, অধিবৰ্ষ নহয়, আনহাতে বাকী বিকল্পবোৰ ৪ ৰে বিভাজ্য আৰু অধিবৰ্ষ।')
        elif 'Sundays can a month of 31 days have at most' in s:
            en = ('A month of 31 days holds 31 ÷ 7 = 4 whole weeks and 3 extra days, so three of the weekdays appear '
                  'five times. Sunday can be one of those three, so a 31-day month can have at most 5 Sundays.')
            as_ = ('৩১ দিনৰ মাহত ৩১ ÷ ৭ = ৪ পূৰ্ণ সপ্তাহ আৰু ৩ টা অতিৰিক্ত দিন থাকে, গতিকে তিনিটা বাৰ পাঁচবাৰ '
                   'আহে। দেওবাৰ সেই তিনিটাৰ এটা হ\'ব পাৰে, গতিকে ৩১ দিনৰ মাহত বেছি হ\'লে ৫ টা দেওবাৰ থাকিব পাৰে।')
        elif (m := re.search(r'minute hand move in (\d+) minutes?', s)):
            n = int(m.group(1))
            en = (f'The minute hand covers the whole 360 degrees in 60 minutes, so it moves 360 ÷ 60 = 6 degrees a '
                  f'minute. In {n} minute{"s" if n > 1 else ""} it moves {n} × 6 = {6 * n} degrees.')
            as_ = (f'মিনিটৰ কাঁ‌টাই ৬০ মিনিটত ৩৬০ ডিগ্ৰী ঘূৰে, গতিকে মিনিটত ৩৬০ ÷ ৬০ = ৬ ডিগ্ৰী যায়। {n} মিনিটত '
                   f'ই {n} × ৬ = {6 * n} ডিগ্ৰী যায়।')
        elif 'hour hand move in one hour' in s:
            en = ('The hour hand covers the whole 360 degrees in 12 hours, so in one hour it moves 360 ÷ 12 = 30 '
                  'degrees. That is one hour mark, which is why the hands are 30 degrees apart at each o\'clock.')
            as_ = ('ঘণ্টাৰ কাঁ‌টাই ১২ ঘণ্টাত ৩৬০ ডিগ্ৰী ঘূৰে, গতিকে এঘণ্টাত ৩৬০ ÷ ১২ = ৩০ ডিগ্ৰী যায়। এইটো এটা '
                   f'ঘণ্টা-চিন, সেয়ে প্ৰতিটো ঘণ্টাত কাঁ‌টাকেইখন ৩০ ডিগ্ৰী আঁতৰত থাকে।')
        elif (m := re.search(r'hour hand move in (\d+) minutes?', s)):
            n = int(m.group(1))
            en = (f'The hour hand covers 30 degrees in 60 minutes, so it moves 30 ÷ 60 = 0.5 degrees a minute. In {n} '
                  f'minutes it moves {n} × 0.5 = {0.5 * n:g} degrees.')
            as_ = (f'ঘণ্টাৰ কাঁ‌টাই ৬০ মিনিটত ৩০ ডিগ্ৰী যায়, গতিকে মিনিটত ৩০ ÷ ৬০ = ০.৫ ডিগ্ৰী। {n} মিনিটত ই '
                   f'{n} × ০.৫ = {0.5 * n:g} ডিগ্ৰী যায়।')
        elif (m := re.search(r"hour hand rotate in (\d+) hours", s)):
            n = int(m.group(1))
            en = (f'The hour hand takes 12 hours for one full turn, so in {n} hours it turns {n} ÷ 12 = {n // 12} '
                  f'time{"s" if n // 12 != 1 else ""}. The minute hand, by contrast, turns once every hour.')
            as_ = (f'ঘণ্টাৰ কাঁ‌টাই এপাক ঘূৰিবলৈ ১২ ঘণ্টা লয়, গতিকে {n} ঘণ্টাত ই {n} ÷ ১২ = {n // 12} পাক ঘূৰে। '
                   f'ইয়াৰ বিপৰীতে মিনিটৰ কাঁ‌টা প্ৰতি ঘণ্টাত এপাক ঘূৰে।')
        elif (m := re.search(r"minute hand rotate in (\d+) hours", s)):
            n = int(m.group(1))
            en = (f'The minute hand completes one full turn every hour, so in {n} hours it turns {n} times. The hour '
                  f'hand turns only {n} ÷ 12 = {n / 12:g} times in the same period.')
            as_ = (f'মিনিটৰ কাঁ‌টাই প্ৰতি ঘণ্টাত এপাক ঘূৰে, গতিকে {n} ঘণ্টাত ই {n} পাক ঘূৰে। একে সময়তে ঘণ্টাৰ '
                   f'কাঁ‌টা মাত্ৰ {n} ÷ ১২ = {n / 12:g} পাক ঘূৰে।')
        else:
            raise SystemExit(f'row {i} not recognised: {s}')
        ans = q['options'][q['correct']]['en']
        en += (f' Checking the four options against this working leaves only {ans} standing, so {ans} is the answer.')
        as_ += f' এই হিচাপৰ লগত চাৰিওটা বিকল্প মিলাই চালে কেৱল {ans} থাকে, গতিকে উত্তৰ {ans}।'
        q['explanation'] = {'en': en, 'as': digits(as_)}

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
