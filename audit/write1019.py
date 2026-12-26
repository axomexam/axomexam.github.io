#!/usr/bin/env python3
"""Batch 1019: rebuild every mixture and alligation explanation from the row's own figures.

Percentages written as improper fractions are first rewritten as two-place decimals, then every key is
recomputed and compared by value. The script refuses to write a row whose value disagrees with its key.
"""
import json
import re
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/elementary-mathematics/mixture-alligation/'
     'question-001.json')
FRAC = re.compile(r'^(\d+)/(\d+)(%?)$')


def num(text):
    text = text.replace('Rs ', '').replace('%', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return Fraction(int(a), int(b))
    if '/' in text:
        a, b = text.split('/')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v, unit):
    v = Fraction(v)
    body = '%.2f' % float(v)
    if body.endswith('.00'):
        body = body[:-3]
    elif body.endswith('0') and '.' in body:
        body = body.rstrip('0').rstrip('.')
    return ('Rs ' + body) if unit == 'Rs' else (body + '%' if unit == '%' else body)


def calc(kind, a):
    if kind == 'mix_alligation':
        c1, c2, m = a
        return Fraction(c2 - m) / (m - c1), ''
    if kind == 'mix_two':
        p1, p2, q1, q2 = a
        return Fraction(p1 * q1 + p2 * q2, q1 + q2), '%'
    if kind == 'mix_price':
        q1, q2, c1, c2 = a
        return Fraction(c1 * q1 + c2 * q2, q1 + q2), 'Rs'
    if kind == 'mix_add_water':
        vol, p1, p2 = a
        return Fraction(vol * p1, p2) - vol, ''
    if kind == 'mix_evaporate':
        vol, p1, p2 = a
        return Fraction(vol) - Fraction(vol * p1, p2), ''
    if kind == 'mix_replace':
        vol, out = a
        return Fraction(vol - out), ''
    if kind == 'mix_repeated':
        vol, out, n = a
        return Fraction(vol) * (Fraction(vol - out, vol) ** n), ''
    if kind == 'mix_three':
        q1, q2, q3, c1, c2, c3 = a
        return Fraction(c1 * q1 + c2 * q2 + c3 * q3, q1 + q2 + q3), 'Rs'
    if kind == 'mix_two_vessels':
        m1, w1, m2, w2 = a
        milk = Fraction(m1, m1 + w1) + Fraction(m2, m2 + w2)
        water = Fraction(w1, m1 + w1) + Fraction(w2, m2 + w2)
        return milk / water, ''
    if kind == 'mix_equal':
        return Fraction(a[0] + a[1], 2), '%'
    if kind == 'mix_profit':
        c1, c2, q1, q2, sp = a
        cost = Fraction(c1 * q1 + c2 * q2, q1 + q2)
        return (Fraction(sp) - cost) * 100 / cost, '%'
    if kind == 'mix_cheat':
        milk, water = a
        return Fraction(water * 100, milk), '%'
    if kind == 'mix_add_pure':
        vol, p1, p2 = a
        return Fraction(vol * (p2 - p1), 100 - p2), ''
    if kind == 'mix_concentration':
        milk, water, target = a
        want = Fraction(milk * 100, target)
        return want - milk - water, ''
    if kind == 'mix_alligation_amount':
        c1, c2, m, total = a
        cheap = Fraction(total * (c2 - m), (c2 - m) + (m - c1))
        return cheap, ''
    if kind == 'mix_milk_water_ratio':
        vol, m, w, add = a
        milk = Fraction(vol * m, m + w)
        return milk / (vol - milk + add), ''
    if kind == 'mix_dry_fruit':
        fresh, water1, water2 = a
        solid = Fraction(fresh * (100 - water1), 100)
        return solid * 100 / (100 - water2), ''
    if kind == 'mix_salt_add':
        vol, pct, add = a
        salt = Fraction(vol * pct, 100) + add
        return salt * 100 / (vol + add), '%'
    if kind == 'mix_price_profit':
        c1, c2, q1, q2, gain = a
        cost = Fraction(c1 * q1 + c2 * q2, q1 + q2)
        return cost * (100 + gain) / 100, 'Rs'
    if kind == 'mix_alligation_profit':
        c1, c2, sp, gain = a
        cost = Fraction(sp * 100, 100 + gain)
        return (c2 - cost) / (cost - c1), ''
    raise SystemExit('unknown kind %s' % kind)


def ratio_text(f):
    """A Fraction with a computed ratio is printed as p:q in lowest terms."""
    return '%d:%d' % (f.numerator, f.denominator)


