#!/usr/bin/env python3
"""Batch 1016: rebuild the discount bank's option text and explanations from the row's own figures.

Fraction answers such as 1055/62% are rewritten as two-place decimals, then every key is recomputed and
compared by value; the script refuses to write when a recomputed value disagrees with its key.
"""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/discount/question-001.json'
FRAC = re.compile(r'^(Rs )?(\d+)/(\d+)(%?)$')


def calc(kind, a):
    if kind == 'disc_sp': return Fraction(str(a[0])) * (100 - Fraction(str(a[1]))) / 100, 'Rs'
    if kind == 'disc_pct': return Fraction(a[0] - a[1], a[0]) * 100, '%'
    if kind == 'disc_mp': return Fraction(str(a[0])) * 100 / (100 - Fraction(str(a[1]))), 'Rs'
    if kind == 'disc_amt': return Fraction(str(a[0])) * Fraction(str(a[1])) / 100, 'Rs'
    if kind == 'disc_succ': return 100 - Fraction((100 - a[0]) * (100 - a[1]), 100), '%'
    if kind == 'disc_succ_sp':
        return Fraction(a[0] * (100 - a[1]) * (100 - a[2]), 10000), 'Rs'
    if kind == 'disc_markup':
        return Fraction((100 + a[0]) * (100 - a[1]), 100) - 100, '%'
    if kind == 'disc_cp': return Fraction(a[0] * (100 - a[1]), 100 + a[2]), 'Rs'
    if kind == 'disc_mp_profit': return Fraction(a[0] * (100 + a[1]) * 100, 100 - a[2]), 'Rs'
    if kind == 'disc_three':
        return 100 - Fraction((100 - a[0]) * (100 - a[1]) * (100 - a[2]), 10000), '%'
    if kind == 'disc_free': return Fraction(a[1] * 100, a[0] + a[1]), '%'
    if kind == 'disc_tax': return Fraction(a[0] * (100 - a[1]) * (100 + a[2]), 10000), 'Rs'
    if kind == 'disc_cp_loss': return Fraction(a[0] * (100 - a[1]), 100 - a[2]), 'Rs'
    if kind == 'disc_fraction': return (1 - Fraction(a[0], a[1])) * 100, '%'
    if kind == 'disc_rise_fall': return 100 - Fraction((100 + a[0]) * (100 - a[1]), 100), '%'
    if kind == 'disc_two_articles': return Fraction(a[0] + a[1], 2), '%'
    if kind == 'disc_break_even':
        return Fraction((100 + a[1]) * 100, 100 - a[0]) - 100, '%'
    if kind == 'disc_actual': return Fraction(a[1] * 100, a[0]), '%'
    raise SystemExit('unknown kind %s' % kind)


def num(text):
    """Numeric value behind an option such as 'Rs 1029.2', '36.09%' or '1055/62%'."""
    m = FRAC.match(text)
    if m:
        return float(Fraction(int(m.group(2)), int(m.group(3))))
    m = re.match(r'^(Rs )?([\d.]+)(%?)$', text)
    if not m:
        raise ValueError(text)
    return float(m.group(2))


def dp(text):
    m = re.match(r'^(?:Rs )?([\d.]+)', text)
    frac = m.group(1).split('.')
    return len(frac[1]) if len(frac) > 1 else 0


def show(v, places, unit):
    v = float(v)
    body = ('%.*f' % (places, v))
    if '.' in body:
        body = body.rstrip('0').rstrip('.') if places > 0 else body
    return ('Rs ' + body) if unit == 'Rs' else (body + '%')


def norm_options(q):
    """Rewrite fraction options as decimals and give every rupee option an Assamese reading."""
    for o in q['options']:
        m = FRAC.match(o['en'])
        if m:
            v = float(Fraction(int(m.group(2)), int(m.group(3))))
            body = '%s%s' % (m.group(1) or '', ('%.2f' % v))
            o['en'] = body + m.group(4)
        if o['en'].startswith('Rs '):
            o['as'] = o['en'][3:] + ' টকা'
        elif o['en'].endswith('%'):
            o['as'] = o['en'][:-1] + ' শতাংশ'
        else:
            o['as'] = o['en']


