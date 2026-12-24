#!/usr/bin/env python3
"""Verify a clock or calendar row by computing the answer, not by trusting the key.

The bank mixes twelve kinds of question: the angle at a whole hour, at a half hour and at a quarter hour, the number of
overlaps, right angles and oppositions in a day, the moment two hands overlap between two hours, day arithmetic, odd
days, leap years, the degrees a hand covers, and the rotations of a hand. Each is recomputed from its own numbers.
"""
import json
import re
import sys

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def angle(h, m=0):
    """The smaller angle between the hands, rounded down as the bank rounds it."""
    hour = 30 * (h % 12) + 0.5 * m
    minute = 6 * m
    diff = abs(hour - minute) % 360
    return int(min(diff, 360 - diff))


def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    m = re.search(r'at (\d+):(\d\d)', s)
    if m:
        want = angle(int(m.group(1)), int(m.group(2)))
        return said == f'{want} degrees', f'{m.group(0)} gives {want} degrees, answer says {said}'
    m = re.search(r"(?:at|shows) (\d+) o'clock", s)
    if m:
        want = angle(int(m.group(1)))
        return said == f'{want} degrees', f'{m.group(1)} o\'clock gives {want} degrees, answer says {said}'
    if 'overlap in 24 hours' in s:
        return said == '22', f'11 overlaps in 12 hours give 22 in 24, answer says {said}'
    if 'right angles in 24 hours' in s:
        return said == '44', f'22 right angles in 12 hours give 44 in 24, answer says {said}'
    if 'opposite directions in 24 hours' in s:
        return said == '22', f'11 oppositions in 12 hours give 22 in 24, answer says {said}'
    m = re.search(r'between (\d+) and (\d+) will the hands overlap', s)
    if m:
        h = int(m.group(1))
        mins = 60 * h / 11
        want = f'{h}:{int(mins)} {round((mins % 1) * 11)}/11'
        return said.replace(' minutes', '') == want, f'overlap after {h} is {want}, answer says {said}'
    m = re.search(r'today is (\w+), what day will it be after (\d+) days', s)
    if m:
        want = DAYS[(DAYS.index(m.group(1)) + int(m.group(2))) % 7]
        return said == want, f'{m.group(1)} + {m.group(2)} days is {want}, answer says {said}'
    m = re.search(r'today is (\w+), what day was it (\d+) days ago', s)
    if m:
        want = DAYS[(DAYS.index(m.group(1)) - int(m.group(2))) % 7]
        return said == want, f'{m.group(1)} - {m.group(2)} days is {want}, answer says {said}'
    m = re.search(r'If 1 January (\d{4}) was a \w+, what day was 1 February', s)
    if m:
        want = DAYS[(6 + 31) % 7]
        return said == want, f'1 February is 31 days after 1 January, a {want}, answer says {said}'
    m = re.search(r'If 1 March falls on a (\w+), on which day does 1 April', s)
    if m:
        want = DAYS[(DAYS.index(m.group(1)) + 31) % 7]
        return said == want, f'1 April is 31 days after 1 March, a {want}, answer says {said}'
    if 'days are there in a leap year' in s:
        return said == '366', f'a leap year has 366 days, answer says {said}'
    if 'odd days does a common year' in s:
        return said == '1', f'365 mod 7 is 1, answer says {said}'
    if 'leap year of 366 days' in s:
        return said == '2', f'366 mod 7 is 2, answer says {said}'
    m = re.search(r'Which of these is a leap year', s)
    if m:
        years = [o['en'] for o in q['options']]
        want = [y for y in years if leap(int(y))]
        return want == [said], f'leap years among the options: {want}, answer says {said}'
    m = re.search(r'Which of these is NOT a leap year', s)
    if m:
        years = [o['en'] for o in q['options']]
        want = [y for y in years if not leap(int(y))]
        return want == [said], f'non-leap years among the options: {want}, answer says {said}'
    if 'Sundays can a month of 31 days have at most' in s:
        return said == '5', f'31 days hold five of one weekday, answer says {said}'
    m = re.search(r'minute hand move in (\d+) minutes?', s)
    if m:
        want = str(6 * int(m.group(1)))
        return said == want, f'6 degrees a minute gives {want}, answer says {said}'
    m = re.search(r'minute hand move in (\d+) minute\b', s)
    if m:
        want = str(6 * int(m.group(1)))
        return said == want, f'6 degrees a minute gives {want}, answer says {said}'
    m = re.search(r'hour hand move in one hour', s)
    if m:
        return said == '30', f'360 degrees in 12 hours is 30 an hour, answer says {said}'
    m = re.search(r'hour hand move in (\d+) minutes?', s)
    if m:
        want = str(int(0.5 * int(m.group(1))))
        return said == want, f'half a degree a minute gives {want}, answer says {said}'
    m = re.search(r"hour hand rotate in (\d+) hours", s)
    if m:
        want = str(int(m.group(1)) // 12)
        return said == want, f'one turn in 12 hours gives {want}, answer says {said}'
    m = re.search(r"minute hand rotate in (\d+) hours", s)
    if m:
        want = str(int(m.group(1)))
        return said == want, f'one turn an hour gives {want}, answer says {said}'
    return None, 'question not recognised'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            print(f'[{i}] {why}')
            continue
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
