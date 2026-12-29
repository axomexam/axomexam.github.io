#!/usr/bin/env python3
"""Batch 1276, RRB NTPC boats and streams: recompute all 80 keys, rewrite every explanation, translate the options.

All 80 keys stood. Downstream is boat plus stream and upstream is boat minus stream, so the boat is half the sum of the
two speeds and the stream is half their difference; every row is that pair of facts, a division by the resulting speed, or
an equation between a downstream leg and an upstream leg. Seventy-seven option rows carried the English text in the
Assamese slot and now carry an Assamese reading.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1276 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/boats-streams/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
AS_KIND = {'downstream': 'সোঁতৰ দিশত', 'upstream': 'সোঁতৰ বিপৰীতে'}


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        return f'{float(value):.2f}'.rstrip('0').rstrip('.')
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def ratio_str(value):
    value = Fraction(value)
    if value.denominator == 1:
        return f'{value.numerator} : 1'
    return f'{value.numerator} : {value.denominator}'


def t_hours(value):
    return f'{n(value)} hours'


def t_hours_as(value):
    return f'{n(value)} ঘণ্টা'


def working(tag, x, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'speed_from_both':
        sign = '+' if x['kind'] == 'downstream' else '−'
        return (f"The boat at {n(x['b'])} km/h with the stream {sign} {n(x['s'])} km/h gives {n(value)} km/h.",
                f"নাও {n(x['b'])} কি.মি./ঘ. ৰ লগত সোঁত {sign} {n(x['s'])} কি.মি./ঘ. লৈ {n(value)} কি.মি./ঘ. হয়।")
    if tag == 'still_from_both':
        return (f"The still-water speed is half the sum of the two: ({n(x['d'])} + {n(x['u'])}) ÷ 2 = {n(value)} km/h.",
                f"স্থিৰ পানীৰ গতি দুয়োৰ যোগফলৰ আধা: ({n(x['d'])} + {n(x['u'])}) ÷ 2 = {n(value)} কি.মি./ঘ.।")
    if tag == 'stream_from_both':
        return (f"The stream is half the gap between the two: ({n(x['d'])} − {n(x['u'])}) ÷ 2 = {n(value)} km/h.",
                f"সোঁতৰ গতি দুয়োৰ পাৰ্থক্যৰ আধা: ({n(x['d'])} − {n(x['u'])}) ÷ 2 = {n(value)} কি.মি./ঘ.।")
    if tag == 'ratio_speeds':
        return (f"The same distance in {n(x['t1'])} and {n(x['t2'])} hours gives speeds in the inverse ratio, {n(x['t2'])} : "
                f"{n(x['t1'])}, which is {ratio_str(value)}.",
                f"একে দূৰত্ব {n(x['t1'])} আৰু {n(x['t2'])} ঘণ্টাত হ'লে গতি ওলোটা অনুপাতত, {n(x['t2'])} : {n(x['t1'])} = "
                f"{n(value)}।")
    if tag == 'ratio_boat_stream':
        return (f"The two landing times give (b + s)/(b − s) = {n(x['t2'])}/{n(x['t1'])}, which on solving reads b : s = "
                f"({n(x['t1'])} + {n(x['t2'])}) : ({n(x['t2'])} − {n(x['t1'])}) = {n(value)} : 1.",
                f"দুয়ো সময়ে (b + s)/(b − s) = {n(x['t2'])}/{n(x['t1'])} দিয়ে, সমাধান কৰিলে b : s = "
                f"({n(x['t1'])} + {n(x['t2'])}) : ({n(x['t2'])} − {n(x['t1'])}) = {ratio_str(value)}।")
    if tag == 'speed_from_time':
        return (f"{n(x['dist'])} km in {t_hours(x['t'])} is {n(x['dist'])} ÷ {n(x['t'])} = {n(value)} km/h for that direction.",
                f"{n(x['dist'])} কি.মি. {t_hours_as(x['t'])} ত হ'লে গতি {n(x['dist'])} ÷ {n(x['t'])} = {n(value)} কি.মি./ঘ.।")
    if tag == 'still_from_leg':
        sign = '−' if x['kind'] == 'downstream' else '+'
        other = 'সোঁত যোগ কৰি' if x['kind'] == 'downstream' else 'সোঁত বিয়োগ কৰি'
        return (f"The leg gives {n(x['v'])} km/h, and the still-water speed is that {sign} the stream: {n(x['v'])} {sign} "
                f"{n(x['s'])} = {n(value)} km/h.",
                f"ভাগটোৱে {n(x['v'])} কি.মি./ঘ. দিয়ে, আৰু স্থিৰ পানীৰ গতি {other} পোৱা যায়: {n(x['v'])} {sign} "
                f"{n(x['s'])} = {n(value)} কি.মি./ঘ.।")
    if tag == 'chain_time':
        leg = x['dist'] / x['t']
        second = x['b'] + x['s'] if x['kind2'] == 'downstream' else x['b'] - x['s']
        return (f"The first leg runs at {n(leg)} km/h, so the boat is {n(x['b'])} km/h and the {x['kind2']} speed is "
                 f"{n(second)} km/h, making the second leg {t_hours(value)}.",
                 f"প্ৰথম ভাগৰ গতি {n(leg)} কি.মি./ঘ., গতিকে নাও {n(x['b'])} কি.মি./ঘ. আৰু {AS_KIND[x['kind2']]} গতি "
                 f"{n(second)} কি.মি./ঘ., সেয়া {t_hours_as(value)}।")
    if tag == 'time_from_both':
        v = x['b'] + x['s'] if x['kind'] == 'downstream' else x['b'] - x['s']
        return (f"The {x['kind']} speed is {n(x['b'])} {'+' if x['kind'] == 'downstream' else '−'} {n(x['s'])} = {n(v)} km/h, so "
                f"{n(x['dist'])} km takes {n(x['dist'])} ÷ {n(v)} = {t_hours(value)}.",
                f"{AS_KIND[x['kind']]} গতি {n(v)} কি.মি./ঘ., গতিকে {n(x['dist'])} কি.মি.ৰ বাবে {n(x['dist'])} ÷ {n(v)} = "
                f"{t_hours_as(value)} লাগে।")
    if tag == 'round_trip':
        d = x['b'] + x['s']
        u = x['b'] - x['s']
        return (f"The two legs take {n(x['d1'])}/{n(d)} and {n(x['d2'])}/{n(u)} hours, which add to {t_hours(value)}.",
                f"দুয়ো ভাগে {n(x['d1'])}/{n(d)} আৰু {n(x['d2'])}/{n(u)} ঘণ্টা লাগে, যোগফল {t_hours_as(value)}।")
    if tag == 'trip_from_both':
        return (f"At {n(x['d'])} km/h down and {n(x['u'])} km/h up the legs take {n(x['d1'] / x['d'])} and {n(x['d2'] / x['u'])} "
                f"hours, adding to {t_hours(value)}.",
                f"সোঁতৰ দিশত {n(x['d'])} আৰু বিপৰীতে {n(x['u'])} কি.মি./ঘ. হ'লে ভাগ দুটাত {n(x['d1'] / x['d'])} আৰু "
                f"{n(x['d2'] / x['u'])} ঘণ্টা লাগে, যোগফল {t_hours_as(value)}।")
    if tag == 'same_time':
        return (f"The two legs take the same time, so {n(x['d1'])}/(b + {n(x['s'])}) = {n(x['d2'])}/(b − {n(x['s'])}), which "
                f"gives b = {n(x['s'])} × ({n(x['d1'])} + {n(x['d2'])}) / ({n(x['d1'])} − {n(x['d2'])}) = {n(value)} km/h.",
                f"দুয়ো ভাগে একে সময় লাগে, গতিকে {n(x['d1'])}/(b + {n(x['s'])}) = {n(x['d2'])}/(b − {n(x['s'])}), যাৰ পৰা "
                f"b = {n(value)} কি.মি./ঘ.।")
    if tag == 'round_trip_unknown':
        return (f"The two legs use {t_hours(x['t'])} in all, so {n(x['d1'])}/(b + {n(x['s'])}) + {n(x['d2'])}/(b − {n(x['s'])}) = "
                f"{n(x['t'])}, and b = {n(value)} km/h.",
                f"দুয়ো ভাগ লগে {t_hours_as(x['t'])} লয়, গতিকে {n(x['d1'])}/(b + {n(x['s'])}) + {n(x['d2'])}/(b − "
                f"{n(x['s'])}) = {n(x['t'])}, আৰু b = {n(value)} কি.মি./ঘ.।")
    if tag == 'stream_from_times':
        return (f"The legs run at {n(x['d'])} and {n(x['u'])} km/h, so the stream is half their gap: ({n(x['d'])} − {n(x['u'])}) "
                f"÷ 2 = {n(value)} km/h.",
                f"ভাগ দুটো {n(x['d'])} আৰু {n(x['u'])} কি.মি./ঘ. ত, গতিকে সোঁত পাৰ্থক্যৰ আধা: ({n(x['d'])} − {n(x['u'])}) ÷ 2 "
                f"= {n(value)} কি.মি./ঘ.।")
    if tag == 'still_from_times':
        return (f"The legs run at {n(x['d'])} and {n(x['u'])} km/h, so the boat is their mean: ({n(x['d'])} + {n(x['u'])}) ÷ 2 = "
                f"{n(value)} km/h.",
                f"ভাগ দুটো {n(x['d'])} আৰু {n(x['u'])} কি.মি./ঘ. ত, গতিকে নাও মধ্যমান: ({n(x['d'])} + {n(x['u'])}) ÷ 2 = "
                f"{n(value)} কি.মি./ঘ.।")
    raise SystemExit(f'no working for tag {tag}')


AS_UNITS = [
    (r'km/h', 'কি.মি./ঘ.'),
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
    base = '/tmp/b1276.json' if os.path.exists('/tmp/b1276.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value)
        rule_en = ('Downstream the stream helps and upstream it holds the boat back, so downstream is boat plus stream and '
                   'upstream is boat minus stream; adding gives twice the boat and subtracting gives twice the stream.')
        rule_as = ('সোঁতৰ দিশত সোঁতে সহায় কৰে আৰু বিপৰীতে বাধা দিয়ে, গতিকে সোঁতৰ দিশ = নাও + সোঁত, বিপৰীত = নাও − সোঁত; '
                   'যোগ কৰিলে নাওৰ দুগুণ, বিয়োগ কৰিলে সোঁতৰ দুগুণ পোৱা যায়।')
        if tag in ('speed_from_time',):
            rule_en = ('A distance over a time is the speed along the water, which is already the downstream or upstream '
                       'speed and must not be mixed up with the still-water speed.')
            rule_as = ('দূৰত্ব ÷ সময় = পানীৰ লগত গতি, যি নিজেই সোঁতৰ দিশ বা বিপৰীত গতি, স্থিৰ পানীৰ গতিৰ লগত মিলাব নালাগে।')
        if tag in ('ratio_speeds', 'ratio_boat_stream'):
            rule_en = ('For one distance the time and the speed are inversely proportional, so a pair of times can be read '
                       'as a pair of speeds the other way round.')
            rule_as = ('একে দূৰত্বত সময় আৰু গতি ওলোটা অনুপাতত, গতিকে সময়ৰ যোৰকেইটাক ওলোটা কৰি গতিৰ যোৰ পোৱা যায়।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            elif ':' in o:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} দিয়ে।")
            elif 'hour' in o:
                en.append(f"'{o}' is not the answer: the working above gives {t_hours(value)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {t_hours_as(value)} দিয়ে।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)} km/h.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} কি.মি./ঘ. দিয়ে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
