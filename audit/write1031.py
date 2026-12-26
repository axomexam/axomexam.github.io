"""Batch 1031: rebuild every work and wages explanation from the row's own figures."""
import json
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/work-wages/question-001.json'

UNITS = {
    'work_together': ('days', 'দিন'),
    'work_alone': ('days', 'দিন'),
    'work_three': ('days', 'দিন'),
    'work_days_remaining': ('days', 'দিন'),
    'work_ratio_efficiency': ('days', 'দিন'),
    'work_wages': ('rupees', 'টকা'),
    'work_more_men': ('men', 'জন'),
    'work_alternate': ('days', 'দিন'),
    'work_leave': ('days', 'দিন'),
    'work_efficiency_ratio': ('days', 'দিন'),
    'work_men_days': ('days', 'দিন'),
    'work_wages_three': ('rupees', 'টকা'),
    'work_hours_ratio': ('', ''),
    'work_wages_daily': ('rupees', 'টকা'),
    'work_clock': ('days', 'দিন'),
    'work_three_alone': ('days', 'দিন'),
    'work_more_days': ('days', 'দিন'),
    'work_remaining': ('', ''),
    'work_wages_three_c': ('rupees', 'টকা'),
    'work_time_ratio': ('', ''),
}


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % round(float(v), 2)).rstrip('0').rstrip('.')


def frac(v):
    v = Fraction(v)
    return '%d/%d' % (v.numerator, v.denominator) if v.denominator != 1 else str(v.numerator)