def prose(kind, a, key):
    p = dp(key)
    unit = 'Rs' if key.startswith('Rs') else '%'
    res = show(calc(kind, a)[0], p, unit)
    if kind == 'disc_sp':
        mp, d = a; mt, dt = '%g' % mp, '%g' % d
        return (('A discount takes a fixed part of the marked price away, so the buyer pays the rest.',
                 'Selling price = %s x (100 - %s) / 100 = %s.' % (mt, dt, res),
                 'Subtracting %s itself from %s instead of taking %s per cent would give a nonsense figure.' % (dt, mt, dt),
                 '%s x (100 - %s) / 100 = %s' % (mt, dt, res)),
                ('ৰেহাইয়ে চিহ্নিত মূল্যৰ এটা নিৰ্দিষ্ট অংশ বাদ দিয়ে, গতিকে ক্ৰেতাই বাকীখিনি দিয়ে।',
                 'বিক্ৰয় মূল্য = %s x (100 - %s) / 100 = %s।' % (mt, dt, res),
                 '%s টকাৰ পৰা %s বাদ দিলে %s ৰেহাই নহয়, ভুল মান আহে।' % (mt, dt, dt),
                 '%s x (100 - %s) / 100 = %s' % (mt, dt, res)))
    if kind == 'disc_pct':
        mp, sp = a
        return (('The discount percentage compares the money taken off with the marked price.',
                 'Discount = %d - %d = %d, so the percentage is (%d / %d) x 100 = %s.' % (mp, sp, mp - sp, mp - sp, mp, res),
                 'Comparing the discount with the selling price instead gives a different rate altogether.',
                 '(%d / %d) x 100 = %s' % (mp - sp, mp, res)),
                ('ৰেহাই শতাংশই বাদ দিয়া টকাক চিহ্নিত মূল্যৰ সৈতে তুলনা কৰে।',
                 'ৰেহাই = %d - %d = %d, গতিকে শতাংশ = (%d / %d) x 100 = %s।' % (mp, sp, mp - sp, mp - sp, mp, res),
                 'ৰেহাইক বিক্ৰয় মূল্যৰ সৈতে তুলনা কৰিলে বেলেগ হাৰ আহে।',
                 '(%d / %d) x 100 = %s' % (mp - sp, mp, res)))
    if kind == 'disc_mp':
        sp, d = a; st, dt = '%g' % sp, '%g' % d
        return (('The selling price is the marked price with the discount removed, so the marked price is recovered by dividing by the remaining part.',
                 'Marked price = %s x 100 / (100 - %s) = %s.' % (st, dt, res),
                 'Adding the discount to the selling price would treat a percentage as a flat amount.',
                 '%s x 100 / (100 - %s) = %s' % (st, dt, res)),
                ('বিক্ৰয় মূল্য = চিহ্নিত মূল্যৰ পৰা ৰেহাই বাদ দিয়া, গতিকে বাকী অংশৰে হৰণ কৰিলে চিহ্নিত মূল্য ঘূৰি আহে।',
                 'চিহ্নিত মূল্য = %s x 100 / (100 - %s) = %s।' % (st, dt, res),
                 'বিক্ৰয় মূল্যত ৰেহাই যোগ কৰিলে শতাংশক সমান টকা বুলি ধৰা হয়।',
                 '%s x 100 / (100 - %s) = %s' % (st, dt, res)))
    if kind == 'disc_amt':
        mp, d = a; mt, dt = '%g' % mp, '%g' % d
        return (('The discount amount is the stated percentage of the marked price.',
                 'Discount = %s x %s / 100 = %s.' % (mt, dt, res),
                 'Taking the percentage of the selling price instead changes the base and the amount.',
                 '%s x %s / 100 = %s' % (mt, dt, res)),
                ('ৰেহাইৰ টকা হৈছে চিহ্নিত মূল্যৰ নিৰ্দিষ্ট শতাংশ।',
                 'ৰেহাই = %s x %s / 100 = %s।' % (mt, dt, res),
                 'বিক্ৰয় মূল্যৰ শতাংশ ললে ভিত্তি সলনি হয়, টকাও সলনি হয়।',
                 '%s x %s / 100 = %s' % (mt, dt, res)))
    if kind == 'disc_succ':
        d1, d2 = a
        return (('Successive discounts multiply the remaining parts, they do not add.',
                 'Net discount = 100 - (100 - %d)(100 - %d)/100 = %s.' % (d1, d2, res),
                 'Adding %d and %d gives %d per cent, which is too high because the second discount acts on a smaller price.' % (d1, d2, d1 + d2),
                 '100 - (100 - %d)(100 - %d)/100 = %s' % (d1, d2, res)),
                ('ক্ৰমিক ৰেহাইত বাকী থকা অংশবোৰ পূৰণ হয়, যোগ নহয়।',
                 'মুঠ ৰেহাই = 100 - (100 - %d)(100 - %d)/100 = %s।' % (d1, d2, res),
                 '%d আৰু %d যোগ কৰিলে %d শতাংশ হয়, যিটো বেছি কাৰণ দ্বিতীয় ৰেহাই সৰু মূল্যত পৰে।' % (d1, d2, d1 + d2),
                 '100 - (100 - %d)(100 - %d)/100 = %s' % (d1, d2, res)))
    if kind == 'disc_succ_sp':
        mp, d1, d2 = a
        return (('Each discount works on the price left by the one before it.',
                 'Selling price = %d x (100 - %d)/100 x (100 - %d)/100 = %s.' % (mp, d1, d2, res),
                 'Applying both discounts to %d directly double-counts the first one.' % mp,
                 '%d x (100 - %d)/100 x (100 - %d)/100 = %s' % (mp, d1, d2, res)),
                ('প্ৰতিটো ৰেহাই আগৰটোৰ পিছত থকা মূল্যৰ ওপৰত লগা হয়।',
                 'বিক্ৰয় মূল্য = %d x (100 - %d)/100 x (100 - %d)/100 = %s।' % (mp, d1, d2, res),
                 'দুয়োটা ৰেহাই পোনে পোনে %d ৰ ওপৰত লগালে প্ৰথমটো দুবাৰ গণা হয়।' % mp,
                 '%d x (100 - %d)/100 x (100 - %d)/100 = %s' % (mp, d1, d2, res)))
    if kind == 'disc_markup':
        m, d = a
        return (('The markup raises the price and the discount lowers it, so the two factors multiply.',
                 'Profit = (100 + %d)(100 - %d)/100 - 100 = %s.' % (m, d, res),
                 'Subtracting the discount from the markup gives %d per cent, which ignores that the discount acts on the raised price.' % (m - d),
                 '(100 + %d)(100 - %d)/100 - 100 = %s' % (m, d, res)),
                ('বঢ়োৱা দামে মূল্য বঢ়ায় আৰু ৰেহাইয়ে কমায়, গতিকে দুয়োটা গুণক পূৰণ হয়।',
                 'লাভ = (100 + %d)(100 - %d)/100 - 100 = %s।' % (m, d, res),
                 'ৰেহাই বঢ়োৱা দামৰ পৰা বিয়োগ কৰিলে %d শতাংশ হয়, যত ৰেহাই বঢ়া মূল্যত পৰে বুলি পাহৰি যায়।' % (m - d),
                 '(100 + %d)(100 - %d)/100 - 100 = %s' % (m, d, res)))
    if kind == 'disc_cp':
        mp, d, p = a
        return (('The selling price comes from the marked price, and the cost price comes from the selling price.',
                 'Cost price = %d x (100 - %d) / (100 + %d) = %s.' % (mp, d, p, res),
                 'Multiplying by (100 + %d) instead of dividing would turn the profit the wrong way.' % p,
                 '%d x (100 - %d) / (100 + %d) = %s' % (mp, d, p, res)),
                ('বিক্ৰয় মূল্য চিহ্নিত মূল্যৰ পৰা আহে, আৰু ক্ৰয় মূল্য বিক্ৰয় মূল্যৰ পৰা।',
                 'ক্ৰয় মূল্য = %d x (100 - %d) / (100 + %d) = %s।' % (mp, d, p, res),
                 '(100 + %d) ৰে হৰণৰ সলনি পূৰণ কৰিলে লাভ ওলোটাকৈ যায়।' % p,
                 '%d x (100 - %d) / (100 + %d) = %s' % (mp, d, p, res)))
    if kind == 'disc_mp_profit':
        cp, p, d = a
        return (('Work forward from the cost price to the selling price, then back to the marked price.',
                 'Marked price = %d x (100 + %d) x 100 / (100 - %d) = %s.' % (cp, p, d, res),
                 'Marking only the cost price up by the profit leaves the discount unaccounted for.',
                 '%d x (100 + %d) x 100 / (100 - %d) = %s' % (cp, p, d, res)),
                ('ক্ৰয় মূল্যৰ পৰা বিক্ৰয় মূল্যলৈ, তাৰ পিছত চিহ্নিত মূল্যলৈ ঘূৰি যোৱা হয়।',
                 'চিহ্নিত মূল্য = %d x (100 + %d) x 100 / (100 - %d) = %s।' % (cp, p, d, res),
                 'কেৱল লাভৰ হাৰেৰে ক্ৰয় মূল্য বঢ়ালে ৰেহাইৰ হিচাপ বাদ পৰে।',
                 '%d x (100 + %d) x 100 / (100 - %d) = %s' % (cp, p, d, res)))
    if kind == 'disc_three':
        d1, d2, d3 = a
        return (('Three successive discounts leave a product of three remaining parts.',
                 'Net discount = 100 - (100 - %d)(100 - %d)(100 - %d)/10000 = %s.' % (d1, d2, d3, res),
                 'Adding the three rates overstates the discount, because each acts on a smaller price.',
                 '100 - (100 - %d)(100 - %d)(100 - %d)/10000 = %s' % (d1, d2, d3, res)),
                ('তিনিটা ক্ৰমিক ৰেহাইয়ে তিনি অংশৰ গুণফল এৰি যায়।',
                 'মুঠ ৰেহাই = 100 - (100 - %d)(100 - %d)(100 - %d)/10000 = %s।' % (d1, d2, d3, res),
                 'তিনিওটা হাৰ যোগ কৰিলে ৰেহাই বেছি দেখুৱায়, কাৰণ প্ৰতিটো সৰু মূল্যত পৰে।',
                 '100 - (100 - %d)(100 - %d)(100 - %d)/10000 = %s' % (d1, d2, d3, res)))
    if kind == 'disc_free':
        b, f = a
        return (('The free article is paid for by spreading its price over the whole lot.',
                 'Discount = %d / (%d + %d) x 100 = %s.' % (f, b, f, res),
                 'Dividing the free article by the paid ones only would overstate the discount.',
                 '%d / (%d + %d) x 100 = %s' % (f, b, f, res)),
                ('মাগনা বস্তুটোৰ দাম গোটেই থানত ভগাই দিয়া হয়।',
                 'ৰেহাই = %d / (%d + %d) x 100 = %s।' % (f, b, f, res),
                 'মাগনাটোক কেৱল কিনা বস্তুৰে হৰণ কৰিলে ৰেহাই বেছি দেখুৱায়।',
                 '%d / (%d + %d) x 100 = %s' % (f, b, f, res)))
    if kind == 'disc_tax':
        mp, d, t = a
        return (('The discount is taken first and the tax is charged on what is left.',
                 'Final price = %d x (100 - %d)/100 x (100 + %d)/100 = %s.' % (mp, d, t, res),
                 'Charging tax on the marked price before the discount changes the base and overstates the bill.',
                 '%d x (100 - %d)/100 x (100 + %d)/100 = %s' % (mp, d, t, res)),
                ('প্ৰথমে ৰেহাই লোৱা হয়, তাৰ পিছত বাকী মূল্যত কৰ লগা হয়।',
                 'চূড়ান্ত মূল্য = %d x (100 - %d)/100 x (100 + %d)/100 = %s।' % (mp, d, t, res),
                 'ৰেহাইৰ আগে চিহ্নিত মূল্যত কৰ লগালে ভিত্তি সলনি হয়, বিল বেছি দেখুৱায়।',
                 '%d x (100 - %d)/100 x (100 + %d)/100 = %s' % (mp, d, t, res)))
    if kind == 'disc_cp_loss':
        mp, d, l = a
        return (('A loss means the selling price is below cost, so the cost price is the selling price scaled up.',
                 'Cost price = %d x (100 - %d) / (100 - %d) = %s.' % (mp, d, l, res),
                 'Dividing by (100 + %d) would turn the loss into a profit and lower the cost price.' % l,
                 '%d x (100 - %d) / (100 - %d) = %s' % (mp, d, l, res)),
                ('লোকচান মানে বিক্ৰয় মূল্য ক্ৰয় মূল্যতকৈ কম, গতিকে ক্ৰয় মূল্য বঢ়াই লোৱা হয়।',
                 'ক্ৰয় মূল্য = %d x (100 - %d) / (100 - %d) = %s।' % (mp, d, l, res),
                 '(100 + %d) ৰে হৰণ কৰিলে লোকচান লাভ হৈ যায় আৰু ক্ৰয় মূল্য কমি যায়।' % l,
                 '%d x (100 - %d) / (100 - %d) = %s' % (mp, d, l, res)))
    if kind == 'disc_fraction':
        n, d = a
        return (('The fraction of the marked price that is paid fixes the fraction that is waived.',
                 'Discount = (1 - %d/%d) x 100 = %s.' % (n, d, res),
                 'Taking the paid fraction itself as the discount would answer the opposite question.',
                 '(1 - %d/%d) x 100 = %s' % (n, d, res)),
                ('চিহ্নিত মূল্যৰ যি ভগ্নাংশ দিয়া হয় সেয়েই ৰেহাইৰ ভগ্নাংশ নিৰ্ধাৰণ কৰে।',
                 'ৰেহাই = (1 - %d/%d) x 100 = %s।' % (n, d, res),
                 'দিয়া ভগ্নাংশটোকে ৰেহাই বুলি ললে ওলোটা প্ৰশ্নৰ উত্তৰ হয়।',
                 '(1 - %d/%d) x 100 = %s' % (n, d, res)))
    if kind == 'disc_rise_fall':
        up, down = a
        return (('A rise and a fall multiply, and the net change is what is left after both.',
                 'Net change = 100 - (100 + %d)(100 - %d)/100 = %s.' % (up, down, res),
                 'Subtracting %d from %d gives %d, which ignores that the discount acts on the raised price.' % (down, up, abs(up - down)),
                 '100 - (100 + %d)(100 - %d)/100 = %s' % (up, down, res)),
                ('বৃদ্ধি আৰু হ্ৰাস পূৰণ হয়, দুয়োটাৰ পিছত যি থাকে সেয়েই মুঠ পৰিৱৰ্তন।',
                 'মুঠ পৰিৱৰ্তন = 100 - (100 + %d)(100 - %d)/100 = %s।' % (up, down, res),
                 '%d ৰ পৰা %d বিয়োগ কৰিলে %d হয়, যত ৰেহাই বঢ়া মূল্যত পৰে বুলি পাহৰি যায়।' % (up, down, abs(up - down)),
                 '100 - (100 + %d)(100 - %d)/100 = %s' % (up, down, res)))
    if kind == 'disc_two_articles':
        d1, d2 = a
        return (('Both articles carry the same marked price, so the rates average directly.',
                 'Average discount = (%d + %d) / 2 = %s.' % (d1, d2, res),
                 'Averaging the selling prices instead would need their amounts, which are not given.',
                 '(%d + %d) / 2 = %s' % (d1, d2, res)),
                ('দুয়োটা বস্তুৰ চিহ্নিত মূল্য একেই, গতিকে হাৰ পোনে পোনে গড় কৰা যায়।',
                 'মাধ্য ৰেহাই = (%d + %d) / 2 = %s।' % (d1, d2, res),
                 'বিক্ৰয় মূল্যৰ গড় লবলৈ সিহঁতৰ টকা লাগে, যি দিয়া নাই।',
                 '(%d + %d) / 2 = %s' % (d1, d2, res)))
    if kind == 'disc_break_even':
        d, p = a
        return (('The discount and the profit both act on the same cost, so the marked price is the cost scaled by both factors.',
                 'Markup = (100 + %d)/(100 - %d) x 100 - 100 = %s.' % (p, d, res),
                 'Adding the profit to the discount gives %d per cent and forgets the base each acts on.' % (p + d),
                 '(100 + %d)/(100 - %d) x 100 - 100 = %s' % (p, d, res)),
                ('ৰেহাই আৰু লাভ দুয়োটা একেই ক্ৰয় মূল্যৰ ওপৰত পৰে, গতিকে চিহ্নিত মূল্য দুয়োটা গুণকেৰে বাঢ়ে।',
                 'বঢ়োৱা শতাংশ = (100 + %d)/(100 - %d) x 100 - 100 = %s।' % (p, d, res),
                 'লাভ আৰু ৰেহাই যোগ কৰিলে %d শতাংশ হয়, প্ৰতিটোৰ ভিত্তি পাহৰি যায়।' % (p + d),
                 '(100 + %d)/(100 - %d) x 100 - 100 = %s' % (p, d, res)))
    if kind == 'disc_actual':
        mp, amt = a
        return (('The discount percentage is the discount amount over the marked price.',
                 'Discount = %d / %d x 100 = %s.' % (amt, mp, res),
                 'Dividing by the selling price instead makes the rate look higher than it is.',
                 '%d / %d x 100 = %s' % (amt, mp, res)),
                ('ৰেহাই শতাংশ = ৰেহাইৰ টকা / চিহ্নিত মূল্য।',
                 'ৰেহাই = %d / %d x 100 = %s।' % (amt, mp, res),
                 'বিক্ৰয় মূল্যৰে হৰণ কৰিলে হাৰ প্ৰকৃততকৈ বেছি দেখুৱায়।',
                 '%d / %d x 100 = %s' % (amt, mp, res)))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    for q in qs:
        norm_options(q)
    mismatch, short = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        val, unit = calc(q['_kind'], q['_args'])
        got = num(key)
        want = float(val)
        if abs(got - want) > max(0.011, abs(want) * 1e-4):
            mismatch.append((i, key, round(want, 4)))
            continue
        (l_en, w_en, s_en, c_en), (l_as, w_as, s_as, c_as) = prose(q['_kind'], q['_args'], key)
        en = '%s %s %s Check: "%s".' % (l_en, w_en, s_en, c_en)
        asm = '%s %s %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            l_as, w_as, s_as, c_as)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            short.append((i, len(en.split()), len(asm.split())))
    if mismatch:
        raise SystemExit('key mismatch %s' % mismatch[:6])
    render.save(F, qs)
    print('written', len(qs), 'short', short[:6])


if __name__ == '__main__':
    main()