def build(kind, a, key):
    if kind == 'mix_alligation':
        c1, c2, m = a
        f = Fraction(c2 - m, m - c1)
        return ('Alligation puts the two differences against each other, dearer minus mean over mean minus cheaper.',
                'এলিগেচনত দুয়োটা পাৰ্থক্য পোনে পোনে ৰখা হয়: দামী বিয়োগ মিশ্ৰণ, মিশ্ৰণ বিয়োগ সস্তা।',
                '(%d - %d) : (%d - %d) = %d : %d = %s' % (
                    c2, m, m, c1, c2 - m, m - c1, ratio_text(f)),
                'Turning the ratio round (%s) would swap the quantities of the cheap and dear kinds.' % ratio_text(1 / f),
                'অনুপাত ওলোটালে (%s) সস্তা আৰু দামীৰ পৰিমাণ সলনি হৈ যায়।' % ratio_text(1 / f),
                '%d : %d divides by %d to %s' % (c2 - m, m - c1, gcd(c2 - m, m - c1), ratio_text(f)))
    if kind == 'mix_two':
        p1, p2, q1, q2 = a
        v = Fraction(p1 * q1 + p2 * q2, q1 + q2)
        return ('The mixture percentage is the total pure part over the total volume, weighted by the volumes.',
                'মিশ্ৰণৰ শতাংশ = মুঠ শুদ্ধ অংশ ÷ মুঠ আয়তন, আয়তনৰ ওজন সহ।',
                '(%d x %d + %d x %d) / (%d + %d) = %s' % (p1, q1, p2, q2, q1, q2, show(v, '%')),
                'Reporting the combined volume %d as the percentage is the commonest slip, and it ignores the two strengths.' % (q1 + q2),
                'মুঠ আয়তন %d কে শতাংশ বুলি লিখা আটাইতকৈ সাধাৰণ ভুল, তাত দুয়োটা শক্তি উপেক্ষিত হয়।' % (q1 + q2),
                '%d < %s < %d' % (min(p1, p2), show(v, '%'), max(p1, p2)))
    if kind == 'mix_price':
        q1, q2, c1, c2 = a
        v = Fraction(c1 * q1 + c2 * q2, q1 + q2)
        return ('The mixture price is total money spent divided by total quantity.',
                'মিশ্ৰণৰ দাম = মুঠ খৰচ ÷ মুঠ পৰিমাণ।',
                '(%d x %d + %d x %d) / (%d + %d) = %s' % (c1, q1, c2, q2, q1, q2, show(v, 'Rs')),
                'Averaging the two prices without the quantities gives %s and ignores how much of each was used.' % show(
                    Fraction(c1 + c2, 2), 'Rs'),
                'পৰিমাণ নধৰি দামৰ সাধাৰণ গড় ললে %s হয়, প্ৰতিটো কিমান লোৱা হৈছে পাহৰি যায়।' % show(
                    Fraction(c1 + c2, 2), 'Rs'),
                '%d < %s < %d' % (c1, show(v, 'Rs'), c2))
    if kind == 'mix_add_water':
        vol, p1, p2 = a
        pure = Fraction(vol * p1, 100)
        total = pure * 100 / p2
        v = total - vol
        return ('The pure part stays the same; only the volume grows until the percentage falls to the target.',
                'শুদ্ধ অংশ একেই থাকে; শতাংশ লক্ষ্যলৈ নামিলৈকে কেৱল আয়তন বাঢ়ে।',
                'Pure = %d x %d/100 = %s, target total = %s x 100/%d = %s, so water added = %s' % (
                    vol, p1, show(pure, ''), show(pure, ''), p2, show(total, ''), show(v, '')),
                'Removing %s litres instead of adding would shrink the volume below the original.' % show(abs(vol - total), ''),
                'যোগৰ সলনি %s লিটাৰ বাদ দিলে আয়তন মূলতকৈও কমি যায়।' % show(abs(vol - total), ''),
                '%s x %d%% of %s' % (show(pure, ''), 1, show(total, '')))
    if kind == 'mix_evaporate':
        vol, p1, p2 = a
        pure = Fraction(vol * p1, 100)
        total = pure * 100 / p2
        v = vol - total
        return ('Evaporation removes only water, so the salt stays and the volume falls to raise the percentage.',
                'বাস্পীভৱনে কেৱল পানী আঁতৰায়, গতিকে লোণ একেই থাকে আৰু শতাংশ বঢ়াবলৈ আয়তন কমে।',
                'Salt = %d x %d/100 = %s, target total = %s x 100/%d = %s, so water lost = %s' % (
                    vol, p1, show(pure, ''), show(pure, ''), p2, show(total, ''), show(v, '')),
                'Adding water would dilute the solution and move the percentage the wrong way.',
                'পানী যোগ কৰিলে দ্ৰৱ পাতল হৈ শতাংশ ওলোটা দিশে যায়।',
                '%s x %d/100 = %s' % (show(total, ''), p2, show(pure, '')))
    if kind == 'mix_replace':
        vol, out = a
        return ('Removing part of pure milk leaves the rest untouched, because nothing is added to the milk itself.',
                'শুদ্ধ গাখীৰৰ এটা অংশ আঁতৰালে বাকীখিনি অটুট থাকে, কাৰণ গাখীৰত একো যোগ নহয়।',
                'Milk left = %d - %d = %d litres' % (vol, out, vol - out),
                'Adding the removed quantity would give %d litres, more than the vessel held.' % (vol + out),
                'আঁতৰোৱা পৰিমাণ যোগ কৰিলে %d লিটাৰ হয়, যি পাত্ৰৰ ধাৰণতকৈ বেছি।' % (vol + out),
                '%d + %d = %d litres' % (vol - out, out, vol))
    if kind == 'mix_repeated':
        vol, out, n = a
        v = Fraction(vol) * (Fraction(vol - out, vol) ** n)
        return ('Each replacement leaves the same fraction of milk behind, so the fractions multiply.',
                'প্ৰতিটো সলনিৰ পিছত একেই ভগ্নাংশ গাখীৰ থাকে, গতিকে ভগ্নাংশবোৰ পূৰণ হয়।',
                'Milk left = %d x ((%d - %d)/%d)^%d = %s litres' % (vol, vol, out, vol, n, show(v, '')),
                'Multiplying by the removed fraction instead of what is left gives a figure far too small.',
                'বাকী থকা ভগ্নাংশৰ সলনি আঁতৰোৱা ভগ্নাংশ পূৰণ কৰিলে বহুত সৰু মান আহে।',
                '%s litres after %d replacements' % (show(v, ''), n))
    if kind == 'mix_three':
        q1, q2, q3, c1, c2, c3 = a
        v = Fraction(c1 * q1 + c2 * q2 + c3 * q3, q1 + q2 + q3)
        return ('Three lots are combined the same way: total money divided by total weight.',
                'তিনিটা অংশও একেইদৰে মিলোৱা হয়: মুঠ ধন ÷ মুঠ ওজন।',
                '(%d x %d + %d x %d + %d x %d) / %d = %s' % (
                    c1, q1, c2, q2, c3, q3, q1 + q2 + q3, show(v, 'Rs')),
                'The plain average of the three prices (%s) ignores that the weights differ.' % show(
                    Fraction(c1 + c2 + c3, 3), 'Rs'),
                'তিনিটা দামৰ সাধাৰণ গড় (%s) ললে ওজন বেলেগ বুলি পাহৰি যায়।' % show(
                    Fraction(c1 + c2 + c3, 3), 'Rs'),
                '%d < %s < %d' % (c1, show(v, 'Rs'), c3))
    if kind == 'mix_two_vessels':
        m1, w1, m2, w2 = a
        milk = Fraction(m1, m1 + w1) + Fraction(m2, m2 + w2)
        water = Fraction(w1, m1 + w1) + Fraction(w2, m2 + w2)
        f = milk / water
        return ('Equal volumes carry different milk fractions, so the fractions are added and then compared.',
                'সমান আয়তনে বেলেগ বেলেগ গাখীৰৰ ভগ্নাংশ থাকে, গতিকে ভগ্নাংশবোৰ যোগ কৰি তুলনা কৰা হয়।',
                'Milk = %d/%d + %d/%d and water = %d/%d + %d/%d, so milk : water = %s' % (
                    m1, m1 + w1, m2, m2 + w2, w1, m1 + w1, w2, m2 + w2, ratio_text(f)),
                'Adding the ratio terms directly (%d : %d) treats unequal parts as equal.' % (m1 + m2, w1 + w2),
                'অনুপাতৰ পদ পোনে পোনে যোগ কৰিলে (%d : %d) অসমান অংশক সমান ধৰা হয়।' % (m1 + m2, w1 + w2),
                '%s in lowest terms' % ratio_text(f))
    if kind == 'mix_equal':
        v = Fraction(a[0] + a[1], 2)
        return ('Equal quantities make the mixture the simple average of the two percentages.',
                'সমান পৰিমাণত মিশ্ৰণ দুয়োটা শতাংশৰ সাধাৰণ গড় হয়।',
                '(%d + %d) / 2 = %s' % (a[0], a[1], show(v, '%')),
                'A weighted mean is unnecessary here and would need volumes that are not given.',
                'ইয়াত ওজনযুক্ত মাধ্য লাগে না, তাক লগলে আয়তন লাগে যি দিয়া নাই।',
                '%s x 2 = %d' % (show(v, '%'), a[0] + a[1]))
    if kind == 'mix_profit':
        c1, c2, q1, q2, sp = a
        cost = Fraction(c1 * q1 + c2 * q2, q1 + q2)
        v = (sp - cost) * 100 / cost
        return ('Profit is measured against the cost of the mixture, which comes from the two lots first.',
                'লাভ মিশ্ৰণৰ ক্ৰয় মূল্যৰ তুলনাত মাপা হয়, যি প্ৰথমে দুটা অংশৰ পৰা আহে।',
                'Cost = (%d x %d + %d x %d)/%d = %s, so profit = (%d - %s)/%s x 100 = %s' % (
                    c1, q1, c2, q2, q1 + q2, show(cost, 'Rs'), sp, show(cost, 'Rs'), show(cost, 'Rs'), show(v, '%')),
                'Taking the profit against the dearer lot (%d) instead of the blend overstates the gain.' % c2,
                'দামী অংশৰ (%d) তুলনাত লাভ ললে মিশ্ৰণৰ তুলনাত বেছি দেখুৱায়।' % c2,
                '%s x (100 + %s)/100 = Rs %d' % (show(cost, 'Rs'), show(v, ''), sp))
    if kind == 'mix_cheat':
        milk, water = a
        v = Fraction(water * 100, milk)
        return ('Selling at the price of pure milk turns the free water into clear profit on the milk sold.',
                'শুদ্ধ গাখীৰৰ দামত বেচিলে মাগনা পানী শুদ্ধ লাভলৈ পৰিণত হয়।',
                'In every %d litres of milk there are %d litres of water, so profit = %d/%d x 100 = %s' % (
                    milk, water, water, milk, show(v, '%')),
                'Charging the water against the whole mixture (%d/%d) would understate the return on the milk.' % (
                    water, milk + water),
                'পানীক গোটেই মিশ্ৰণৰ বিপৰীতে ধৰিলে (%d/%d) গাখীৰৰ ওপৰত লাভ কম দেখুৱায়।' % (water, milk + water),
                '%d / %d x 100 = %s' % (water, milk, show(v, '%')))
    if kind == 'mix_add_pure':
        vol, p1, p2 = a
        v = Fraction(vol * (p2 - p1), 100 - p2)
        return ('The added pure milk raises both the milk and the total, so the target fixes the amount.',
                'যোগ কৰা শুদ্ধ গাখীৰে গাখীৰ আৰু মুঠ দুয়োটা বঢ়ায়, গতিকে লক্ষ্যই পৰিমাণ নিৰ্ধাৰণ কৰে।',
                'Add = %d x (%d - %d) / (100 - %d) = %s litres' % (vol, p2, p1, p2, show(v, '')),
                'Using (%d - %d) as the numerator would ignore that the pure part also rises.' % (p1, p2),
                '(%d - %d) লৱ হিচাপে ললে শুদ্ধ অংশও বাঢ়ে বুলি পাহৰি যায়।' % (p1, p2),
                '(%s + %s) / (%d + %s) = %d%%' % (show(Fraction(vol * p1, 100), ''), show(v, ''), vol, show(v, ''), p2))
    if kind == 'mix_concentration':
        milk, water, target = a
        total = Fraction(milk * 100, target)
        v = total - milk - water
        return ('The milk quantity is fixed, so the target percentage fixes how large the whole mixture must be.',
                'গাখীৰৰ পৰিমাণ স্থিৰ, গতিকে লক্ষ্য শতাংশই গোটেই মিশ্ৰণ কিমান হব লাগে নিৰ্ধাৰণ কৰে।',
                'Target total = %d x 100 / %d = %s, and the vessel already holds %d, so water to add = %s' % (
                    milk, target, show(total, ''), milk + water, show(v, '')),
                'Taking the target of %d litres alone would leave the existing water uncounted.' % milk,
                'কেৱল %d লিটাৰ লক্ষ্য ধৰিলে বৰ্তমান পানী গণনাত নপৰে।' % milk,
                '%s + %s = %s litres at %d%%' % (show(Fraction(milk + water), ''), show(v, ''), show(total, ''), target))
    if kind == 'mix_alligation_amount':
        c1, c2, m, total = a
        f = Fraction(c2 - m, m - c1)
        cheap = Fraction(total) * f / (1 + f)
        return ('Alligation gives the ratio first, and the ratio then splits the required total weight.',
                'এলিগেচনে প্ৰথমে অনুপাত দিয়ে, তাৰ পিছত অনুপাতে প্ৰয়োজনীয় মুঠ ওজন ভাগ কৰে।',
                'Ratio = (%d - %d) : (%d - %d) = %d : %d, so the cheaper lot = %d x %d/%d = %s kg' % (
                    c2, m, m, c1, c2 - m, m - c1, total, c2 - m, (c2 - m) + (m - c1), show(cheap, '')),
                'Applying the ratio to %d as if it were part of the ratio itself mixes weight with proportion.' % total,
                '%d ক অনুপাতৰ অংশ বুলি ধৰিলে ওজন আৰু অনুপাত মিহলি হয়।' % total,
                '%s kg of the cheaper kind in %d kg' % (show(cheap, ''), total))
    if kind == 'mix_milk_water_ratio':
        vol, m, w, add = a
        milk = Fraction(vol * m, m + w)
        water = vol - milk + add
        return ('The milk is untouched; only the water grows, so each part is counted before the ratio is written.',
                'গাখীৰ অটুট; কেৱল পানী বাঢ়ে, গতিকে অনুপাত লিখাৰ আগে প্ৰতিটো অংশ গণা হয়।',
                'Milk = %d x %d/%d = %s and water = %s + %d = %s, so the ratio is %d:%d' % (
                    vol, m, m + w, show(milk, ''), show(vol - milk, ''), add, show(water, ''),
                    (milk / water).numerator, (milk / water).denominator),
                'Adding %d litres to the milk as well would change the ratio twice over.' % add,
                '%d লিটাৰ গাখীৰতো যোগ কৰিলে অনুপাত দুবাৰ সলনি হয়।' % add,
                '%s : %s' % (show(milk, ''), show(water, '')))
    if kind == 'mix_dry_fruit':
        fresh, w1, w2 = a
        solid = Fraction(fresh * (100 - w1), 100)
        v = solid * 100 / (100 - w2)
        return ('The solid matter survives drying unchanged, and the dry fruit is that solid at its own percentage.',
                'শুকুওৱাত ঘন পদাৰ্থ একেই থাকে, আৰু শুকান ফল সেই ঘন পদাৰ্থ তাৰ নিজৰ শতাংশত।',
                'Solid = %d x (100 - %d)/100 = %s kg, so dry fruit = %s x 100/(100 - %d) = %s kg' % (
                    fresh, w1, show(solid, ''), show(solid, ''), w2, show(v, '')),
                'Scaling straight from %d%% to %d%% water would lose the solid matter as well.' % (w1, w2),
                '%d%% ৰ পৰা %d%% পানীলৈ পোনে পোনে স্কেল কৰিলে ঘন পদাৰ্থও হেৰায়।' % (w1, w2),
                '%s x (100 - %d)/100 = %s kg' % (show(v, ''), w2, show(solid, '')))
    if kind == 'mix_salt_add':
        vol, pct, add = a
        salt = Fraction(vol * pct, 100) + add
        v = salt * 100 / (vol + add)
        return ('Added salt raises the salt and the total together, so the new percentage is taken over the larger volume.',
                'যোগ কৰা লোণে লোণ আৰু মুঠ দুয়োটা বঢ়ায়, গতিকে নতুন শতাংশ ডাঙৰ আয়তনৰ ওপৰত লোৱা হয়।',
                'Salt = %d x %d/100 + %d = %s kg over %d + %d = %d litres, so the percentage is %s' % (
                    vol, pct, add, show(salt, ''), vol, add, vol + add, show(v, '%')),
                'Dividing by the old volume would overstate the percentage by leaving the added salt uncounted.',
                'পুৰণি আয়তনেৰে হৰণ কৰিলে যোগ কৰা লোণ গণনাত নপৰি শতাংশ বেছি দেখুৱায়।',
                '%s / %d x 100 = %s' % (show(salt, ''), vol + add, show(v, '%')))
    if kind == 'mix_price_profit':
        c1, c2, q1, q2, gain = a
        cost = Fraction(c1 * q1 + c2 * q2, q1 + q2)
        v = cost * (100 + gain) / 100
        return ('The cost of the blend is found first, and the required gain is then marked up on that cost.',
                'প্ৰথমে মিশ্ৰণৰ ক্ৰয় মূল্য উলিওৱা হয়, তাৰ পিছত সেই মূল্যৰ ওপৰত প্ৰয়োজনীয় লাভ যোগ কৰা হয়।',
                'Cost = %s and selling price = %s x (100 + %d)/100 = %s' % (
                    show(cost, 'Rs'), show(cost, 'Rs'), gain, show(v, 'Rs')),
                'Marking up the dearer lot (%d) instead of the blend gives a price unrelated to this mixture.' % c2,
                'দামী অংশৰ (%d) ওপৰত লাভ ললে মিশ্ৰণৰ সৈতে নিমিলা দাম আহে।' % c2,
                '%s lies above the blend cost %s' % (show(v, 'Rs'), show(cost, 'Rs')))
    if kind == 'mix_alligation_profit':
        c1, c2, sp, gain = a
        cost = Fraction(sp * 100, 100 + gain)
        f = (c2 - cost) / (cost - c1)
        return ('The selling price fixes the cost of the blend, and alligation then splits the two lots.',
                'বিক্ৰয় মূল্যই মিশ্ৰণৰ ক্ৰয় মূল্য নিৰ্ধাৰণ কৰে, তাৰ পিছত এলিগেচনে দুটা অংশ ভাগ কৰে।',
                'Cost = %d x 100/(100 + %d) = %s, so ratio = (%d - %s) : (%s - %d) = %s' % (
                    sp, gain, show(cost, 'Rs'), c2, show(cost, ''), show(cost, ''), c1, ratio_text(f)),
                'Using the selling price itself as the cost would leave no profit at all.',
                'বিক্ৰয় মূল্যকে ক্ৰয় মূল্য ধৰিলে একো লাভ নাথাকে।',
                '%s with %s%% gain' % (show(cost, 'Rs'), gain))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['en'].startswith('Rs '):
                o['as'] = o['en'][3:] + ' টকা'
            elif o['en'].endswith('%'):
                o['as'] = o['en'][:-1] + ' শতাংশ'
            elif re.fullmatch(r'[\d./ ]+', o['en']):
                o['as'] = o['en']
        key = q['options'][q['correct']]['en']
        val, unit = calc(q['_kind'], q['_args'])
        if unit == 'Rs':
            for o in q['options']:
                m3 = re.match(r'^Rs (\d+\.\d{3,})$', o['en'])
                if m3:
                    o['en'] = 'Rs ' + ('%.2f' % float(m3.group(1)))
                m = re.match(r'^Rs (\d+)/(\d+)$', o['en'])
                if m:
                    body = '%.2f' % float(Fraction(int(m.group(1)), int(m.group(2))))
                    o['en'] = 'Rs ' + body
                    o['as'] = body + ' টকা'
        if unit == '':
            for o in q['options']:
                m = re.match(r'^(\d+)/(\d+)$', o['en'])
                if m:
                    o['en'] = ('%.2f' % float(Fraction(int(m.group(1)), int(m.group(2))))).rstrip('0').rstrip('.')
                    o['as'] = o['en']
        if unit == '%':
            # 260/19% and friends read as 13.68%; the option text is rewritten in the same position.
            for o in q['options']:
                m = FRAC.match(o['en'])
                if m and m.group(3) == '%':
                    o['en'] = '%.2f%%' % float(Fraction(int(m.group(1)), int(m.group(2))))
                    o['as'] = o['en'][:-1] + ' শতাংশ'
                    continue
            key = q['options'][q['correct']]['en']
        for o in q['options']:
            if o['en'].startswith('Rs ') and o['as'] == o['en']:
                o['as'] = o['en'][3:] + ' টকা'
            elif o['en'].endswith('%') and o['as'] == o['en']:
                o['as'] = o['en'][:-1] + ' শতাংশ'
        if q['_kind'] in ('mix_alligation', 'mix_two_vessels', 'mix_milk_water_ratio', 'mix_alligation_profit'):
            got, want = num(key), Fraction(val)
        else:
            got, want = num(key), Fraction(val)
        if abs(float(got) - float(want)) > max(0.006, abs(float(want)) * 1e-4):
            bad.append((i, q['_kind'], key, show(want, unit)))
            continue
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:6])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