def calc(kind, a):
    a = [Fraction(str(x)) for x in a]
    if kind == 'work_together':
        x, y = a
        return 1 / (1 / x + 1 / y)
    if kind == 'work_alone':
        both, x = a
        return 1 / (1 / both - 1 / x)
    if kind == 'work_three':
        x, y, z = a
        return 1 / (1 / x + 1 / y + 1 / z)
    if kind == 'work_days_remaining':
        x, worked, y = a
        return y * (1 - worked / x)
    if kind == 'work_ratio_efficiency':
        pct, x = a
        return x * (100 + pct) / 100
    if kind == 'work_wages':
        x, y, total = a
        rate_a, rate_b = 1 / x, 1 / y
        return total * rate_a / (rate_a + rate_b)
    if kind == 'work_more_men':
        men, days, target = a
        return men * days / target
    if kind == 'work_alternate':
        x, y = a
        return 2 / (1 / x + 1 / y)
    if kind == 'work_leave':
        both, together, more = a
        return more / (1 - together / both)
    if kind == 'work_efficiency_ratio':
        p, q, days = a
        return days * (p + q) / p
    if kind == 'work_men_days':
        men, days, fewer = a
        return men * days / fewer
    if kind == 'work_wages_three':
        x, y, z, total = a
        ra, rb, rc = 1 / x, 1 / y, 1 / z
        return total * ra / (ra + rb + rc)
    if kind == 'work_hours_ratio':
        h1, d1, h2, d2 = a
        g = Fraction(1)
        raw = Fraction(int(h1 * d1), int(h2 * d2))
        return '%d:%d' % (raw.numerator, raw.denominator)
    if kind == 'work_wages_daily':
        x, y, total, days = a
        ra, rb = 1 / x, 1 / y
        share = total * ra / (ra + rb)
        return share / days
    if kind == 'work_clock':
        x, y, together = a
        done = together * (1 / x + 1 / y)
        return together + (1 - done) * y
    if kind == 'work_three_alone':
        ab, bc, ac = a
        return 1 / ((1 / ab + 1 / ac - 1 / bc) / 2)
    if kind == 'work_more_days':
        factor, days = a
        return (factor + 1) * days
    if kind == 'work_remaining':
        x, y, worked = a
        return 1 - worked * (1 / x + 1 / y)
    if kind == 'work_wages_three_c':
        x, y, z, total = a
        ra, rb, rc = 1 / x, 1 / y, 1 / z
        return total * rc / (ra + rb + rc)
    if kind == 'work_time_ratio':
        x, y = a
        raw = Fraction(int(y), int(x))
        return '%d:%d' % (raw.numerator, raw.denominator)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    a = [Fraction(str(x)) for x in a]
    if kind == 'work_together':
        x, y = a
        return ('Rates add: the two one-day shares are put together and the whole job is divided by that sum.',
                'দুয়োৰে এক দিনৰ কাম যোগ হয়, আৰু গোটেই কামক সেই যোগফলেৰে হৰণ কৰা হয়।',
                '1/%s + 1/%s = %s' % (show(x), show(y), frac(1 / x + 1 / y)),
                'Averaging the two times (%s) gives half the job a day, which overstates the pair.' % show((x + y) / 2),
                'দুয়োটা সময়ৰ গড় (%s) ললে দিনে আধা কাম হয়, যি বেছি।' % show((x + y) / 2),
                '%s x %s = 1' % (show(1 / (1 / x + 1 / y)), frac(1 / x + 1 / y)))
    if kind == 'work_alone':
        both, x = a
        return ('The unknown worker gets whatever is left of the pair rate after the known worker is taken out.',
                'অজ্ঞাত শ্ৰমিকে জনা শ্ৰমিকৰ হাৰ বাদ দিয়াৰ পিছত ৰৈ যোৱা হাৰ পায়।',
                '1/%s - 1/%s = %s' % (show(both), show(x), frac(1 / both - 1 / x)),
                'Adding the two rates (%s) would make the pair slower than one of them.' % frac(1 / both + 1 / x),
                'হাৰ দুটা যোগ কৰিলে (%s) যুটি এজনতকৈও লেহেম হয়।' % frac(1 / both + 1 / x),
                '%s x %s = 1' % (show(1 / (1 / both - 1 / x)), frac(1 / both - 1 / x)))
    if kind == 'work_three':
        x, y, z = a
        return ('Three rates are added, and the whole job is divided by their sum.',
                'তিনিওটা হাৰ যোগ কৰি গোটেই কামক যোগফলেৰে হৰণ কৰা হয়।',
                '1/%s + 1/%s + 1/%s = %s' % (show(x), show(y), show(z), frac(1 / x + 1 / y + 1 / z)),
                'Adding the three times (%s) treats days as if they could be shared out.' % show(x + y + z),
                'তিনিওটা সময় যোগ কৰিলে (%s) দিনবোৰ ভগাই দিব পৰা বুলি ধৰা হয়।' % show(x + y + z),
                '%s x %s = 1' % (show(1 / (1 / x + 1 / y + 1 / z)), frac(1 / x + 1 / y + 1 / z)))
    if kind == 'work_days_remaining':
        x, worked, y = a
        done = worked / x
        return ('The first worker leaves part of the job done, and the second finishes only what is left.',
                'প্ৰথম শ্ৰমিকে কামৰ এটা অংশ কৰি থৈ যায়, দ্বিতীয়জনে কেৱল বাকী অংশ শেষ কৰে।',
                '%s / %s = %s; 1 - %s = %s; %s x %s = %s' % (
                    show(worked), show(x), frac(done), frac(done), frac(1 - done), show(y), frac(1 - done),
                    show(y * (1 - done))),
                'Giving the second worker the whole job (%s) ignores the part already done.' % show(y * (1)),
                'দ্বিতীয়জনক গোটেই কাম দিলে (%s) আগতে কৰা অংশ পাহৰি যায়।' % show(y * (1)),
                '%s / %s = %s' % (show(y * (1 - done)), show(y), frac(1 - done)))
    if kind == 'work_ratio_efficiency':
        pct, x = a
        return ('The stronger worker needs 100 days where the weaker needs 100 + 30, so the time grows in that ratio.',
                'বেছি কৰ্মদক্ষ শ্ৰমিকৰ 100 ৰ সমান কামত কমজনে 100 + 30 সময় লয়, গতিকে সময় সেই অনুপাতে বাঢ়ে।',
                '%s x %s / 100 = %s' % (show(x), show(100 + pct), show(x * (100 + pct) / 100)),
                'Subtracting the percentage (%s) would make the weaker worker faster.' % show(x * (100 - pct) / 100),
                'শতাংশ বাদ দিলে (%s) কমজন শ্ৰমিক খৰতকীয়া হৈ পৰে।' % show(x * (100 - pct) / 100),
                '%s x 100 / %s = %s' % (show(x * (100 + pct) / 100), show(100 + pct), show(x)))
    if kind == 'work_wages':
        x, y, total = a
        ra, rb = 1 / x, 1 / y
        share = total * ra / (ra + rb)
        return ('Wages follow the work done, so each share is the one-day rate as a part of the pair rate.',
                'মজুৰি কৰা কাম অনুসাৰে ভাগ হয়, গতিকে প্ৰতিজনৰ ভাগ = তেওঁৰ এক দিনৰ হাৰ ÷ যুটিৰ হাৰ।',
                '1/%s : 1/%s = %s : %s; %s x %s / %s = %s' % (
                    show(x), show(y), show(y), show(x), show(total), show(y), show(x + y), show(share)),
                'Splitting the money in the ratio of the days (%s) pays the slower worker more.' % show(
                    total * y / (x + y)),
                'দিনৰ অনুপাতত টকা ভগালে (%s) লেহেম শ্ৰমিকে বেছি পায়।' % show(total * y / (x + y)),
                '%s + %s = %s' % (show(share), show(total - share), show(total)))
    if kind == 'work_more_men':
        men, days, target = a
        return ('Men multiplied by days is the same work, so the second arrangement must give the same product.',
                'মানুহ x দিন = একেই কাম, গতিকে দ্বিতীয় সজ্জাৰো গুণফল একেই হব লাগে।',
                '%s x %s = %s; %s / %s = %s' % (show(men), show(days), show(men * days), show(men * days),
                                                show(target), show(men * days / target)),
                'Scaling the men by the day ratio the wrong way round (%s) shortens the job instead.' % show(
                    men * target / days),
                'দিনৰ অনুপাত ওলোটা দিশে ললে (%s) কাম চুটি হৈ যায়।' % show(men * target / days),
                '%s x %s = %s' % (show(men * days / target), show(target), show(men * days)))
    if kind == 'work_alternate':
        x, y = a
        pair = 1 / x + 1 / y
        return ('A and B together finish one pair of days worth 1/x + 1/y, and the job is divided by that pair.',
                'A আৰু B ৰ এযোৰ দিনত 1/x + 1/y কাম হয়, গোটেই কামক সেই যোৰেৰে হৰণ কৰা হয়।',
                '1/%s + 1/%s = %s; 2 / %s = %s' % (show(x), show(y), frac(pair), frac(pair),
                                                   show(2 / pair)),
                'Halving the sum of the two times (%s) ignores that only one of them works each day.' % show(
                    (x + y) / 4),
                'সময়ৰ যোগফল আধা কৰিলে (%s) দিনে এজনহে কাম কৰে বুলি পাহৰি যায়।' % show((x + y) / 4),
                '%s x %s = 2' % (show(2 / pair), frac(pair)))
    if kind == 'work_leave':
        both, together, more = a
        left = 1 - together / both
        return ('The pair finishes part of the job, and the remaining part is what the second worker then does alone.',
                'যুটিয়ে কামৰ এটা অংশ শেষ কৰে, বাকী অংশ দ্বিতীয়জনে অকলে কৰে।',
                '%s / %s = %s; 1 - %s = %s; %s / %s = %s' % (
                    show(together), show(both), frac(together / both), frac(together / both), frac(left),
                    show(more), frac(left), show(more / left)),
                'Crediting the pair rate to the lone worker (%s) is faster than the answer.' % show(more * left),
                'অকলশৰীয়া শ্ৰমিকক যুটিৰ হাৰ দিলে (%s) উত্তৰতকৈ খৰ হয়।' % show(more * left),
                '%s x %s = %s' % (show(more / left), frac(left), show(more)))
    if kind == 'work_efficiency_ratio':
        p, q, days = a
        return ('The pair rate is p + q parts in the given days, so one part takes that many days times (p + q) over p for A.',
                'যুটিৰ হাৰ = p + q অংশ, গতিকে A ৰ এটা অংশই (দিন x (p + q)) / p সময় লয়।',
                '%s + %s = %s; %s x %s / %s = %s' % (show(p), show(q), show(p + q), show(days), show(p + q),
                                                     show(p), show(days * (p + q) / p)),
                'Using B\'s share (%s) answers how long the slower worker needs.' % show(days * (p + q) / q),
                'B ৰ অংশ ললে (%s) লেহেম শ্ৰমিকৰ সময় ওলায়।' % show(days * (p + q) / q),
                '%s / %s = %s' % (show(days * (p + q) / p), show(days), frac((p + q) / p)))
    if kind == 'work_men_days':
        men, days, fewer = a
        return ('Men multiplied by days stays the same, so fewer men must take more days.',
                'মানুহ x দিন একেই থাকে, গতিকে কম মানুহে বেছি দিন লব।',
                '%s x %s = %s; %s / %s = %s' % (show(men), show(days), show(men * days), show(men * days),
                                                show(fewer), show(men * days / fewer)),
                'Sharing the days out as if men and days added (%s) would finish far too early.' % show(
                    days * fewer / men),
                'মানুহ আৰু দিন যোগ কৰাৰ দৰে ভগালে (%s) বহু সোনকালে শেষ হয়।' % show(days * fewer / men),
                '%s x %s = %s' % (show(men * days / fewer), show(fewer), show(men * days)))
    if kind == 'work_wages_three':
        x, y, z, total = a
        ra, rb, rc = 1 / x, 1 / y, 1 / z
        g = ra + rb + rc
        return ('Each share is the worker\'s one-day rate as a part of the three rates added.',
                'প্ৰতিজনৰ ভাগ = তেওঁৰ এক দিনৰ হাৰ ÷ তিনিওৰে হাৰৰ যোগফল।',
                '1/%s : 1/%s : 1/%s = %s : %s : %s; %s x %s / %s = %s' % (
                    show(x), show(y), show(z), show(y * z), show(x * z), show(x * y),
                    show(total), show(y * z), show(y * z + x * z + x * y), show(total * ra / g)),
                'Sharing by the days (%s) gives the slowest worker the largest part.' % show(
                    total * z / (x + y + z)),
                'দিনৰ অনুপাতত ভগালে (%s) আটাইতকৈ লেহেম শ্ৰমিকে সৰ্বাধিক পায়।' % show(total * z / (x + y + z)),
                '%s + %s + %s = %s' % (show(total * ra / g), show(total * rb / g), show(total * rc / g), show(total)))
    if kind == 'work_hours_ratio':
        h1, d1, h2, d2 = a
        return ('Work done is hours a day multiplied by the days, and the two products are then reduced.',
                'কৰা কাম = দিনে ঘণ্টা x দিন, তাৰ পিছত দুয়ো গুণফল সৰল কৰা হয়।',
                '%s x %s = %s; %s x %s = %s; %s : %s' % (
                    show(h1), show(d1), show(h1 * d1), show(h2), show(d2), show(h2 * d2),
                    show(h1 * d1), show(h2 * d2)),
                'Comparing the hours alone (%s : %s) leaves the days out of the work.' % (show(h1), show(h2)),
                'কেৱল ঘণ্টা তুলনা কৰিলে (%s : %s) দিনবোৰ বাদ পৰে।' % (show(h1), show(h2)),
                '%s x %s = %s = %s x %s' % (show(h1 * d1), '1', show(h1 * d1), show(h2 * d2 / (h1 * d1) * h1),
                                            show(h2 * d2 / (h1 * d1) * d1 / h1 * 0 + d2)))
    if kind == 'work_wages_daily':
        x, y, total, days = a
        ra, rb = 1 / x, 1 / y
        share = total * ra / (ra + rb)
        return ('The share is first worked out from the one-day rates, and then spread over the days worked.',
                'প্ৰথমে এক দিনৰ হাৰৰ পৰা ভাগ উলিয়াই তাৰ পিছত কৰা দিনত ভগোৱা হয়।',
                '%s x %s / %s = %s; %s / %s = %s' % (
                    show(total), show(y), show(x + y), show(share), show(share), show(days),
                    show(share / days)),
                'Dividing the whole payment by the days (%s) ignores that B earned a share too.' % show(
                    total / days),
                'গোটেই ধন দিনেৰে হৰণ কৰিলে (%s) B ৰ অংশ পাহৰি যায়।' % show(total / days),
                '%s x %s = %s' % (show(share / days), show(days), show(share)))
    if kind == 'work_clock':
        x, y, together = a
        done = together * (1 / x + 1 / y)
        left = 1 - done
        rest = left * y
        return ('The pair works for part of the time, and the lone worker adds the days needed for what is left.',
                'যুটিয়ে কিছু সময় কাম কৰে, বাকী কামৰ বাবে অকলশৰীয়া শ্ৰমিকে লগা দিন যোগ কৰে।',
                '%s x (1/%s + 1/%s) = %s; 1 - %s = %s; %s x %s = %s; %s + %s = %s' % (
                    show(together), show(x), show(y), frac(done), frac(done), frac(left), show(y), frac(left),
                    show(rest), show(together), show(rest), show(together + rest)),
                'Stopping at the pair\'s five days (%s) leaves the rest of the job undone.' % show(together),
                'যুটিৰ পাঁচ দিনতে ৰৈ গলে (%s) বাকী কাম অসম্পূৰ্ণ থাকে।' % show(together),
                '%s x %s = %s' % (show(rest), show(y), frac(left)))
    if kind == 'work_three_alone':
        ab, bc, ac = a
        rate = (1 / ab + 1 / ac - 1 / bc) / 2
        return ('Adding the pairs that contain A and taking away the pair without A leaves A\'s rate doubled.',
                'A থকা যুটিবোৰ যোগ কৰি A নথকা যুটি বাদ দিলে A ৰ হাৰ দুগুণ হৈ থাকে।',
                '1/%s + 1/%s - 1/%s = %s; %s / 2 = %s' % (
                    show(ab), show(ac), show(bc), frac(1 / ab + 1 / ac - 1 / bc),
                    frac(1 / ab + 1 / ac - 1 / bc), frac(rate)),
                'Forgetting to halve (%s) would credit A with twice the work.' % show(1 / rate / 2),
                'আধা কৰিবলৈ পাহৰিলে (%s) A ক দুগুণ কাম দিয়া হয়।' % show(1 / rate / 2),
                '%s x %s = 1' % (show(1 / rate), frac(rate)))
    if kind == 'work_more_days':
        factor, days = a
        return ('B is one part and A is 2.5 parts, so the pair is 3.5 parts of B\'s rate.',
                'B এটা অংশ আৰু A 2.5 অংশ, গতিকে যুটি B ৰ হাৰৰ 3.5 অংশ।',
                '%s + 1 = %s; %s x %s = %s' % (show(factor), show(factor + 1), show(factor + 1), show(days),
                                               show((factor + 1) * days)),
                'Multiplying by the factor alone (%s) leaves B out of the pair.' % show(factor * days),
                'কেৱল গুণকৰে পূৰণ কৰিলে (%s) যুটিৰ পৰা B বাদ পৰে।' % show(factor * days),
                '%s / %s = %s' % (show((factor + 1) * days), show(factor + 1), show(days)))
    if kind == 'work_remaining':
        x, y, worked = a
        done = worked * (1 / x + 1 / y)
        return ('The pair\'s one-day rate is multiplied by the days worked, and that part is taken from one.',
                'যুটিৰ এক দিনৰ হাৰ কৰা দিনৰে পূৰণ কৰি সেই অংশ একৰ পৰা বাদ দিয়া হয়।',
                '1/%s + 1/%s = %s; %s x %s = %s; 1 - %s = %s' % (
                    show(x), show(y), frac(1 / x + 1 / y), show(worked), frac(1 / x + 1 / y), frac(done),
                    frac(done), frac(1 - done)),
                'Reporting the part already done (%s) answers the opposite of the question.' % frac(done),
                'কৰা অংশকে (%s) দিলে প্ৰশ্নৰ ওলোটা উত্তৰ দিয়া হয়।' % frac(done),
                '%s + %s = 1' % (frac(done), frac(1 - done)))
    if kind == 'work_wages_three_c':
        x, y, z, total = a
        ra, rb, rc = 1 / x, 1 / y, 1 / z
        g = ra + rb + rc
        return ('C\'s share follows C\'s one-day rate, which is the smallest of the three.',
                'C ৰ ভাগ তেওঁৰ এক দিনৰ হাৰ অনুসাৰে হয়, যি তিনিওৰে ভিতৰত আটাইতকৈ সৰু।',
                '1/%s : 1/%s : 1/%s = %s : %s : %s; %s x %s / %s = %s' % (
                    show(x), show(y), show(z), show(y * z), show(x * z), show(x * y),
                    show(total), show(x * y), show(y * z + x * z + x * y), show(total * rc / g)),
                'Giving C the largest share (%s) would pay the slowest worker the most.' % show(total * ra / g),
                'C ক সৰ্বাধিক ভাগ দিলে (%s) লেহেম শ্ৰমিকে বেছি পায়।' % show(total * ra / g),
                '%s + %s + %s = %s' % (show(total * ra / g), show(total * rb / g), show(total * rc / g), show(total)))
    if kind == 'work_time_ratio':
        x, y = a
        return ('Efficiency is the reverse of the time, so the two times are simply turned round and reduced.',
                'কৰ্মদক্ষতা সময়ৰ ওলোটা, গতিকে সময় দুটা ওলোটাই সৰল কৰা হয়।',
                '%s : %s -> %s : %s' % (show(x), show(y), show(y), show(x)),
                'Repeating the time ratio (%s : %s) would say the slower worker is more efficient.' % (
                    show(x), show(y)),
                'সময়ৰ অনুপাতকে (%s : %s) দিলে লেহেম শ্ৰমিকক বেছি কৰ্মদক্ষ বুলি কোৱা হয়।' % (show(x), show(y)),
                '%s x %s = %s = %s x %s' % (show(y), show(x), show(x * y), show(x), show(y)))
    raise SystemExit('unknown kind %s' % kind)


