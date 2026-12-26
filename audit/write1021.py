#!/usr/bin/env python3
"""Batch 1021: rebuild every percentage explanation from the row's own numbers.

Fraction percentages such as 1300/17% are rewritten as two-place decimals first, then each key is recomputed
with exact fractions and compared by value.
"""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/percentage/question-001.json'
FRAC = re.compile(r'^(\d+)/(\d+)(%?)$')


def num(text):
    text = text.replace('%', '').replace(',', '').strip()
    if '/' in text:
        a, b = text.split('/')
        return Fraction(int(a), int(b))
    return Fraction(text)


def show(v, pct=True):
    v = Fraction(v)
    if v.denominator == 1:
        return '%d%%' % v.numerator if pct else '%d' % v.numerator
    body = ('%.4f' % float(v)).rstrip('0').rstrip('.')
    return body + '%' if pct else body


def calc(kind, a):
    if kind == 'pct_of':
        return Fraction(a[0] * a[1], 100)
    if kind == 'pct_what':
        return Fraction(a[0] * 100, a[1])
    if kind == 'pct_base':
        return Fraction(a[0] * 100, a[1])
    if kind == 'pct_inc':
        return Fraction(a[0] * (100 + a[1]), 100)
    if kind == 'pct_dec':
        return Fraction(a[0] * (100 - a[1]), 100)
    if kind == 'pct_change':
        return Fraction((a[1] - a[0]) * 100, a[0])
    if kind == 'pct_successive':
        return Fraction((100 + a[0]) * (100 + a[1]) - 10000, 100)
    if kind == 'pct_rev_inc':
        return Fraction(a[0] * 100, 100 + a[1])
    if kind == 'pct_rev_dec':
        return Fraction(a[0] * 100, 100 - a[1])
    if kind == 'pct_chain':
        return Fraction(a[0] * a[1], 100)
    if kind == 'pct_more_less':
        return Fraction(a[0] * 100, 100 + a[0])
    if kind == 'pct_pop':
        return Fraction(a[0] * (100 + a[1]) * (100 + a[2]), 10000)
    if kind == 'pct_fail':
        return Fraction(a[2] * 100, a[1] - a[0])
    if kind == 'pct_votes':
        return Fraction(a[2] * 100, a[0] - a[1])
    if kind == 'pct_commodity':
        return 100 - Fraction((100 + a[0]) * (100 - a[1]), 100)
    if kind == 'pct_frac':
        return Fraction(a[0] * 100, a[1])
    if kind == 'pct_decimal':
        return Fraction(str(a[0])) * 100
    if kind == 'pct_mix':
        return Fraction(a[0] * a[2] + a[1] * a[3], a[2] + a[3])
    if kind == 'pct_successive_dec':
        return 100 - Fraction((100 - a[0]) * (100 - a[1]), 100)
    if kind == 'pct_error':
        return Fraction(abs(a[0] - a[1]) * 100, a[1])
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    if kind == 'pct_of':
        p, n = a
        v = Fraction(p * n, 100)
        return ('A percentage of a number replaces "of" with a multiplication and divides by a hundred.',
                '"ৰ" মানে পূৰণ, আৰু শতাংশত এশৰ হৰণ হয়।',
                '%d/100 x %d = %d x %d / 100 = %s' % (p, n, p, n, show(v, False)),
                'Dividing by 10 instead of 100 would give %s, ten times too large.' % show(v * 10, False),
                '100 ৰ সলনি 10 ৰে হৰণ কৰিলে %s হয়, দহ গুণ বেছি।' % show(v * 10, False),
                '%s x 100 / %d = %d' % (show(v, False), n, p))
    if kind == 'pct_what':
        part, whole = a
        v = Fraction(part * 100, whole)
        return ('The percentage is the part over the whole, multiplied by a hundred.',
                'শতাংশ = অংশ ÷ গোট, এশৰে পূৰণ কৰি।',
                '(%d / %d) x 100 = %s' % (part, whole, show(v)),
                'Putting the whole over the part (%d / %d) gives %s, the reciprocal and not the share.' % (
                    whole, part, show(Fraction(whole * 100, part))),
                'গোটক অংশৰ ওপৰত ৰখিলে (%d / %d) %s হয়, যি ওলোটা মান।' % (
                    whole, part, show(Fraction(whole * 100, part))),
                '%d x %s / 100 = %d' % (whole, show(v), part))
    if kind == 'pct_base':
        part, p = a
        v = Fraction(part * 100, p)
        return ('When a percentage and its value are known, the base is that value times a hundred over the rate.',
                'শতাংশ আৰু তাৰ মান জনা থাকিলে ভিত্তি = মান x 100 ÷ হাৰ।',
                '%d x 100 / %d = %s' % (part, p, show(v, False)),
                'Multiplying by the rate instead of dividing gives %s and overshoots the base.' % show(
                    Fraction(part * p, 100), False),
                'হাৰেৰে হৰণৰ সলনি পূৰণ কৰিলে %s হয়, ভিত্তিতকৈ বহু বেছি।' % show(Fraction(part * p, 100), False),
                '%s x %d / 100 = %d' % (show(v, False), p, part))
    if kind == 'pct_inc':
        n, p = a
        v = Fraction(n * (100 + p), 100)
        return ('An increase keeps the whole and adds the extra part, so the multiplier is a hundred plus the rate.',
                'বৃদ্ধিত গোটটো থাকি বঢ়া অংশ যোগ হয়, গতিকে গুণক এশ যোগ হাৰ।',
                '%d x (100 + %d)/100 = %d x %d/100 = %s' % (n, p, n, 100 + p, show(v, False)),
                'Multiplying by %d/100 alone gives the increase %s and not the new value.' % (
                    p, show(Fraction(n * p, 100), False)),
                'কেৱল %d/100 ৰে পূৰণ কৰিলে বৃদ্ধি %s পোৱা যায়, নতুন মান নহয়।' % (
                    p, show(Fraction(n * p, 100), False)),
                '%s - %d = %s' % (show(v, False), n, show(Fraction(n * p, 100), False)))
    if kind == 'pct_dec':
        n, p = a
        v = Fraction(n * (100 - p), 100)
        return ('A decrease takes the rate away from a hundred, so the multiplier is a hundred minus the rate.',
                'হ্ৰাসত হাৰ এশৰ পৰা বাদ যায়, গতিকে গুণক এশ বিয়োগ হাৰ।',
                '%d x (100 - %d)/100 = %d x %d/100 = %s' % (n, p, n, 100 - p, show(v, False)),
                'Subtracting the rate itself from the number (%d - %d) treats a percentage as a quantity.' % (n, p),
                'সংখ্যাটোৰ পৰা হাৰ পোনে পোনে বিয়োগ কৰিলে (%d - %d) শতাংশক পৰিমাণ ধৰা হয়।' % (n, p),
                '%d - %s = %s' % (n, show(v, False), show(Fraction(n * p, 100), False)))
    if kind == 'pct_change':
        old, new = a
        v = Fraction((new - old) * 100, old)
        return ('A change is measured against the original value, never against the new one.',
                'পৰিৱৰ্তন মূল মানৰ তুলনাত মাপা হয়, নতুন মানৰ তুলনাত নহয়।',
                '(%d - %d) x 100 / %d = %s' % (new, old, old, show(v)),
                'Dividing by the new value %d would understate the change as %s.' % (
                    new, show(Fraction((new - old) * 100, new))),
                'নতুন মান %d ৰে হৰণ কৰিলে পৰিৱৰ্তন %s হৈ কমি যায়।' % (
                    new, show(Fraction((new - old) * 100, new))),
                '%d x %s / 100 = %d' % (old, show(v), new - old))
    if kind == 'pct_successive':
        p1, p2 = a
        v = Fraction((100 + p1) * (100 + p2) - 10000, 100)
        return ('Two increases multiply as factors, so the second rate acts on the already raised value.',
                'দুটা বৃদ্ধি গুণক হিচাপে পূৰণ হয়, গতিকে দ্বিতীয় হাৰে ইতিমধ্যে বঢ়া মানত কাম কৰে।',
                '(%d x %d - 10000)/100 = %s' % (100 + p1, 100 + p2, show(v)),
                'Adding the rates (%d + %d = %d%%) ignores the growth of the second base.' % (p1, p2, p1 + p2),
                'হাৰবোৰ যোগ কৰিলে (%d + %d = %d%%) দ্বিতীয় ভিত্তি বঢ়া কথা পাহৰি যায়।' % (p1, p2, p1 + p2),
                '100 x %d x %d / 10000 - 100 = %s' % (100 + p1, 100 + p2, show(v)))
    if kind == 'pct_rev_inc':
        new, p = a
        v = Fraction(new * 100, 100 + p)
        return ('To undo an increase the new value is divided by its factor, a hundred plus the rate.',
                'বৃদ্ধি ঘূৰাই আনিবলৈ নতুন মানক তাৰ গুণক (এশ যোগ হাৰ) য়েৰে হৰণ কৰা হয়।',
                '%d x 100/(100 + %d) = %s' % (new, p, show(v, False)),
                'Taking %d%% of the new value gives %s, which is less than the original.' % (
                    p, show(Fraction(new * p, 100), False)),
                'নতুন মানৰ %d%% ললে %s হয়, যি মূলতকৈ কম।' % (p, show(Fraction(new * p, 100), False)),
                '%s x %d/100 = %d' % (show(v, False), 100 + p, new))
    if kind == 'pct_rev_dec':
        new, p = a
        v = Fraction(new * 100, 100 - p)
        return ('To undo a decrease the new value is divided by a hundred minus the rate.',
                'হ্ৰাস ঘূৰাই আনিবলৈ নতুন মানক এশ বিয়োগ হাৰেৰে হৰণ কৰা হয়।',
                '%d x 100/(100 - %d) = %s' % (new, p, show(v, False)),
                'Adding the same %d%% back to the new value gives %s and stops short of the original.' % (
                    p, show(Fraction(new * (100 + p), 100), False)),
                'একেই %d%% ঘূৰাই যোগ কৰিলে %s হয়, মূলতকৈ কম।' % (p, show(Fraction(new * (100 + p), 100), False)),
                '%s x %d/100 = %d' % (show(v, False), 100 - p, new))
    if kind == 'pct_chain':
        p1, p2 = a
        v = Fraction(p1 * p2, 100)
        return ('Chained percentages are multiplied as fractions, with the middle quantity cancelling.',
                'শৃংখলিত শতাংশ ভগ্নাংশ হিচাপে পূৰণ হয়, মাজৰ ৰাশি কটা যায়।',
                '(%d/100) x (%d/100) = %s' % (p1, p2, show(v)),
                'Adding the two rates (%d + %d) would double count the middle quantity B.' % (p1, p2),
                'দুয়োটা হাৰ যোগ কৰিলে (%d + %d) মাজৰ ৰাশি B দুবাৰ গণা হয়।' % (p1, p2),
                '%d x %d = %d' % (p1, p2, p1 * p2))
    if kind == 'pct_more_less':
        p, = a
        v = Fraction(p * 100, 100 + p)
        return ('The comparison base changes: A is measured on B, but B is measured on the larger A.',
                'তুলনাৰ ভিত্তি সলনি হয়: A ক B ত মাপা হয়, কিন্তু B ক ডাঙৰ A ত মাপা হয়।',
                'B = 100, A = %d; B = %d x 100/%d = %s' % (100 + p, p, 100 + p, show(v)),
                'Answering %d%% repeats the question and ignores that the base is now A.' % p,
                '%d%% বুলি উত্তৰ দিলে প্ৰশ্নটোকে পুনৰ লিখা হয়, ভিত্তি এতিয়া A বুলি পাহৰি যায়।' % p,
                '%d x (100 - %s)/100 = 100' % (100 + p, show(v)))
    if kind == 'pct_pop':
        base, p1, p2 = a
        v = Fraction(base * (100 + p1) * (100 + p2), 10000)
        return ('Two years of growth apply one after the other, so both factors multiply the starting population.',
                'দুই বছৰৰ বৃদ্ধি এটাৰ পিছত এটা হয়, গতিকে দুয়োটা গুণকে আৰম্ভণিৰ জনসংখ্যা পূৰণ কৰে।',
                '%d x %d/100 x %d/100 = %s' % (base, 100 + p1, 100 + p2, show(v, False)),
                'Adding the rates (%d%%) to the town would count the second year on the old base.' % (p1 + p2),
                'হাৰবোৰ যোগ কৰিলে (%d%%) দ্বিতীয় বছৰ পুৰণি ভিত্তিত গণা হয়।' % (p1 + p2),
                '%d x %d/100 = %s; %s x %d/100 = %s' % (
                    base, 100 + p1, show(Fraction(base * (100 + p1), 100), False),
                    show(Fraction(base * (100 + p1), 100), False), 100 + p2, show(v, False)))
    if kind == 'pct_fail':
        got, need, gap = a
        v = Fraction(gap * 100, need - got)
        return ('The marks between the score and the pass mark are the same difference as the two percentages.',
                'পোৱা নম্বৰ আৰু পাছ নম্বৰৰ ব্যৱধান শতাংশৰ ব্যৱধানৰ সমান।',
                '%d - %d = %d, %d x 100/%d = %s' % (
                    need, got, need - got, gap, need - got, show(v, False)),
                'Dividing by the pass percentage %d instead of the gap %d mixes the score with the shortfall.' % (
                    need, need - got),
                'পাছ শতাংশ %d ৰে হৰণ কৰিলে (%d ৰ সলনি) নম্বৰ আৰু ঘাটি মিহলি হয়।' % (need, need - got),
                '%s x %d/100 = %d' % (show(v, False), got, int(Fraction(v * got, 100))))
    if kind == 'pct_votes':
        w, l, diff = a
        v = Fraction(diff * 100, w - l)
        return ('The vote difference is the same difference of percentage points, so it fixes the total.',
                'মতৰ ব্যৱধান এতিয়া শতাংশ-বিন্দুৰ ব্যৱধান, গতিকে তাৰ পৰা মুঠ নিৰ্ণয় হয়।',
                '%d - %d = %d, %d x 100/%d = %s' % (
                    w, l, w - l, diff, w - l, show(v, False)),
                'Using the winner percentage %d as the base would count the loser as no votes at all.' % w,
                'বিজেতাৰ শতাংশ %d ভিত্তি ললে পৰাজিতৰ মতা শূন্য বুলি ধৰা হয়।' % w,
                '%s x %d/100 = %d' % (show(v, False), w, int(Fraction(v * w, 100))))
    if kind == 'pct_commodity':
        up, down = a
        v = 100 - Fraction((100 + up) * (100 - down), 100)
        return ('Expenditure is price times consumption, so the two changes multiply rather than cancel.',
                'খৰচ = দাম x খৰচ, গতিকে দুয়োটা পৰিৱৰ্তন পূৰণ হয়, বাতিল নহয়।',
                '%d/100 x %d/100 = %s' % (
                    100 + up, 100 - down,
                    show(Fraction((100 + up) * (100 - down), 10000), False)),
                'Subtracting the two rates (%d%% - %d%% = %d%%) would leave the wrong sign and size.' % (
                    up, down, up - down),
                'দুয়োটা হাৰ বিয়োগ কৰিলে (%d%% - %d%% = %d%%) চিহ্ন আৰু জোখ দুয়োটা ভুল হয়।' % (
                    up, down, up - down),
                '%d x %d / 100 = %s' % (
                    100 + up, 100 - down, show(Fraction((100 + up) * (100 - down), 100), False)))
    if kind == 'pct_frac':
        n, d = a
        v = Fraction(n * 100, d)
        return ('A fraction becomes a percentage when it is multiplied by a hundred.',
                'ভগ্নাংশক এশৰে পূৰণ কৰিলে শতাংশ হয়।',
                '(%d / %d) x 100 = %s' % (n, d, show(v)),
                'Multiplying the denominator by a hundred instead inverts the fraction and gives a tiny value.',
                'হৰক এশৰে পূৰণ কৰিলে ভগ্নাংশ ওলোটা হৈ বহুত সৰু মান আহে।',
                '%d / %d x 100 = %s' % (n, d, show(v)))
    if kind == 'pct_decimal':
        d = a[0]
        v = Fraction(str(d)) * 100
        return ('A decimal becomes a percentage when the point moves two places to the right.',
                'দশমিকৰ বিন্দু দুই স্থান সোঁফালে গলে শতাংশ হয়।',
                '%s x 100 = %s' % (d, show(v)),
                'Moving the point one place (%s) would answer a tenth of the true percentage.' % show(
                    Fraction(str(d)) * 10),
                'বিন্দু এটা স্থানহে গলিলে (%s) সঠিক শতাংশৰ দহ ভাগৰ এভাগ হয়।' % show(Fraction(str(d)) * 10),
                '%s / 100 = %s' % (show(v), d))
    if kind == 'pct_mix':
        p1, p2, q1, q2 = a
        c1, c2 = Fraction(p1 * q1, 100), Fraction(p2 * q2, 100)
        v = (c1 + c2) * 100 / (q1 + q2)
        return ('The mixture percentage is the total metal over the total mass, not the average of the two rates.',
                'মিশ্ৰণৰ শতাংশ = মুঠ ধাতু ÷ মুঠ ভৰ, দুয়োটা হাৰৰ গড় নহয়।',
                '%d/100 x %d = %s, %d/100 x %d = %s, %s x 100/%d = %s' % (
                    p1, q1, show(c1, False), p2, q2, show(c2, False),
                    show(c1 + c2, False), q1 + q2, show(v)),
                'Averaging the two percentages (%s) treats unequal masses as equal.' % show(Fraction(p1 + p2, 2)),
                'দুয়োটা শতাংশৰ গড় (%s) ললে অসমান ভৰ সমান ধৰা হয়।' % show(Fraction(p1 + p2, 2)),
                '%s x 100 / %d = %s' % (show(c1 + c2, False), q1 + q2, show(v)))
    if kind == 'pct_successive_dec':
        p1, p2 = a
        v = 100 - Fraction((100 - p1) * (100 - p2), 100)
        return ('Two decreases multiply as factors too, so the second acts on the already reduced value.',
                'দুটা হ্ৰাসো গুণক হিচাপে পূৰণ হয়, গতিকে দ্বিতীয়টোৱে ইতিমধ্যে কমা মানত কাম কৰে।',
                '%d x %d / 100 = %s' % (100 - p1, 100 - p2,
                                        show(Fraction((100 - p1) * (100 - p2), 100), False)),
                'Adding the rates (%d + %d = %d%%) ignores that the second cut is smaller in absolute terms.' % (
                    p1, p2, p1 + p2),
                'হাৰবোৰ যোগ কৰিলে (%d + %d = %d%%) দ্বিতীয় কটা নিৰপেক্ষভাৱে সৰু বুলি পাহৰি যায়।' % (
                    p1, p2, p1 + p2),
                '100 x %d/100 x %d/100 = %s' % (
                    100 - p1, 100 - p2, show(Fraction((100 - p1) * (100 - p2), 100), False)))
    if kind == 'pct_error':
        measured, true = a
        v = Fraction(abs(measured - true) * 100, true)
        return ('Error is measured against the true value, whichever side the mistake falls on.',
                'ভুল যি ফালেই নপৰক, ত্ৰুটি সত্য মানৰ তুলনাত মাপা হয়।',
                '%d - %d = %d, %d x 100/%d = %s' % (
                    measured, true, abs(measured - true), abs(measured - true), true, show(v)),
                'Dividing by the measured value %d would shrink the error below its true size.' % measured,
                'মাপা মান %d ৰে হৰণ কৰিলে ত্ৰুটি আচল জোখতকৈ সৰু হয়।' % measured,
                '%s x %d/100 = %d' % (show(v), true, abs(measured - true)))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            m = FRAC.match(o['en'])
            if m:
                body = ('%.2f' % float(Fraction(int(m.group(1)), int(m.group(2)))))
                o['en'] = body + ('%' if m.group(3) == '%' else '')
            if o['en'].endswith('%'):
                o['as'] = o['en'][:-1] + ' শতাংশ'
        key = q['options'][q['correct']]['en']
        val = calc(q['_kind'], q['_args'])
        got = num(key)
        if abs(float(got) - float(val)) > max(0.006, abs(float(val)) * 1e-5):
            bad.append((i, q['_kind'], key, show(val)))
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
