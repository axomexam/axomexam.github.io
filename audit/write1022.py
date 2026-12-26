#!/usr/bin/env python3
"""Batch 1022: rebuild every pipes and cisterns explanation, and repair three broken scenarios.

Two tanks asked when both are full but the key was total water over total rate, which no separate tank obeys;
one alternate-hour row assumed the average rate although the tank does not fill at a cycle boundary; and the
capacity rows carried improper fractions as options.
"""
import json
import re
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/pipes-cisterns/question-001.json'
FRAC = re.compile(r'^(\d+)/(\d+)$')


def num(text):
    text = text.replace('%', '').replace(',', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return Fraction(int(a), int(b))
    if '/' in text:
        a, b = text.split('/')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % float(v)).rstrip('0').rstrip('.')


def rate(*times):
    return sum(Fraction(1, t) for t in times)


def alternate(a, b):
    """Time when two pipes run one hour each in turn, starting with the faster one."""
    cycle = Fraction(1, a) + Fraction(1, b)
    pairs = 1 // cycle
    used = Fraction(0)
    hours = 0
    while used + Fraction(1, a) < 1:
        used += Fraction(1, a)
        hours += 1
        if used >= 1:
            break
        if used + Fraction(1, b) >= 1:
            need = 1 - used
            hours += need / Fraction(1, b)
            used = 1
            break
        used += Fraction(1, b)
        hours += 1
    if used < 1:
        need = 1 - used
        hours += need / Fraction(1, a)
    return Fraction(hours), cycle, pairs