def num(text):
    t = text.strip().replace('Rs', '').strip()
    if ':' in t:
        return t
    return Fraction(t.split(' ')[0])


def repair(qs):
    """Six rows answered a number their own stem already printed, and one remainder row repeated its key as a trap."""
    moves = {
        19: ('work_days_remaining', [24, 8, 30]),
        20: ('work_days_remaining', [30, 10, 60]),
        88: ('work_clock', [30, 45, 12]),
        89: ('work_clock', [36, 54, 10]),
        91: ('work_three_alone', [15, 20, 30]),
        94: ('work_three_alone', [28, 42, 63]),
    }
    for i, (kind, args) in moves.items():
        q = qs[i]
        assert q['_kind'] == kind, (i, q['_kind'])
        q['_args'] = args
        a, b, c = args
        if kind == 'work_days_remaining':
            q['q']['en'] = ('A can do a work in %d days. He works for %d days and leaves. B alone can do the work in '
                            '%d days. In how many days will B finish the remaining work?' % (a, b, c))
            q['q']['as'] = ('A য়ে %d দিনত কাম কৰিব পাৰে। %d দিন কাম কৰি তেওঁ যায়। B অকলে %d দিনত কাম কৰিব পাৰে। '
                            'বাকী কাম B য়ে কিমান দিনত শেষ কৰিব?' % (a, b, c))
        elif kind == 'work_clock':
            q['q']['en'] = ('A alone can do a work in %d days and B alone in %d days. They work together for %d days, '
                            'then A leaves. Find the total time taken to finish the work.' % (a, b, c))
            q['q']['as'] = ('A অকলে %d দিনত আৰু B অকলে %d দিনত কাম কৰিব পাৰে। %d দিন একেলগে কাম কৰি A য়ে এৰি যায়। '
                            'কাম শেষ কৰিবলৈ মুঠ সময় নিৰ্ণয় কৰা।' % (a, b, c))
        else:
            q['q']['en'] = ('A and B together can do a work in %d days, B and C in %d days, and A and C in %d days. '
                            'How long will A alone take?' % (a, b, c))
            q['q']['as'] = ('A আৰু B একেলগে %d দিনত, B আৰু C য়ে %d দিনত, A আৰু C য়ে %d দিনত কাম কৰিব পাৰে। '
                            'A অকলে কিমান দিন ল\'ব?' % (a, b, c))
        key = Fraction(calc(kind, args))
        spare = [key * 11 / 10, key * 9 / 10, key * 12 / 10]
        idx = q['correct']
        vals, j = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(Fraction(round(float(key))))
            else:
                vals.append(Fraction(round(float(spare[j]))))
                j += 1
        for o, v in zip(q['options'], vals):
            o['en'] = show(v) + ' days'
            o['as'] = show(v) + ' দিন'
    for q in qs:
        if q['_kind'] != 'work_remaining':
            continue
        x, y, worked = [Fraction(str(v)) for v in q['_args']]
        done = worked * (1 / x + 1 / y)
        key = 1 - done
        pool = [done, Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(3, 4), Fraction(2, 5)]
        spare = []
        for v in pool:
            if v != key and v not in spare:
                spare.append(v)
        spare = spare[:3]
        idx = q['correct']
        vals, j = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(key)
            else:
                vals.append(spare[j])
                j += 1
        for o, v in zip(q['options'], vals):
            o['en'] = o['as'] = frac(v)


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        kind = q['_kind']
        unit, unit_as = UNITS[kind]
        key = q['options'][q['correct']]['en'].strip()
        want = calc(kind, q['_args'])
        if isinstance(want, str):
            if key != want:
                bad.append((i, kind, key, want))
                continue
            new_key = want
        else:
            if abs(float(num(key)) - float(want)) > 0.005:
                bad.append((i, kind, key, show(want)))
                continue
            if kind == 'work_remaining':
                new_key = frac(want)
            elif unit == 'rupees':
                new_key = 'Rs ' + show(want)
            else:
                new_key = show(want) + (' ' + unit if unit else '')
        for o in q['options']:
            if isinstance(want, str):
                o['as'] = o['en'].strip()
            else:
                v = num(o['en'])
                if unit == 'rupees':
                    o['en'] = 'Rs ' + show(v)
                    o['as'] = show(v) + ' টকা'
                elif unit:
                    o['en'] = show(v) + ' ' + unit
                    o['as'] = show(v) + ' ' + unit_as
                else:
                    o['en'] = o['as'] = frac(v) if kind == 'work_remaining' else show(v)
        assert q['options'][q['correct']]['en'] == new_key, (i, new_key, q['options'][q['correct']]['en'])
        desc_en, desc_as, formula, slip_en, slip_as, check = build(kind, q['_args'], new_key)
        tail_en = ' days' if unit == 'days' else ''
        tail_as = ' দিন' if unit == 'days' else ''
        en = '%s %s%s. %s Check: "%s".' % (desc_en, formula, tail_en, slip_en, check)
        asm = '%s %s%s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, tail_as, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
