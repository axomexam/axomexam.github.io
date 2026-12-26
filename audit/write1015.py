#!/usr/bin/env python3
"""Batch 1015: rebuild every boats-and-streams explanation from the row's own figures.

The working is recomputed from `_kind` and `_args` with exact fractions; the script refuses to write when a
recomputed value differs from the stored key.
"""
import json
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/boats-streams/question-001.json'


def same_value(val, key, unit):
    """True when two renderings carry the same quantity, however it is written."""
    res = key[:-len(unit)].strip() if unit else key
    try:
        if ':' in val or ':' in res:
            a1, a2 = [int(x) for x in val.split(':')]
            b1, b2 = [int(x) for x in res.split(':')]
            return a1 * b2 == b1 * a2
        return Fraction(val) == Fraction(res)
    except (ValueError, ZeroDivisionError):
        return False


def dec(v):
    """Render a fraction as a decimal when it terminates, so 81/5 reads as 16.2."""
    v = Fraction(v)
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    return str(v.numerator) if v.denominator == 1 else ('%.4f' % float(v)).rstrip('0').rstrip('.')


def fmt(v):
    v = Fraction(v)
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return dec(v)
    return '%d/%d' % (v.numerator, v.denominator)


def calc(kind, a):
    if kind == 'boat_down': return fmt(a[0] + a[1]), 'km/h'
    if kind == 'boat_up': return fmt(a[0] - a[1]), 'km/h'
    if kind == 'boat_still': return fmt(Fraction(a[0] + a[1], 2)), 'km/h'
    if kind == 'boat_stream': return fmt(Fraction(a[0] - a[1], 2)), 'km/h'
    if kind == 'boat_time_down': return fmt(Fraction(a[0], a[1])), 'hours'
    if kind == 'boat_time_up': return fmt(Fraction(a[0], a[1])), 'hours'
    if kind == 'boat_round': return fmt(Fraction(a[0], a[1]) + Fraction(a[0], a[2])), 'hours'
    if kind == 'boat_distance_round':
        return fmt(Fraction(a[0]) / (Fraction(1, a[1]) + Fraction(1, a[2]))), 'km'
    if kind == 'boat_ratio': return fmt(Fraction(a[2] * (a[0] + a[1]), a[0] - a[1])), 'km/h'
    if kind == 'boat_same_dist': return fmt(Fraction(a[2] * (a[0] + a[1]), a[1] - a[0])), 'km/h'
    if kind == 'boat_stream_times':
        return fmt(Fraction(a[0], 2) * (Fraction(1, a[1]) - Fraction(1, a[2]))), 'km/h'
    if kind == 'boat_from_times':
        return fmt(Fraction(a[0], 2) * (Fraction(1, a[1]) + Fraction(1, a[2]))), 'km/h'
    if kind == 'boat_time_diff':
        return fmt(Fraction(a[2], a[0] - a[1]) - Fraction(a[2], a[0] + a[1])), 'hours'
    if kind == 'boat_time_ratio':
        g = gcd(a[0] + a[1], a[0] - a[1])
        return '%d:%d' % ((a[0] + a[1]) // g, (a[0] - a[1]) // g), ''
    if kind == 'boat_distance_ratio':
        g = gcd(a[0] + a[1], a[0] - a[1])
        return '%d:%d' % ((a[0] + a[1]) // g, (a[0] - a[1]) // g), ''
    if kind == 'boat_avg': return fmt(Fraction(2 * a[0] * a[1], a[0] + a[1])), 'km/h'
    if kind == 'boat_from_down': return fmt(a[0] - a[1]), 'km/h'
    if kind == 'boat_stream_from_up': return fmt(a[0] - a[1]), 'km/h'
    if kind == 'boat_down_distance': return fmt((a[0] + a[1]) * a[2]), 'km'
    if kind == 'boat_meet': return fmt(Fraction(a[0], a[1] + a[2])), 'hours'
    raise SystemExit('unknown kind %s' % kind)


def prose(kind, a, key):
    if kind == 'boat_down':
        b, s = a
        return (('Downstream the stream pushes the boat, so the two speeds add.',
                 'Downstream speed = %d + %d = %d km/h.' % (b, s, b + s),
                 'Subtracting instead gives %d km/h, which is the upstream speed.' % (b - s),
                 '%d + %d = %d km/h' % (b, s, b + s)),
                ('সোঁতাই নাওখন আগবঢ়ায়, গতিকে দুয়োটা গতি যোগ হয়।',
                 'অনুকূল গতি = %d + %d = %d km/h।' % (b, s, b + s),
                 'বিয়োগ কৰিলে %d km/h হয়, যিটো প্ৰতিকূল গতি।' % (b - s),
                 '%d + %d = %d km/h' % (b, s, b + s)))
    if kind == 'boat_up':
        b, s = a
        return (('Upstream the stream fights the boat, so its speed is taken away.',
                 'Upstream speed = %d - %d = %d km/h.' % (b, s, b - s),
                 'Adding instead gives %d km/h, which is the downstream speed and not this one.' % (b + s),
                 '%d - %d = %d km/h' % (b, s, b - s)),
                ('প্ৰতিকূল দিশত সোঁতাই বাধা দিয়ে, গতিকে ইয়াৰ গতি বিয়োগ হয়।',
                 'প্ৰতিকূল গতি = %d - %d = %d km/h।' % (b, s, b - s),
                 'যোগ কৰিলে %d km/h হয়, যিটো অনুকূল গতি, এইটো নহয়।' % (b + s),
                 '%d - %d = %d km/h' % (b, s, b - s)))
    if kind == 'boat_still':
        d, u = a; half = Fraction(d + u, 2)
        return (('Still-water speed is the mean of the two speeds, because the stream is added once and taken once.',
                 'Still-water speed = (%d + %d) / 2 = %s km/h.' % (d, u, fmt(half)),
                 'Halving the difference, (%d - %d) / 2 = %s, gives the stream and not the boat.' % (d, u, fmt(Fraction(d - u, 2))),
                 '(%d + %d) / 2 = %s km/h' % (d, u, fmt(half))),
                ('স্থিৰ পানীৰ গতি দুয়োটা গতিৰ মাজৰ মান, কাৰণ সোঁত এটা বাৰ যোগ আৰু এটা বাৰ বিয়োগ হয়।',
                 'স্থিৰ পানীৰ গতি = (%d + %d) / 2 = %s km/h।' % (d, u, fmt(half)),
                 'পাৰ্থক্যৰ আধা ললে (%d - %d) / 2 = %s হয়, যিটো সোঁতৰ গতি, নাৱৰ নহয়।' % (d, u, fmt(Fraction(d - u, 2))),
                 '(%d + %d) / 2 = %s km/h' % (d, u, fmt(half))))
    if kind == 'boat_stream':
        d, u = a; half = Fraction(d - u, 2)
        return (('The stream appears twice in the two speeds, once added and once taken, so half the difference is the stream.',
                 'Stream speed = (%d - %d) / 2 = %s km/h.' % (d, u, fmt(half)),
                 'Halving the sum, (%d + %d) / 2 = %s, gives the boat in still water.' % (d, u, fmt(Fraction(d + u, 2))),
                 '(%d - %d) / 2 = %s km/h' % (d, u, fmt(half))),
                ('দুয়োটা গতিত সোঁত দুবাৰ আছে, এবাৰ যোগ আৰু এবাৰ বিয়োগ, গতিকে পাৰ্থক্যৰ আধাই সোঁত।',
                 'সোঁতৰ গতি = (%d - %d) / 2 = %s km/h।' % (d, u, fmt(half)),
                 'যোগফলৰ আধা ললে (%d + %d) / 2 = %s হয়, যিটো স্থিৰ পানীত নাৱৰ গতি।' % (d, u, fmt(Fraction(d + u, 2))),
                 '(%d - %d) / 2 = %s km/h' % (d, u, fmt(half))))
    if kind in ('boat_time_down', 'boat_time_up'):
        dist, spd = a; t = Fraction(dist, spd)
        word = 'downstream' if kind == 'boat_time_down' else 'upstream'
        return (('Time is distance divided by the speed already worked out for that direction.',
                 'The %s speed is %d km/h, so time = %d / %d = %s hours.' % (word, spd, dist, spd, fmt(t)),
                 'Multiplying distance by speed instead of dividing would give a figure in km2 per hour, which is not a time.',
                 '%d / %d = %s hours' % (dist, spd, fmt(t))),
                ('সময় = দুৰত্ব ÷ সেই দিশৰ গতি।',
                 '%s দিশৰ গতি %d km/h, গতিকে সময় = %d / %d = %s ঘণ্টা।' % (
                     'অনুকূল' if kind == 'boat_time_down' else 'প্ৰতিকূল', spd, dist, spd, fmt(t)),
                 'হৰণৰ সলনি দুৰত্বক গতিৰে পূৰণ কৰিলে সময় নহয়, বেলেগ ৰাশি হয়।',
                 '%d / %d = %s ঘণ্টা' % (dist, spd, fmt(t))))
    if kind == 'boat_round':
        dist, d, u = a; t = Fraction(dist, d) + Fraction(dist, u)
        return (('Each leg is timed separately, because the stream helps on one and holds back on the other.',
                 'Downstream %d / %d = %s hours and upstream %d / %d = %s hours, so the total is %s hours.'
                 % (dist, d, fmt(Fraction(dist, d)), dist, u, fmt(Fraction(dist, u)), fmt(t)),
                 'Using the still-water speed for both legs would hide the difference the stream makes.',
                 '%d / %d + %d / %d = %s hours' % (dist, d, dist, u, fmt(t))),
                ('প্ৰতিটো ভাগ বেলেগে সময় লয়, কাৰণ সোঁতে এফালে সহায় আৰু আনফালে বাধা দিয়ে।',
                 'অনুকূল %d / %d = %s ঘণ্টা আৰু প্ৰতিকূল %d / %d = %s ঘণ্টা, গতিকে মুঠ %s ঘণ্টা।'
                 % (dist, d, fmt(Fraction(dist, d)), dist, u, fmt(Fraction(dist, u)), fmt(t)),
                 'দুয়োফালে স্থিৰ পানীৰ গতি ললে সোঁতে কৰা পাৰ্থক্যটো লুকাই যায়।',
                 '%d / %d + %d / %d = %s ঘণ্টা' % (dist, d, dist, u, fmt(t))))
    if kind == 'boat_distance_round':
        t, d, u = a; r = Fraction(t) / (Fraction(1, d) + Fraction(1, u))
        return (('The two timings add to the given total, and both cover the same unknown distance.',
                 'Distance = %d / (1/%d + 1/%d) = %s km.' % (t, d, u, fmt(r)),
                 'Taking the average of the two speeds and multiplying by %d hours ignores that the legs are the same length.' % t,
                 '%d / (1/%d + 1/%d) = %s km' % (t, d, u, fmt(r))),
                ('দুয়োটা সময় যোগ কৰিলে দিয়া মুঠ হয়, আৰু দুয়োফালে একেই অজ্ঞাত দুৰত্ব।',
                 'দুৰত্ব = %d / (1/%d + 1/%d) = %s km।' % (t, d, u, fmt(r)),
                 'দুয়োটা গতিৰ গড় লৈ %d ঘণ্টাৰে পূৰণ কৰিলে ভাগ দুটা সমান দীঘৰ বুলি পাহৰি যায়।' % t,
                 '%d / (1/%d + 1/%d) = %s km' % (t, d, u, fmt(r))))
    if kind == 'boat_ratio':
        r1, r2, s = a; r = Fraction(s * (r1 + r2), r1 - r2)
        return (('The two speeds differ by twice the stream, and their ratio gives the size of one part.',
                 'Boat = %d x (%d + %d) / (%d - %d) = %s km/h.' % (s, r1, r2, r1, r2, fmt(r)),
                 'Using the ratio the other way up gives %s km/h and puts the boat below the stream.' % fmt(Fraction(s * (r1 + r2), abs(r1 - r2)) if r1 != r2 else 0),
                 '%d x (%d + %d) / (%d - %d) = %s km/h' % (s, r1, r2, r1, r2, fmt(r))),
                ('দুয়োটা গতিৰ পাৰ্থক্য সোঁতৰ দুগুণ, আৰু অনুপাতে এভাগৰ মান দিয়ে।',
                 'নাৱ = %d x (%d + %d) / (%d - %d) = %s km/h।' % (s, r1, r2, r1, r2, fmt(r)),
                 'অনুপাতটো ওলোটাকৈ ললে আন মান আহে আৰু নাৱ সোঁততকৈ সৰু হৈ পৰে।',
                 '%d x (%d + %d) / (%d - %d) = %s km/h' % (s, r1, r2, r1, r2, fmt(r))))
    if kind == 'boat_same_dist':
        td, tu, s = a; r = Fraction(s * (td + tu), tu - td)
        return (('The same distance is covered in more time upstream, and the stream explains the whole gap.',
                 'Boat = %d x (%d + %d) / (%d - %d) = %s km/h.' % (s, td, tu, tu, td, fmt(r)),
                 'Adding the times in the denominator instead of subtracting loses the stream altogether.',
                 '%d x (%d + %d) / (%d - %d) = %s km/h' % (s, td, tu, tu, td, fmt(r))),
                ('একেই দুৰত্ব প্ৰতিকূল দিশত বেছি সময়ত হয়, আৰু গোটেই ব্যৱধান সোঁতে ব্যাখ্যা কৰে।',
                 'নাৱ = %d x (%d + %d) / (%d - %d) = %s km/h।' % (s, td, tu, tu, td, fmt(r)),
                 'হৰত সময়বোৰ বিয়োগ নকৰি যোগ কৰিলে সোঁতৰ ভূমিকাই হেৰায়।',
                 '%d x (%d + %d) / (%d - %d) = %s km/h' % (s, td, tu, tu, td, fmt(r))))
    if kind in ('boat_stream_times', 'boat_from_times'):
        dist, td, tu = a
        dsp, usp = Fraction(dist, td), Fraction(dist, tu)
        if kind == 'boat_stream_times':
            r = (dsp - usp) / 2
            lead = 'The two legs give the two speeds directly, and half their difference is the stream.'
            work = 'Downstream %d / %d = %s km/h, upstream %d / %d = %s km/h, so the stream is half the difference, %s km/h.' % (
                dist, td, fmt(dsp), dist, tu, fmt(usp), fmt(r))
            slip = 'Half the sum would give the boat instead, %s km/h.' % fmt((dsp + usp) / 2)
            lead_as = 'দুয়োফালে পোনে পোনে দুয়োটা গতি দিয়ে, আৰু পাৰ্থক্যৰ আধাই সোঁত।'
            work_as = 'অনুকূল %d / %d = %s km/h, প্ৰতিকূল %d / %d = %s km/h, গতিকে সোঁত পাৰ্থক্যৰ আধা, %s km/h।' % (
                dist, td, fmt(dsp), dist, tu, fmt(usp), fmt(r))
            slip_as = 'যোগফলৰ আধা ললে নাৱ পোৱা যায়, %s km/h।' % fmt((dsp + usp) / 2)
        else:
            r = (dsp + usp) / 2
            lead = 'Half the sum of the two speeds is the boat, because the stream cancels between them.'
            work = 'Downstream %d / %d = %s km/h, upstream %d / %d = %s km/h, so the boat is %s km/h.' % (
                dist, td, fmt(dsp), dist, tu, fmt(usp), fmt(r))
            slip = 'Half the difference would give the stream instead, %s km/h.' % fmt((dsp - usp) / 2)
            lead_as = 'দুয়োটা গতিৰ যোগফলৰ আধা নাৱ, কাৰণ সোঁত দুয়োফালে কটা যায়।'
            work_as = 'অনুকূল %d / %d = %s km/h, প্ৰতিকূল %d / %d = %s km/h, গতিকে নাৱ %s km/h।' % (
                dist, td, fmt(dsp), dist, tu, fmt(usp), fmt(r))
            slip_as = 'পাৰ্থক্যৰ আধা ললে সোঁত পোৱা যায়, %s km/h।' % fmt((dsp - usp) / 2)
        return ((lead, work, slip, '%s km/h' % fmt(r)),
                (lead_as, work_as, slip_as, '%s km/h' % fmt(r)))
    if kind == 'boat_time_diff':
        b, s, dist = a
        t1, t2 = Fraction(dist, b - s), Fraction(dist, b + s)
        r = t1 - t2
        return (('The upstream leg is slower, so the extra time is the difference of the two legs.',
                 'Upstream %d / %d = %s hours and downstream %d / %d = %s hours, so the difference is %s hours.'
                 % (dist, b - s, fmt(t1), dist, b + s, fmt(t2), fmt(r)),
                 'Adding the two legs would give the whole journey time and not the extra time asked for.',
                 '%s - %s = %s hours' % (fmt(t1), fmt(t2), fmt(r))),
                ('প্ৰতিকূল ভাগ লেহেম, গতিকে বেছি সময় দুয়ো ভাগৰ পাৰ্থক্য।',
                 'প্ৰতিকূল %d / %d = %s ঘণ্টা আৰু অনুকূল %d / %d = %s ঘণ্টা, গতিকে পাৰ্থক্য %s ঘণ্টা।'
                 % (dist, b - s, fmt(t1), dist, b + s, fmt(t2), fmt(r)),
                 'দুয়ো ভাগ যোগ কৰিলে গোটেই যাত্ৰাৰ সময় পোৱা যায়, সোধা বেছি সময় নহয়।',
                 '%s - %s = %s ঘণ্টা' % (fmt(t1), fmt(t2), fmt(r))))
    if kind == 'boat_time_ratio':
        b, s = a
        d1, d2 = b + s, b - s
        g = gcd(d1, d2)
        return (('For the same distance, time runs the other way to speed, so the ratio flips.',
                 'Time ratio = (%d + %d) : (%d - %d) = %d : %d = %d : %d.' % (b, s, b, s, d1, d2, d1 // g, d2 // g),
                 'Writing %d : %d would give the speed ratio the other way and not the time ratio.' % (b, s),
                 '%d : %d = %d : %d' % (d1, d2, d1 // g, d2 // g)),
                ('একেই দুৰত্বত সময় গতিৰ ওলোটা চলে, গতিকে অনুপাতটো ওলটি যায়।',
                 'সময়ৰ অনুপাত = (%d + %d) : (%d - %d) = %d : %d = %d : %d।' % (b, s, b, s, d1, d2, d1 // g, d2 // g),
                 '%d : %d লিখিলে গতিৰ অনুপাতহে ওলোটাকৈ দিয়া হয়।' % (b, s),
                 '%d : %d = %d : %d' % (d1, d2, d1 // g, d2 // g)))
    if kind == 'boat_distance_ratio':
        d, u = a
        d1, d2 = d + u, d - u
        g = gcd(d1, d2)
        return (('Distances covered in the same time are in the ratio of the speeds.',
                 'Boat : stream = (%d + %d) : (%d - %d) = %d : %d = %d : %d.' % (d, u, d, u, d1, d2, d1 // g, d2 // g),
                 'Giving %d : %d answers the two speeds themselves, not the boat against the stream.' % (d, u),
                 '%d : %d = %d : %d' % (d1, d2, d1 // g, d2 // g)),
                ('একেই সময়ত যোৱা দুৰত্ব গতিৰ অনুপাতত থাকে।',
                 'নাৱ : সোঁত = (%d + %d) : (%d - %d) = %d : %d = %d : %d।' % (d, u, d, u, d1, d2, d1 // g, d2 // g),
                 '%d : %d দিলে গতিৰ অনুপাতহে দিয়া হয়, নাৱ আৰু সোঁতৰ নহয়।' % (d, u),
                 '%d : %d = %d : %d' % (d1, d2, d1 // g, d2 // g)))
    if kind == 'boat_avg':
        d, u = a; r = Fraction(2 * d * u, d + u)
        return (('Equal distances at two speeds give the harmonic mean, not the ordinary average.',
                 'Average speed = 2 x %d x %d / (%d + %d) = %s km/h.' % (d, u, d, u, fmt(r)),
                 'The plain average (%d + %d) / 2 = %s km/h is higher, because more time is spent at the slow speed.'
                 % (d, u, fmt(Fraction(d + u, 2))),
                 '2 x %d x %d / (%d + %d) = %s km/h' % (d, u, d, u, fmt(r))),
                ('সমান দুৰত্বত দুটা গতিৰ বাবে সুষম মাধ্য লাগে, সাধাৰণ গড় নহয়।',
                 'মাধ্য গতি = 2 x %d x %d / (%d + %d) = %s km/h।' % (d, u, d, u, fmt(r)),
                 'সাধাৰণ গড় (%d + %d) / 2 = %s km/h বেছি, কাৰণ লেহেম গতিত বেছি সময় যায়।'
                 % (d, u, fmt(Fraction(d + u, 2))),
                 '2 x %d x %d / (%d + %d) = %s km/h' % (d, u, d, u, fmt(r))))
    if kind == 'boat_from_down':
        d, s = a
        return (('The downstream speed is the boat plus the stream, so the stream comes off again.',
                 'Boat speed = %d - %d = %d km/h.' % (d, s, d - s),
                 'Adding the stream gives %d km/h, which would count the stream twice.' % (d + s),
                 '%d - %d = %d km/h' % (d, s, d - s)),
                ('অনুকূল গতি = নাৱ + সোঁত, গতিকে সোঁত পুনৰ বিয়োগ হয়।',
                 'নাৱৰ গতি = %d - %d = %d km/h।' % (d, s, d - s),
                 'সোঁত যোগ কৰিলে %d km/h হয়, তেতিয়া সোঁত দুবাৰ গণা হয়।' % (d + s),
                 '%d - %d = %d km/h' % (d, s, d - s)))
    if kind == 'boat_stream_from_up':
        b, u = a
        return (('The upstream speed is the boat minus the stream, so the stream is what is missing.',
                 'Stream speed = %d - %d = %d km/h.' % (b, u, b - u),
                 'Adding gives %d km/h, which would be the downstream speed instead.' % (b + u),
                 '%d - %d = %d km/h' % (b, u, b - u)),
                ('প্ৰতিকূল গতি = নাৱ - সোঁত, গতিকে সোঁতেই বাকী থকা অংশ।',
                 'সোঁতৰ গতি = %d - %d = %d km/h।' % (b, u, b - u),
                 'যোগ কৰিলে %d km/h হয়, যিটো অনুকূল গতি হ’ব।' % (b + u),
                 '%d - %d = %d km/h' % (b, u, b - u)))
    if kind == 'boat_down_distance':
        b, s, t = a
        return (('First work out the downstream speed, then multiply it by the hours travelled.',
                 'Downstream speed = %d + %d = %d km/h, so distance = %d x %d = %d km.' % (b, s, b + s, b + s, t, (b + s) * t),
                 'Using the still-water speed alone gives %d km and leaves the stream out.' % (b * t),
                 '(%d + %d) x %d = %d km' % (b, s, t, (b + s) * t)),
                ('প্ৰথমে অনুকূল গতি উলিয়াই লোৱা ঘণ্টাৰে পূৰণ কৰা হয়।',
                 'অনুকূল গতি = %d + %d = %d km/h, গতিকে দুৰত্ব = %d x %d = %d km।' % (b, s, b + s, b + s, t, (b + s) * t),
                 'কেৱল স্থিৰ পানীৰ গতি ললে %d km হয়, সোঁত বাদ পৰে।' % (b * t),
                 '(%d + %d) x %d = %d km' % (b, s, t, (b + s) * t)))
    if kind == 'boat_meet':
        L, b1, b2 = a
        return (('Rowing towards each other, the stream adds to one boat and takes from the other, so it cancels.',
                 'They close the gap at %d + %d = %d km/h, so time = %d / %d = %d hours.' % (b1, b2, b1 + b2, L, b1 + b2, L // (b1 + b2)),
                 'Taking the difference of the speeds would make them drift apart instead of closing in.',
                 '%d / (%d + %d) = %d hours' % (L, b1, b2, L // (b1 + b2))),
                ('দুয়োফালৰ পৰা ওচৰ চাপি আহিলে সোঁত এখনেৰ বাবে যোগ আৰু আনখনৰ বাবে বিয়োগ, গতিকে কটা যায়।',
                 'দুয়োখন %d + %d = %d km/h ৰে ওচৰ চাপে, গতিকে সময় = %d / %d = %d ঘণ্টা।' % (b1, b2, b1 + b2, L, b1 + b2, L // (b1 + b2)),
                 'গতিৰ পাৰ্থক্য ললে দুয়োখন আঁতৰি যোৱাৰ দৰে হয়, ওচৰ চপাৰ বিপৰীত।',
                 '%d / (%d + %d) = %d ঘণ্টা' % (L, b1, b2, L // (b1 + b2))))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    short, mismatch = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        val, unit = calc(q['_kind'], q['_args'])
        want = ('%s %s' % (val, unit)).strip()
        if key != want:
            if not same_value(val, key, unit):
                mismatch.append((i, key, want))
                continue
        (l_en, w_en, s_en, c_en), (l_as, w_as, s_as, c_as) = prose(q['_kind'], q['_args'], key)
        en = '%s %s %s Check: "%s".' % (l_en, w_en, s_en, c_en)
        asm = '%s %s %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            l_as, w_as, s_as, c_as)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            short.append((i, len(en.split()), len(asm.split())))
    if mismatch:
        raise SystemExit('key mismatch %s' % mismatch[:5])
    render.save(F, qs)
    print('written', len(qs), 'short', short[:6])


if __name__ == '__main__':
    main()
