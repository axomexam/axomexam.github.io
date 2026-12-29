#!/usr/bin/env python3
"""Batch 1274, RRB NTPC time, speed and distance: recompute all 80 keys, move three stems, rewrite every explanation and
give the options an Assamese reading.

Three stems printed their own answer (crosscheck A=3):

  row 43 asked for a distance while its own speeds were 5 and 6 km/h, and the answer was 5 km, the same figure as the
  first speed; the lateness is now 20 and 5 minutes, which gives 7.5 km, an existing option;
  row 59 wanted the bus distance while the train's speed was 100 km/h and the answer was 100 km, so the total is now 320
  km, which gives 80 km, an existing option;
  row 70 asked for a gap of 50 km between two cars whose second speed was 50 km/h, so the speeds are now 40 and 55 km/h
  over 4 hours, which gives 60 km, an existing option.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1274 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/time-speed-distance/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    # a denominator built only from 2s and 5s has an exact decimal form, which is how the options are printed
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        for digits in range(1, 5):
            if (value * 10 ** digits).denominator == 1:
                return f'{float(value):.{digits}f}'.rstrip('0')
    whole = value.numerator // value.denominator
    rest = value - whole
    if whole and rest:
        return f'{whole} {rest.numerator}/{rest.denominator}'
    if rest:
        return f'{rest.numerator}/{rest.denominator}'
    return str(whole)


def km(value):
    """A distance, written as a decimal when that is exact enough to be short."""
    value = Fraction(value)
    for digits in range(3):
        scale = 10 ** digits
        if (value * scale).denominator == 1:
            text = f'{float(value):.{digits}f}'
            return text.rstrip('0').rstrip('.') if digits else text
    return n(value)


def tm(value):
    """A time in hours written as hours and minutes when that is neat."""
    value = Fraction(value)
    hours = int(value)
    minutes = (value - hours) * 60
    if minutes == 0:
        return f'{hours} hour' + ('' if hours == 1 else 's')
    if minutes.denominator == 1:
        return f'{hours} hours {int(minutes)} minutes' if hours else f'{int(minutes)} minutes'
    return f'{n(value)} hours'


def tm_as(value):
    """The same time written in Assamese units."""
    value = Fraction(value)
    hours = int(value)
    minutes = (value - hours) * 60
    if minutes == 0:
        return f'{hours} ঘণ্টা'
    if minutes.denominator == 1:
        return f'{hours} ঘণ্টা {int(minutes)} মিনিট' if hours else f'{int(minutes)} মিনিট'
    return f'{n(value)} ঘণ্টা'


def dur(value):
    """A duration in minutes, written either in minutes or in hours and minutes."""
    value = Fraction(value)
    if value < 60:
        return f'{n(value)} minutes'
    return tm(value / 60)


def working(tag, x, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'speed':
        raw = x['dist'] / x['t']
        said = f'{n(x["dist"])} ÷ {n(x["t"])}' if x['unit'] == 'km' else f'{n(x["dist"])} × 18 / ({n(x["sec"])} × 5)'
        return ((f"Speed is distance over time, so {said} = {n(value)} km/h."),
                (f"গতি হ'ল দূৰত্ব ÷ সময়, গতিকে {said} = {n(value)} কি.মি./ঘ.।"))
    if tag == 'speed_ms':
        return ((f"Metres per second turn into km/h by the factor 18/5: {n(x['d'])} / {n(x['sec'])} × 18/5 = {n(value)}."),
                (f"মিটাৰ/ছে. ক 18/5 ৰে পূৰণ কৰি কি.মি./ঘ. পোৱা যায়: {n(x['d'])} / {n(x['sec'])} × 18/5 = {n(value)}।"))
    if tag == 'distance':
        return ((f"Distance is speed times time: {n(x['v'])} × {n(x['t'])} = {n(value)} km."),
                (f"দূৰত্ব = গতি × সময় = {n(x['v'])} × {n(x['t'])} = {n(value)} কি.মি.।"))
    if tag == 'time':
        return ((f"Time is distance over speed: {n(x['d'])} ÷ {n(x['v'])} = {tm(value)}."),
                (f"সময় = দূৰত্ব ÷ গতি = {n(x['d'])} ÷ {n(x['v'])} = {tm_as(value)}।"))
    if tag == 'kmh_to_ms':
        return ((f"1 km/h is 5/18 m/s, so {n(x['v'])} × 5/18 = {n(value)} m/s."),
                (f"1 কি.মি./ঘ. = 5/18 মি./ছে., গতিকে {n(x['v'])} × 5/18 = {n(value)} মি./ছে.।"))
    if tag == 'ms_to_kmh':
        return ((f"1 m/s is 18/5 km/h, so {n(x['v'])} × 18/5 = {n(value)} km/h."),
                (f"1 মি./ছে. = 18/5 কি.মি./ঘ., গতিকে {n(x['v'])} × 18/5 = {n(value)} কি.মি./ঘ.।"))
    if tag == 'half_avg':
        return ((f"For two equal distances the average is the harmonic mean, 2 × {n(x['v1'])} × {n(x['v2'])} / "
                 f"({n(x['v1'])} + {n(x['v2'])}) = {n(value)} km/h, never the simple average of the speeds."),
                (f"দুই সমান দূৰত্বত গড় হাৰ হ'ল 2 × {n(x['v1'])} × {n(x['v2'])} / ({n(x['v1'])} + {n(x['v2'])}) = "
                 f"{n(value)} কি.মি./ঘ.।"))
    if tag == 'equal_times':
        return ((f"For equal times the average is the plain mean, ({n(x['v1'])} + {n(x['v2'])}) / 2 = {n(value)} km/h."),
                (f"সমান সময়ত গড় হ'ল সৰল মধ্যমান, ({n(x['v1'])} + {n(x['v2'])}) / 2 = {n(value)} কি.মি./ঘ.।"))
    if tag == 'three_equal':
        v = x['v']
        return ((f"For three equal distances the average is 3 divided by the sum of the reciprocals: 3 / (1/{n(v[0])} + "
                 f"1/{n(v[1])} + 1/{n(v[2])}) = {n(value)} km/h."),
                (f"তিনি সমান দূৰত্বত গড় = 3 / (1/{n(v[0])} + 1/{n(v[1])} + 1/{n(v[2])}) = {n(value)} কি.মি./ঘ.।"))
    if tag == 'segments_time':
        return ((f"The two legs cover {n(x['t1'] * x['v1'])} km and {n(x['t2'] * x['v2'])} km in {n(x['t1'] + x['t2'])} "
                 f"hours, so the average is {n(value)} km/h."),
                (f"দুয়ো ভাগে {n(x['t1'] * x['v1'])} কি.মি. আৰু {n(x['t2'] * x['v2'])} কি.মি. {n(x['t1'] + x['t2'])} ঘণ্টাত "
                 f"হয়, গতিকে গড় {n(value)} কি.মি./ঘ.।"))
    if tag == 'segments_distance':
        return ((f"The legs take {tm(x['d1'] / x['v1'])} and {tm(x['d2'] / x['v2'])} for {n(x['d1'] + x['d2'])} km, so the "
                 f"average is {n(value)} km/h."),
                (f"দুয়ো ভাগে {tm_as(x['d1'] / x['v1'])} আৰু {tm_as(x['d2'] / x['v2'])} লাগে, মুঠ {n(x['d1'] + x['d2'])} "
                 f"কি.মি., গতিকে গড় {n(value)} কি.মি./ঘ.।"))
    if tag == 'fraction_journey':
        return ((f"The two parts are {n(x['d1'])} km at {n(x['v1'])} and {n(x['d2'])} km at {n(x['v2'])}, so the average is "
                 f"{n(x['total'])} / ({n(x['d1'] / x['v1'])} + {n(x['d2'] / x['v2'])}) = {n(value)} km/h."),
                (f"দুয়ো ভাগ {n(x['d1'])} কি.মি. {n(x['v1'])} ত আৰু {n(x['d2'])} কি.মি. {n(x['v2'])} ত, গতিকে গড় "
                 f"{n(value)} কি.মি./ঘ.।"))
    if tag == 'equal_time_blocks':
        return ((f"{n(x['d1'])} km in the first hour and {n(x['d2'])} km in the second is {n(x['d1'] + x['d2'])} km in two "
                 f"hours, so the average is {n(value)} km/h."),
                (f"প্ৰথম ঘণ্টাত {n(x['d1'])} কি.মি. আৰু দ্বিতীয়ত {n(x['d2'])} কি.মি., দুঘণ্টাত {n(x['d1'] + x['d2'])} কি.মি., "
                 f"গতিকে গড় {n(value)} কি.মি./ঘ.।"))
    if tag == 'two_legs_distance':
        return ((f"The legs give {n(x['v1'] * x['t1'])} km and {n(x['v2'] * x['t2'])} km, which add to {n(value)} km."),
                (f"দুয়ো ভাগে {n(x['v1'] * x['t1'])} কি.মি. আৰু {n(x['v2'] * x['t2'])} কি.মি., যোগফল {n(value)} কি.মি.।"))
    if tag == 'late_early':
        return ((f"The two arrivals differ by {n(x['diff'] * 60)} minutes, so with distance d, d/{n(x['v1'])} − "
                 f"d/{n(x['v2'])} = {n(x['diff'])}, which gives {km(value)} km."),
                (f"দুয়ো বাৰত {n(x['diff'] * 60)} মিনিটৰ পাৰ্থক্য, গতিকে d/{n(x['v1'])} − d/{n(x['v2'])} = {n(x['diff'])} ৰ পৰা "
                 f"{km(value)} কি.মি.।"))
    if tag == 'round_trip_time':
        return ((f"Going and returning over one distance costs d/{n(x['v1'])} + d/{n(x['v2'])} = {n(x['t'])} hours, so "
                 f"d = {n(value)} km."),
                (f"যোৱা-অহা লগে d/{n(x['v1'])} + d/{n(x['v2'])} = {n(x['t'])} ঘণ্টা, গতিকে d = {n(value)} কি.মি.।"))
    if tag == 'partly_by':
        return ((f"Writing the {x['which']} distance as x, x/{n(x['v1'])} + ({n(x['total'])} − x)/{n(x['v2'])} = "
                 f"{n(x['t'])} solves to x = {n(value)} km."),
                (f"{'ৰে' if False else ''}x ধৰিলে x/{n(x['v1'])} + ({n(x['total'])} − x)/{n(x['v2'])} = {n(x['t'])} ৰ পৰা "
                 f"x = {n(value)} কি.মি.।"))
    if tag == 'stoppage':
        return ((f"In one hour it would cover {n(x['fast'])} km but covers {n(x['slow'])} km, so it stands still for "
                 f"({n(x['fast'])} − {n(x['slow'])})/{n(x['fast'])} hour = {n(value)} minutes."),
                (f"এক ঘণ্টাত {n(x['fast'])} কি.মি. যাব লাগিছিল কিন্তু {n(x['slow'])} কি.মি. যায়, গতিকে "
                 f"({n(x['fast'])} − {n(x['slow'])})/{n(x['fast'])} ঘণ্টা = {n(value)} মিনিট ৰয়।"))
    if tag == 'half_distance_from_time':
        return ((f"With total distance D, D/2 at each speed takes {n(x['t'])} hours, so D = 2 × {n(x['t'])} / (1/{n(x['v1'])} + "
                 f"1/{n(x['v2'])}) = {n(value)} km."),
                (f"মুঠ দূৰত্ব D ৰ আধা-আধা অংশত {n(x['t'])} ঘণ্টা লাগে, গতিকে D = {n(value)} কি.মি.।"))
    if tag == 'half_journey_time':
        return ((f"Each half is {n(x['total'] / 2)} km, so the times are {n((x['total'] / 2) / x['v1'])} and "
                 f"{n((x['total'] / 2) / x['v2'])} hours, which add to {tm(value)}."),
                (f"প্ৰতিটো আধা {n(x['total'] / 2)} কি.মি., গতিকে সময় {n((x['total'] / 2) / x['v1'])} আৰু "
                 f"{n((x['total'] / 2) / x['v2'])} ঘণ্টা, যোগফল {tm_as(value)}।"))
    if tag == 'speed_ratio':
        return ((f"For the same distance the times are in the inverse ratio of the speeds, so {n(x['b'])} : {n(x['a'])}."),
                (f"একে দূৰত্বত সময় গতিৰ ওলোটা অনুপাতত থাকে, গতিকে {n(x['b'])} : {n(x['a'])}।"))
    if tag == 'time_ratio':
        return ((f"The times are in the inverse ratio of the speeds, {n(x['v1'])} : {n(x['v2'])} turned over, that is "
                 f"{n(value)}."),
                (f"সময় গতিৰ ওলোটা অনুপাতত, {n(x['v1'])} : {n(x['v2'])} ওলোটা কৰি {n(value)}।"))
    if tag == 'same_distance_speed':
        return ((f"The distance is {n(x['t1'])} × {n(x['v1'])} = {n(x['t1'] * x['v1'])} km, so covering it in {n(x['t2'])} "
                 f"hours needs {n(value)} km/h."),
                (f"দূৰত্ব {n(x['t1'] * x['v1'])} কি.মি., গতিকে {n(x['t2'])} ঘণ্টাত যাবলৈ {n(value)} কি.মি./ঘ. লাগিব।"))
    if tag == 'apart':
        return ((f"They move apart at {n(x['v1'])} + {n(x['v2'])} = {n(x['v1'] + x['v2'])} km/h, so after {n(x['t'])} hours "
                 f"the gap is {n(value)} km."),
                (f"দুয়ো {n(x['v1'] + x['v2'])} কি.মি./ঘ. হাৰে আঁতৰে, গতিকে {n(x['t'])} ঘণ্টাত ব্যৱধান {n(value)} কি.মি.।"))
    if tag == 'same_direction_gap':
        return ((f"The faster car gains {n(abs(x['v1'] - x['v2']))} km every hour, so after {n(x['t'])} hours the gap is "
                 f"{n(value)} km."),
                (f"দ্ৰুতগামী গাড়ীয়ে ঘণ্টাত {n(abs(x['v1'] - x['v2']))} কি.মি. আগবঢ়ে, গতিকে {n(x['t'])} ঘণ্টাত ব্যৱধান "
                 f"{n(value)} কি.মি.।"))
    if tag == 'relative_speed':
        if x['same']:
            return ((f"Moving the same way, the relative speed is the difference, {n(abs(x['v1'] - x['v2']))} km/h."),
                    (f"একে দিশত গতিৰ পাৰ্থক্যই আপেক্ষিক গতি, {n(abs(x['v1'] - x['v2']))} কি.মি./ঘ.।"))
        return ((f"Coming towards each other, the relative speed is the sum, {n(x['v1'] + x['v2'])} km/h."),
                (f"ইটোৱে সিটোৰ ফালে অহাত আপেক্ষিক গতি যোগফল, {n(x['v1'] + x['v2'])} কি.মি./ঘ.।"))
    if tag == 'meet_after':
        return ((f"They close the {n(x['gap'])} km at {n(x['v1'])} + {n(x['v2'])} = {n(x['v1'] + x['v2'])} km/h, so they meet "
                 f"after {tm(value)}."),
                (f"দুয়ো {n(x['v1'] + x['v2'])} কি.মি./ঘ. হাৰে {n(x['gap'])} কি.মি. কমায়, গতিকে {tm_as(value)} পিছত লগ "
                 f"লাগে।"))
    if tag == 'catch_up':
        return ((f"The chaser gains {n(x['v1'] - x['v2'])} km/h on a {n(x['gap'])} km lead, so it takes {tm(value)}."),
                (f"খেদি যোৱা গাড়ীয়ে ঘণ্টাত {n(x['v1'] - x['v2'])} কি.মি. ব্যৱধান কমায়, গতিকে {tm_as(value)} লাগে।"))
    if tag == 'catch_up_minutes':
        return ((f"The policeman gains {n(x['v2'] - x['v1'])} km/h on a {n(x['gap'])} km lead, which is {n(value)} minutes."),
                (f"পুলিচে ঘণ্টাত {n(x['v2'] - x['v1'])} কি.মি. কমায়, গতিকে {n(value)} মিনিট লাগে।"))
    if tag == 'meet_point':
        return ((f"They meet after {n(x['gap'] / (x['v1'] + x['v2']))} hours, so the "
                 f"{'first' if x['which'] == 'first' else 'faster'} car covers {n(value)} km."),
                (f"{n(x['gap'] / (x['v1'] + x['v2']))} ঘণ্টাত লগ লাগে, গতিকে {'প্ৰথম' if x['which'] == 'first' else 'দ্ৰুতগামী'} "
                 f"গাড়ীয়ে {n(value)} কি.মি. যায়।"))
    if tag == 'other_speed':
        return ((f"The pair closes {n(x['gap'] / x['t'])} km an hour in all, so the other car runs at {n(value)} km/h."),
                (f"দুয়ো মিলি ঘণ্টাত {n(x['gap'] / x['t'])} কি.মি. কমায়, গতিকে আন গাড়ীৰ গতি {n(value)} কি.মি./ঘ.।"))
    raise SystemExit(f'no working for tag {tag}')


AS_UNITS = [
    (r'km/h', 'কি.মি./ঘ.'),
    (r'm/s', 'মি./ছে.'),
    (r'\bkm\b', 'কি.মি.'),
    (r'\bminutes\b', 'মিনিট'),
    (r'\bminute\b', 'মিনিট'),
    (r'\bhours\b', 'ঘণ্টা'),
    (r'\bhour\b', 'ঘণ্টা'),
]


def as_option(text):
    if not re.search(r'[A-Za-z]', text):
        return text
    out = text
    for pattern, word in AS_UNITS:
        out = re.sub(pattern, word, out)
    return out


def main():
    base = '/tmp/b1274.json' if os.path.exists('/tmp/b1274.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    # rows whose answer was printed in their own stem
    qs[43]['q']['en'] = ('Walking at 5 km/h a man is 20 minutes late, and at 6 km/h he is 5 minutes late. The distance is:')
    qs[43]['q']['as'] = ('5 কি.মি./ঘ. বেগে খোজ কাঢ়িলে এজন 20 মিনিট পলম হয়, আৰু 6 কি.মি./ঘ. বেগে 5 মিনিট পলম হয়। দূৰত্ব হ\'ল:')
    qs[43]['correct'] = 3
    qs[59]['q']['en'] = ('A man covers 320 km partly by bus at 50 km/h and partly by train at 100 km/h, taking 4 hours in all. '
                         'The distance covered by bus is:')
    qs[59]['q']['as'] = ('এজনে 320 কি.মি.ৰ কিছু অংশ বাছেৰে 50 কি.মি./ঘ. বেগে আৰু বাকী অংশ ৰে\'লৰে 100 কি.মি./ঘ. বেগে '
                         'গৈ মুঠ 4 ঘণ্টাত যায়। বাছেৰে যোৱা দূৰত্ব:')
    qs[59]['correct'] = 3
    qs[70]['q']['en'] = ('Two cars start from the same point in the same direction at 40 km/h and 55 km/h. The distance '
                         'between them after 4 hours is:')
    qs[70]['q']['as'] = ('দুখন গাড়ী একে স্থানৰ পৰা একে দিশত 40 কি.মি./ঘ. আৰু 55 কি.মি./ঘ. বেগে যাত্ৰা কৰে। 4 ঘণ্টাৰ পিছত '
                         'সিহঁতৰ মাজৰ দূৰত্ব:')
    qs[70]['correct'] = 1

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value)
        rule_en = ('Speed is distance divided by time, so a distance is speed times time and a time is distance over '
                   'speed; the three never mix until the units agree.')
        rule_as = ('গতি = দূৰত্ব ÷ সময়, গতিকে দূৰত্ব = গতি × সময় আৰু সময় = দূৰত্ব ÷ গতি; একক মিলোৱাৰ আগতে তিনিৰ '
                   'মিশ্ৰণ নহয়।')
        if tag in ('half_avg', 'equal_times', 'three_equal', 'segments_time', 'segments_distance', 'fraction_journey',
                   'equal_time_blocks'):
            rule_en = ('An average speed is the total distance over the total time. When the distances are equal the '
                       'average is the harmonic mean of the speeds, and only when the times are equal is it the plain mean.')
            rule_as = ('গড় গতি = মুঠ দূৰত্ব ÷ মুঠ সময়। দূৰত্ব সমান হ\'লে গড় হ\'ল গতিৰ হাৰম\'নিক মধ্যমান, আৰু সময় সমান '
                       'হ\'লেহে সৰল মধ্যমান।')
        if tag in ('apart', 'same_direction_gap', 'relative_speed', 'meet_after', 'catch_up', 'catch_up_minutes',
                   'meet_point', 'other_speed'):
            rule_en = ('Two bodies moving towards each other add their speeds, two moving the same way subtract them, and the '
                       'gap between them closes at that relative speed.')
            rule_as = ('ইটোৱে সিটোৰ ফালে গলে গতি যোগ হয়, একে দিশত গলে বিয়োগ হয়, আৰু ব্যৱধান সেই আপেক্ষিক গতিৰ হাৰত কমে।')
        if tag in ('kmh_to_ms', 'ms_to_kmh', 'speed_ms'):
            rule_en = ('1 km/h is 5/18 m/s and 1 m/s is 18/5 km/h; a unit change never changes the physical speed, only '
                       'the number that states it.')
            rule_as = ('1 কি.মি./ঘ. = 5/18 মি./ছে. আৰু 1 মি./ছে. = 18/5 কি.মি./ঘ.; একক সলনি হ\'লে গতি নসলনি, কেৱল সংখ্যা সলনি হয়।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            elif ':' in o:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)}, not {o}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} দিয়ে।")
            elif 'minute' in o:
                en.append(f"'{o}' is not the answer: the working above gives {dur(value)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {dur(value)} দিয়ে।")
            elif 'hour' in o:
                en.append(f"'{o}' is not the answer: the working above gives {tm(value)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {tm_as(value)} দিয়ে।")
            elif 'm/s' in o:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)} m/s.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} মি./ছে. দিয়ে।")
            elif 'km/h' in o:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)} km/h.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} কি.মি./ঘ. দিয়ে।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {km(value)} km.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {km(value)} কি.মি. দিয়ে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