def calc(kind, a):
    if kind == 'pipe_empty':
        return 1 / (Fraction(1, a[0]) - Fraction(1, a[1]))
    if kind == 'pipe_fill_together':
        return 1 / rate(*a)
    if kind == 'pipe_three_fill':
        return 1 / rate(*a)
    if kind == 'pipe_two_fill_one_drain':
        return 1 / (rate(a[0], a[1]) - Fraction(1, a[2]))
    if kind == 'pipe_remaining':
        first, second, used = a
        filled = Fraction(used, first)
        return used + (1 - filled) / rate(first, second)
    if kind == 'pipe_leave':
        first, second, used = a
        filled = used * rate(first, second)
        return used + (1 - filled) / Fraction(1, second)
    if kind == 'pipe_capacity':
        total, per_min = a
        return Fraction(total, per_min)
    if kind == 'pipe_efficiency':
        factor, together = a
        return Fraction(together * (factor + 1), factor)
    if kind == 'pipe_half':
        return Fraction(a[0], 2)
    if kind == 'pipe_two_drains':
        return 1 / (Fraction(1, a[0]) - Fraction(1, a[1]) - Fraction(1, a[2]))
    if kind == 'pipe_percent':
        return Fraction(a[1] * 100, a[0])
    if kind == 'pipe_ratio':
        return Fraction(a[1], a[0])
    if kind == 'pipe_alternate':
        return alternate(a[0], a[1])[0]
    if kind == 'pipe_waste':
        return 1 / (Fraction(1, a[0]) - Fraction(1, a[1]))
    if kind == 'pipe_open_close':
        first, second, used = a
        net = used * (Fraction(1, first) - Fraction(1, second))
        return used + (1 - net) * first
    if kind == 'pipe_three_half':
        return Fraction(1, 2) / rate(*a)
    if kind == 'pipe_two_tanks':
        first_l, second_l, first_r, second_r = a
        return max(Fraction(first_l, first_r), Fraction(second_l, second_r))
    if kind == 'pipe_time_diff':
        gap, together = a
        # 1/(b-gap) + 1/b = 1/together  ->  b^2 - (2t+gap) b + t*gap = 0
        gap, together = Fraction(str(gap)), Fraction(str(together))
        disc = (2 * together + gap) ** 2 - 4 * together * gap
        root = Fraction(float(disc) ** 0.5).limit_denominator(10 ** 4)
        return ((2 * together + gap) + root) / 2
    if kind == 'pipe_rate':
        total, minutes = a
        return Fraction(total, minutes)
    if kind == 'pipe_three_quarter':
        return Fraction(3 * a[0], 4)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    if kind == 'pipe_empty':
        f, e = a
        v = 1 / (Fraction(1, f) - Fraction(1, e))
        return ('A filling pipe adds a rate and an emptying pipe takes one away, so the rates are subtracted.',
                'ভৰোৱা পাইপৰ হাৰ যোগ হয় আৰু খালী কৰা পাইপৰ হাৰ বিয়োগ হয়, গতিকে হাৰবোৰ বিয়োগ কৰা হয়।',
                '1/%d - 1/%d = %s; 1 / %s = %s hours' % (
                    f, e, show(Fraction(1, f) - Fraction(1, e)),
                    show(Fraction(1, f) - Fraction(1, e)), show(v)),
                'Adding the two rates (%s) would fill the tank faster than the filling pipe alone could.' % show(
                    Fraction(1, f) + Fraction(1, e)),
                'দুয়োটা হাৰ যোগ কৰিলে (%s) ভৰোৱা পাইপ অকলেই কৰাতকৈও সোনকালে ভৰি যাব।' % show(
                    Fraction(1, f) + Fraction(1, e)),
                '%s x (%s) = 1' % (show(v), show(Fraction(1, f) - Fraction(1, e))))
    if kind == 'pipe_fill_together':
        t1, t2 = a
        v = 1 / rate(t1, t2)
        return ('Pipes working together add their one-hour shares, and the total share gives the time.',
                'একেলগে কাম কৰা পাইপৰ এক ঘণ্টাৰ ভাগ যোগ হয়, আৰু মুঠ ভাগে সময় দিয়ে।',
                '1/%d + 1/%d = %s; 1 / %s = %s hours' % (
                    t1, t2, show(Fraction(1, t1) + Fraction(1, t2)),
                    show(Fraction(1, t1) + Fraction(1, t2)), show(v)),
                'Halving the shorter time (%s) assumes the second pipe adds nothing.' % show(Fraction(t1, 2)),
                'চুটি সময়ৰ আধা (%s) ললে দ্বিতীয় পাইপে একো যোগ নকৰে বুলি ধৰা হয়।' % show(Fraction(t1, 2)),
                '%s x (%s) = 1' % (show(v), show(Fraction(1, t1) + Fraction(1, t2))))
    if kind == 'pipe_three_fill':
        t1, t2, t3 = a
        v = 1 / rate(t1, t2, t3)
        return ('Three shares are added the same way, and the sum must reach a whole tank.',
                'তিনিটা ভাগও একেইদৰে যোগ হয়, আৰু যোগফলে এটা পূৰ্ণ টেংক হব লাগে।',
                '1/%d + 1/%d + 1/%d = %s; 1 / %s = %s hours' % (
                    t1, t2, t3, show(rate(t1, t2, t3)), show(rate(t1, t2, t3)), show(v)),
                'Using only the two faster pipes (%s) would leave the third pipe idle.' % show(
                    1 / rate(t1, t2)),
                'কেৱল দুটা দ্ৰুত পাইপ ললে (%s) তৃতীয়টো অলস থাকি যায়।' % show(1 / rate(t1, t2)),
                '%s x %s = 1' % (show(v), show(rate(t1, t2, t3))))
    if kind == 'pipe_two_fill_one_drain':
        f1, f2, e = a
        net = rate(f1, f2) - Fraction(1, e)
        v = 1 / net
        return ('The two filling rates are added and the draining rate is taken away from the total.',
                'দুয়োটা ভৰোৱা হাৰ যোগ কৰি তাৰ পৰা খালী কৰা হাৰ বিয়োগ কৰা হয়।',
                '1/%d + 1/%d - 1/%d = %s; 1 / %s = %s hours' % (f1, f2, e, show(net), show(net), show(v)),
                'Ignoring the drain (%s) would shorten the time and overstate the tank filled.' % show(1 / rate(f1, f2)),
                'খালী কৰা পাইপ পাহৰিলে (%s) সময় কমি যায়, ভৰা পৰিমাণ বাঢ়ি দেখুৱায়।' % show(1 / rate(f1, f2)),
                '%s x %s = 1' % (show(v), show(net)))
    if kind == 'pipe_remaining':
        f, s, used = a
        filled = Fraction(used, f)
        v = used + (1 - filled) / rate(f, s)
        return ('The work already done is counted first, and only the rest is shared by both pipes.',
                'প্ৰথমে হোৱা কাম গণা হয়, আৰু কেৱল বাকীখিনি দুয়োটা পাইপে ভাগ লয়।',
                '%d/%d = %s; (1 - %s) / %s = %s; %d + %s = %s hours' % (
                    used, f, show(filled), show(filled), show(rate(f, s)),
                    show((1 - filled) / rate(f, s)), used,
                    show((1 - filled) / rate(f, s)), show(v)),
                'Starting the pair from the empty tank (%s) would ignore the first %d hours.' % (
                    show(1 / rate(f, s)), used),
                'খালী টেংকৰ পৰা যোৰটো আৰম্ভ কৰিলে (%s) প্ৰথম %d ঘণ্টা পাহৰি যায়।' % (
                    show(1 / rate(f, s)), used),
                '%s x %s + %s = 1' % (show(v - used), show(rate(f, s)), show(filled)))
    if kind == 'pipe_leave':
        f, s, used = a
        filled = used * rate(f, s)
        v = used + (1 - filled) / Fraction(1, s)
        return ('Both pipes run for the first stretch and only the second one continues, so the shares are split.',
                'প্ৰথম অংশত দুয়োটা পাইপ চলে আৰু কেৱল দ্বিতীয়টো আগবাঢ়ে, গতিকে ভাগ ভগাই লোৱা হয়।',
                '%d x (1/%d + 1/%d) = %s; (1 - %s) x %d = %s; %d + %s = %s hours' % (
                    used, f, s, show(filled), show(filled), s,
                    show((1 - filled) * s), used, show((1 - filled) * s), show(v)),
                'Letting A run for the whole time too would fill the tank in %s hours.' % show(1 / rate(f, s)),
                'A ক গোটেই সময় চলিব দিলে টেংক %s ঘণ্টাত ভৰি যাব।' % show(1 / rate(f, s)),
                '%s + %s = %s' % (show(filled), show(1 - filled), '1'))
    if kind == 'pipe_capacity':
        total, per_min = a
        v = Fraction(total, per_min)
        return ('A rate in litres per minute turns a tank size into minutes by division.',
                'প্ৰতি মিনিটত লিটাৰ হাৰেৰে টেংকৰ জোখ হৰণ কৰি মিনিট পোৱা যায়।',
                '%d / %d = %s minutes' % (total, per_min, show(v)),
                'Multiplying the tank size by the rate (%d) would treat litres per minute as minutes per litre.' % (
                    total * per_min),
                'টেংকৰ জোখক হাৰেৰে পূৰণ কৰিলে (%d) লিটাৰ-প্ৰতি-মিনিটক মিনিট-প্ৰতি-লিটাৰ ধৰা হয়।' % (total * per_min),
                '%s x %d = %d' % (show(v), per_min, total))
    if kind == 'pipe_efficiency':
        factor, together = a
        v = Fraction(together * (factor + 1), factor)
        return ('The two pipes make a fixed number of parts, and the faster one owns its own share of them.',
                'দুয়োটা পাইপে নিৰ্দিষ্ট সংখ্যক ভাগ কৰে, আৰু দ্ৰুতটোৱে নিজৰ ভাগ পায়।',
                '(1 + %d) / %d = %s; 1 / %s x %d = %s hours' % (
                    factor, together, show(Fraction(factor + 1, together)),
                    show(Fraction(1, together)), factor, show(v)),
                'Halving the joint time (%s) would make both pipes equally fast.' % show(Fraction(together, 2)),
                'যুটি সময়ৰ আধা (%s) ললে দুয়োটা পাইপ সমান দ্ৰুত বুলি ধৰা হয়।' % show(Fraction(together, 2)),
                '%s x 1/%d + %s x 1/%s = 1/%d' % (
                    show(v), 1, show(Fraction(v, factor)), 1, together))
    if kind == 'pipe_half':
        t = a[0]
        return ('Half the tank needs half the time, because the rate does not change.',
                'আধা টেংকত আধা সময় লাগে, কাৰণ হাৰ একেই থাকে।',
                '%d / 2 = %s hours' % (t, show(Fraction(t, 2))),
                'Doubling the time would empty rather than fill half the tank.',
                'সময় দুগুণ কৰিলে আধা টেংক ভৰাৰ সলনি খালী হোৱাৰ দৰে হয়।',
                '%s x 2 = %d' % (show(Fraction(t, 2)), t))
    if kind == 'pipe_two_drains':
        f, e1, e2 = a
        net = Fraction(1, f) - Fraction(1, e1) - Fraction(1, e2)
        v = 1 / net
        return ('Both drains are subtracted from the one filling rate before the time is taken.',
                'সময় লোৱাৰ আগে দুয়োটা নিষ্কাশন ভৰোৱা হাৰৰ পৰা বিয়োগ কৰা হয়।',
                '1/%d - 1/%d - 1/%d = %s; 1 / %s = %s hours' % (f, e1, e2, show(net), show(net), show(v)),
                'Subtracting only the faster drain (%s) ignores the second outlet.' % show(
                    1 / (Fraction(1, f) - Fraction(1, e1))),
                'কেৱল দ্ৰুত নিষ্কাশন বিয়োগ কৰিলে (%s) দ্বিতীয়টো পাহৰি যায়।' % show(
                    1 / (Fraction(1, f) - Fraction(1, e1))),
                '%s x %s = 1' % (show(v), show(net)))
    if kind == 'pipe_percent':
        t, used = a
        v = Fraction(used * 100, t)
        return ('The percentage filled is the fraction of the time the pipe has run.',
                'ভৰা শতাংশ = পাইপ চলা সময়ৰ ভগ্নাংশ।',
                '%d/%d x 100 = %s' % (used, t, show(v) + '%'),
                'Using the remaining time (%d - %d) would measure the empty part of the tank.' % (t, used),
                'বাকী সময় (%d - %d) ললে টেংকৰ খালী অংশ মাপি দিয়া হয়।' % (t, used),
                '%s x %d / 100 = %d' % (show(v) + '%', t, used))
    if kind == 'pipe_ratio':
        t1, t2 = a
        v = Fraction(t2, t1)
        return ('Rates are the reciprocals of the times, so the ratio of rates turns the times upside down.',
                'হাৰ সময়ৰ ওলোটা, গতিকে হাৰৰ অনুপাতত সময় ওলোটা হয়।',
                '(1/%d) : (1/%d) = %d : %d = %d:%d' % (t1, t2, t2, t1, v.numerator, v.denominator),
                'Keeping the times in order (%d : %d) would describe the slower pipe as the faster one.' % (t1, t2),
                'সময়ৰ ক্ৰম ৰাখিলে (%d : %d) লেহেম পাইপক দ্ৰুত বুলি কোৱা হয়।' % (t1, t2),
                '%d/%d x %d = %d' % (v.numerator, v.denominator, t2, v.numerator * t2 // v.denominator))
    if kind == 'pipe_alternate':
        a1, b1 = a
        v = alternate(a1, b1)[0]
        return ('Alternate opening fills in whole pairs of hours, and a leftover part is finished by the first pipe.',
                'পালি-পালি খুলিলে পূৰ্ণ দুই ঘণ্টাৰ যোৰত ভৰে, আৰু বাকী অংশ প্ৰথম পাইপে শেষ কৰে।',
                '1/%d + 1/%d = %s; 1 / %s = %s hours' % (
                    a1, b1, show(rate(a1, b1)), show(rate(a1, b1)), show(v)),
                'Using the average rate alone (2 x %s) only works when the tank fills exactly at a pair boundary.' % show(
                    1 / rate(a1, b1)),
                'কেৱল মাধ্য হাৰ (2 x %s) তেতিয়াহে কাম কৰে যেতিয়া টেংক যোৰৰ সীমাতে ভৰে।' % show(1 / rate(a1, b1)),
                '%s x %s = 1' % (show(v), show(rate(a1, b1))))
    if kind == 'pipe_waste':
        full, with_leak = a
        leak = Fraction(1, full) - Fraction(1, with_leak)
        v = 1 / leak
        return ('The leak takes away what the pipe alone would have delivered, so its rate is the difference.',
                'লিকে পাইপ অকলৈ দিব পৰা পানীৰ পৰা আঁতৰায়, গতিকে তাৰ হাৰ পাৰ্থক্যটোৱেই।',
                '1/%d - 1/%d = %s; 1 / %s = %s hours' % (
                    full, with_leak, show(leak), show(leak), show(v)),
                'Taking the extra time (%d - %d = %d) as the leak time would answer in hours nothing like the rate.' % (
                    with_leak, full, with_leak - full),
                'অতিৰিক্ত সময় (%d - %d = %d) ক লিকৰ সময় ধৰিলে হাৰৰ পৰা বহু আঁতৰা উত্তৰ আহে।' % (
                    with_leak, full, with_leak - full),
                '%s x %s = 1' % (show(v), show(leak)))
    if kind == 'pipe_open_close':
        f, e, used = a
        net = used * (Fraction(1, f) - Fraction(1, e))
        v = used + (1 - net) * f
        return ('The drain works only during the first stretch, and the filling pipe finishes the tank alone.',
                'নিষ্কাশনে কেৱল প্ৰথম অংশত কাম কৰে, আৰু ভৰোৱা পাইপে অকলৈ টেংক শেষ কৰে।',
                '%d x (1/%d - 1/%d) = %s; (1 - %s) x %d = %s; %d + %s = %s hours' % (
                    used, f, e, show(net), show(net), f, show((1 - net) * f),
                    used, show((1 - net) * f), show(v)),
                'Leaving the drain open for the whole time would fill the tank in %s hours.' % show(
                    1 / (Fraction(1, f) - Fraction(1, e))),
                'নিষ্কাশন গোটেই সময় খোলা ৰাখিলে টেংক %s ঘণ্টাত ভৰিব।' % show(
                    1 / (Fraction(1, f) - Fraction(1, e))),
                '%s + %s = 1' % (show(net), show(1 - net)))
    if kind == 'pipe_three_half':
        t1, t2, t3 = a
        full = 1 / rate(t1, t2, t3)
        v = Fraction(1, 2) / rate(t1, t2, t3)
        return ('Half the tank halves the joint time, because the combined rate is unchanged.',
                'আধা টেংকত যুটি সময় আধা হয়, কাৰণ মিলিত হাৰ একেই থাকে।',
                '1 / %s = %s hours; %s / 2 = %s hours' % (
                    show(rate(t1, t2, t3)), show(full), show(full), show(v)),
                'Halving each pipe time first and then combining would give %s hours.' % show(1 / rate(t1 * 2, t2 * 2, t3 * 2)),
                'প্ৰতিটো সময় আধা কৰি তাৰ পিছত মিলালে %s ঘণ্টা আহে।' % show(1 / rate(t1 * 2, t2 * 2, t3 * 2)),
                '%s x 2 = %s' % (show(v), show(full)))
    if kind == 'pipe_two_tanks':
        l1, l2, r1, r2 = a
        t1, t2 = Fraction(l1, r1), Fraction(l2, r2)
        v = max(t1, t2)
        return ('Two separate tanks fill independently, so both are full only when the slower one finishes.',
                'দুটা পৃথক টেংক নিজে নিজে ভৰে, গতিকে দুয়োটা তেতিয়াহে ভৰে যেতিয়া লেহেমটো শেষ হয়।',
                '%d/%d = %s; %d/%d = %s; %s' % (
                    l1, r1, show(t1), l2, r2, show(t2), show(v)),
                'Adding the water and the rates ((%d + %d)/(%d + %d) = %s) mixes two tanks that never share water.' % (
                    l1, l2, r1, r2, show(Fraction(l1 + l2, r1 + r2))),
                'পানী আৰু হাৰ যোগ কৰিলে ((%d + %d)/(%d + %d) = %s) পানী নাভগা দুটা টেংক মিহলি হয়।' % (
                    l1, l2, r1, r2, show(Fraction(l1 + l2, r1 + r2))),
                '%s x %d = %d; %s x %d = %d; %s' % (show(t1), r1, l1, show(t2), r2, l2, show(v)))
    if kind == 'pipe_time_diff':
        gap, together = a
        gap, together = Fraction(str(gap)), Fraction(str(together))
        disc = (2 * together + gap) ** 2 - 4 * together * gap
        root = Fraction(float(disc) ** 0.5).limit_denominator(10 ** 4)
        v = ((2 * together + gap) + root) / 2
        return ('Writing the two times as b and b minus the gap turns the shared time into a solvable equation.',
                'দুয়োটা সময়ক b আৰু b বিয়োগ ব্যৱধান হিচাপে লিখিলে যুটি সময়ৰ পৰা সমীকৰণ পোৱা যায়।',
                '1/(b - %d) + 1/b = 1/%d; b = %s hours' % (gap, together, show(v)),
                'Taking B as %d hours ignores the gap and makes the joint time shorter than %d.' % (
                    together, together),
                'B ক %d ঘণ্টা ধৰিলে ব্যৱধান পাহৰি যায় আৰু যুটি সময় %d তকৈও চুটি হয়।' % (together, together),
                '%s - %d = %s; 1/%s + 1/%s = 1/%d' % (
                    show(v), gap, show(v - gap), show(v - gap), show(v), together))
    if kind == 'pipe_rate':
        total, minutes = a
        v = Fraction(total, minutes)
        return ('A rate is the volume delivered divided by the minutes it took.',
                'হাৰ = দিয়া পানীৰ পৰিমাণ ÷ লগা মিনিট।',
                '%d / %d = %s litres per minute' % (total, minutes, show(v)),
                'Multiplying volume by time (%d) would give litre-minutes, a quantity no rate uses.' % (
                    total * minutes),
                'পৰিমাণক সময়েৰে পূৰণ কৰিলে (%d) লিটাৰ-মিনিট হয়, যি কোনো হাৰত নাথাকে।' % (total * minutes),
                '%s x %d = %d' % (show(v), minutes, total))
    if kind == 'pipe_three_quarter':
        t = a[0]
        v = Fraction(3 * t, 4)
        return ('Three quarters of the tank takes three quarters of the full time at the same rate.',
                'একেই হাৰত তিনি চতুৰ্থাংশ টেংকত পূৰ্ণ সময়ৰ তিনি চতুৰ্থাংশ লাগে।',
                '3 x %d / 4 = %s hours' % (t, show(v)),
                'Splitting the time into four equal parts and taking one (%s) would fill only a quarter.' % show(
                    Fraction(t, 4)),
                'সময়ক চাৰি ভাগ কৰি এটা ললে (%s) কেৱল এচতুৰ্থাংশ ভৰে।' % show(Fraction(t, 4)),
                '%s / %d x 4 = %d' % (show(v), 3, t))
    raise SystemExit('unknown kind %s' % kind)


AS_UNITS = [('litres per minute', 'লিটাৰ প্ৰতি মিনিট'), ('litres', 'লিটাৰ'),
            ('minutes', 'মিনিট'), ('hours', 'ঘণ্টা')]


def as_text(text):
    for en, asm in AS_UNITS:
        text = text.replace(en, asm)
    return text


def repair(qs):
    """Row 74 does not fill at a pair boundary; the two-tank rows asked for a total that no separate tank obeys."""
    alt = qs[74]
    alt_key = Fraction(40)
    alt['_args'] = [30, 60]
    alt['q']['en'] = ('Pipe A fills a tank in 30 hours and pipe B in 60 hours. They are opened alternately for '
                      'one hour each, starting with A. How long will the tank take to fill?')
    alt['q']['as'] = ('A পাইপে টেংক 30 ঘণ্টাত আৰু B য়ে 60 ঘণ্টাত ভৰায়। A ৰ পৰা আৰম্ভ কৰি এঘণ্টা কৰি পালি-পালি '
                      'খোলা হয়। টেংক ভৰিবলৈ কিমান সময় লাগিব?')
    idx = alt['correct']
    spare = [alt_key + 4, alt_key - 4, alt_key + 8]
    vals, k = [], 0
    for pos in range(4):
        if pos == idx:
            vals.append(alt_key)
        else:
            vals.append(spare[k])
            k += 1
    for o, val in zip(alt['options'], vals):
        o['en'] = show(val)
        o['as'] = show(val)
    plans = {
        96: ([600, 900, 25, 30], 'A 600 L at 25 and B 900 L at 30'),
        97: ([720, 1080, 30, 36], 'A 720 L at 30 and B 1080 L at 36'),
        98: ([800, 1200, 40, 48], 'A 800 L at 40 and B 1200 L at 48'),
        99: ([900, 1500, 45, 60], 'A 900 L at 45 and B 1500 L at 60'),
        100: ([1000, 1600, 50, 64], 'A 1000 L at 50 and B 1600 L at 64'),
        101: ([1200, 1800, 60, 72], 'A 1200 L at 60 and B 1800 L at 72'),
    }
    for i, (args, _note) in plans.items():
        q = qs[i]
        q['_args'] = args
        l1, l2, r1, r2 = args
        q['q']['en'] = ('Pipe A fills a %d-litre tank at %d litres per minute, and pipe B fills a %d-litre tank '
                        'at %d litres per minute. If both start together, in how many minutes will both tanks be '
                        'full?' % (l1, r1, l2, r2))
        q['q']['as'] = ('A পাইপে %d লিটাৰৰ টেংক প্ৰতি মিনিটত %d লিটাৰ হাৰেৰে ভৰায়, আৰু B য়ে %d লিটাৰৰ টেংক '
                        'প্ৰতি মিনিটত %d লিটাৰ হাৰেৰে ভৰায়। দুয়োটা একেলগে আৰম্ভ হ' % (l1, r1, l2, r2))
        q['q']['as'] = ('A পাইপে %d লিটাৰৰ টেংক প্ৰতি মিনিটত %d লিটাৰ হাৰেৰে ভৰায়, আৰু B য়ে %d লিটাৰৰ টেংক '
                        'প্ৰতি মিনিটত %d লিটাৰ হাৰেৰে ভৰায়। দুয়োটা একেলগে আৰম্ভ হলে কিমান মিনিটত দুয়োটা টেংক '
                        'পূৰ্ণ হব?' % (l1, r1, l2, r2))
        key = max(Fraction(l1, r1), Fraction(l2, r2))
        idx = q['correct']
        spare = [key + 2, key - 2, key + 5]
        vals, k = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(key)
            else:
                vals.append(spare[k])
                k += 1
        for o, v in zip(q['options'], vals):
            o['en'] = show(v)
            o['as'] = show(v)


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            m = FRAC.match(o['en'])
            if m:
                o['en'] = show(Fraction(int(m.group(1)), int(m.group(2))))
                o['as'] = o['en']
            if re.fullmatch(r'[\d./ ]+%?', o['en']):
                o['as'] = o['en'][:-1] + ' শতাংশ' if o['en'].endswith('%') else o['en']
        key = q['options'][q['correct']]['en']
        val = calc(q['_kind'], q['_args'])
        got = num(key)
        if abs(float(got) - float(val)) > 0.006:
            bad.append((i, q['_kind'], key, show(val)))
            continue
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, as_text(formula), slip_as, as_text(check))
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
