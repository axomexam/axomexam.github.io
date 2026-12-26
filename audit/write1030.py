"""Batch 1030: rebuild every time, speed and distance explanation and put a unit on every option."""
import json
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/time-speed-distance/question-001.json'

UNITS = {
    'tsd_speed': ('km/h', 'কি.মি./ঘণ্টা'),
    'tsd_time': ('hours', 'ঘণ্টা'),
    'tsd_distance': ('km', 'কি.মি.'),
    'tsd_unit': ('m/s', 'মি./ছেকেণ্ড'),
    'tsd_mps_kmh': ('km/h', 'কি.মি./ঘণ্টা'),
    'tsd_avg_dist': ('km/h', 'কি.মি./ঘণ্টা'),
    'tsd_avg_time': ('km/h', 'কি.মি./ঘণ্টা'),
    'tsd_opposite': ('s', 'ছেকেণ্ড'),
    'tsd_same': ('s', 'ছেকেণ্ড'),
    'tsd_pole': ('s', 'ছেকেণ্ড'),
    'tsd_platform': ('s', 'ছেকেণ্ড'),
    'tsd_late_early': ('km', 'কি.মি.'),
    'tsd_speed_ratio': ('', ''),
    'tsd_three_parts': ('km/h', 'কি.মি./ঘণ্টা'),
    'tsd_overtake': ('hours', 'ঘণ্টা'),
    'tsd_circular': ('s', 'ছেকেণ্ড'),
    'tsd_walk_bus': ('km', 'কি.মি.'),
    'tsd_speed_increase': ('%', 'শতাংশ'),
    'tsd_stoppage': ('minutes', 'মিনিট'),
    'tsd_two_parts': ('hours', 'ঘণ্টা'),
}


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % round(float(v), 2)).rstrip('0').rstrip('.')


def num(text):
    return Fraction(text.strip().split(' ')[0].rstrip('%'))


def calc(kind, a):
    a = [Fraction(str(x)) for x in a]
    if kind == 'tsd_speed':
        return a[0] / a[1]
    if kind == 'tsd_time':
        return a[0] / a[1]
    if kind == 'tsd_distance':
        return a[0] * a[1]
    if kind == 'tsd_unit':
        return a[0] * 5 / 18
    if kind == 'tsd_mps_kmh':
        return a[0] * 18 / 5
    if kind == 'tsd_avg_dist':
        return 2 * a[0] * a[1] / (a[0] + a[1])
    if kind == 'tsd_avg_time':
        return (a[0] + a[1]) / 2
    if kind == 'tsd_opposite':
        return (a[0] + a[1]) / (a[2] + a[3])
    if kind == 'tsd_same':
        return (a[0] + a[1]) / (a[2] - a[3])
    if kind == 'tsd_pole':
        return a[0] / a[1]
    if kind == 'tsd_platform':
        return (a[0] + a[1]) / a[2]
    if kind == 'tsd_late_early':
        s1, s2, t1, t2 = a
        return s1 * s2 * (t1 + t2) / (60 * (s2 - s1))
    if kind == 'tsd_speed_ratio':
        return '%d:%d' % (int(a[1]), int(a[0]))
    if kind == 'tsd_three_parts':
        x, y = a
        return 3 * x * y / (2 * x + y)
    if kind == 'tsd_overtake':
        s1, s2, lag = a
        return s2 * lag / (s2 - s1)
    if kind == 'tsd_circular':
        track, s1, s2 = a
        return track / (s1 + s2)
    if kind == 'tsd_walk_bus':
        v1, t1, v2, t2 = a
        return v1 * t1 + v2 * t2
    if kind == 'tsd_speed_increase':
        p = a[0]
        return p * 100 / (100 + p)
    if kind == 'tsd_stoppage':
        slower, faster = a
        return (faster - slower) / faster * 60
    if kind == 'tsd_two_parts':
        total, s1, s2 = a
        return total / (2 * s1) + total / (2 * s2)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    a = [Fraction(str(x)) for x in a]
    if kind == 'tsd_speed':
        d, t = a
        return ('Speed is the distance shared out over the hours, so the distance is divided by the time.',
                'গতি = দূৰত্ব ÷ সময়, গতিকে ঘণ্টাৰ ওপৰত দূৰত্ব ভগোৱা হয়।',
                '%s / %s = %s' % (show(d), show(t), show(d / t)),
                'Multiplying the two (%s) counts the distance twice instead of splitting it.' % show(d * t),
                'দূৰত্ব আৰু সময় পূৰণ কৰিলে (%s) দূৰত্ব দুবাৰ গণা হয়।' % show(d * t),
                '%s x %s = %s' % (show(d / t), show(t), show(d)))
    if kind == 'tsd_time':
        d, s = a
        return ('The time is the distance divided by the speed, because speed is the distance in one hour.',
                'সময় = দূৰত্ব ÷ গতি, কাৰণ গতি মানে এক ঘণ্টাৰ দূৰত্ব।',
                '%s / %s = %s' % (show(d), show(s), show(d / s)),
                'Multiplying distance by speed (%s) has no meaning in hours.' % show(d * s),
                'দূৰত্ব আৰু গতি পূৰণ কৰিলে (%s) ঘণ্টাৰ কোনো অৰ্থ নাথাকে।' % show(d * s),
                '%s x %s = %s' % (show(s), show(d / s), show(d)))
    if kind == 'tsd_distance':
        s, t = a
        return ('Distance is the speed multiplied by the hours, because the speed is repeated every hour.',
                'দূৰত্ব = গতি x ঘণ্টা, কাৰণ প্ৰতি ঘণ্টাত গতিখিনি পুনৰ ঘটি থাকে।',
                '%s x %s = %s' % (show(s), show(t), show(s * t)),
                'Dividing the speed by the time (%s) shortens the distance to one hour.' % show(s / t),
                'গতিক সময়ৰে হৰণ কৰিলে (%s) দূৰত্ব এক ঘণ্টালৈ সৰু হয়।' % show(s / t),
                '%s / %s = %s' % (show(s * t), show(t), show(s)))
    if kind == 'tsd_unit':
        v = a[0]
        return ('A kilometre is a thousand metres and an hour is three thousand six hundred seconds, so the factor is five over eighteen.',
                'এক কিলোমিটাৰ = এক হাজাৰ মিটাৰ আৰু এক ঘণ্টা = তিনি হাজাৰ ছশ ছেকেণ্ড, গতিকে গুণক 5/18।',
                '%s x 5 / 18 = %s' % (show(v), show(v * 5 / 18)),
                'Multiplying by 18/5 instead (%s) goes the other way, from metres per second to kilometres per hour.' % show(
                    v * 18 / 5),
                '18/5 ৰে পূৰণ কৰিলে (%s) ওলোটা দিশে যায়, মি./ছে. পৰা কি.মি./ঘণ্টালৈ।' % show(v * 18 / 5),
                '%s x 18 / 5 = %s' % (show(v * 5 / 18), show(v)))
    if kind == 'tsd_mps_kmh':
        v = a[0]
        return ('Metres per second become kilometres per hour by eighteen over five, the reverse of the other conversion.',
                'মি./ছে. পৰা কি.মি./ঘণ্টালৈ যাবলৈ 18/5 ৰে পূৰণ কৰা হয়, যি ওলোটা দিশৰ পৰিৱৰ্তন।',
                '%s x 18 / 5 = %s' % (show(v), show(v * 18 / 5)),
                'Using 5/18 instead (%s) shrinks the value, as if going to metres per second.' % show(v * 5 / 18),
                '5/18 ললে (%s) মান সৰু হয়, যেন মি./ছে. লৈ যোৱা হৈছে।' % show(v * 5 / 18),
                '%s x 5 / 18 = %s' % (show(v * 18 / 5), show(v)))
    if kind == 'tsd_avg_dist':
        s1, s2 = a
        return ('Equal distances at two speeds give the harmonic mean, not the plain average of the speeds.',
                'সমান দূৰত্বত দুটা গতি হলে হাৰমনিক গড় লাগে, গতিৰ সাধাৰণ গড় নহয়।',
                '2 x %s x %s / (%s + %s) = %s' % (show(s1), show(s2), show(s1), show(s2),
                                                  show(2 * s1 * s2 / (s1 + s2))),
                'The plain average (%s) is too fast, because the slower half takes more time.' % show((s1 + s2) / 2),
                'সাধাৰণ গড় (%s) বেছি, কাৰণ লেহেম আধা অংশত বেছি সময় লাগে।' % show((s1 + s2) / 2),
                '2 x %s x %s / %s = %s' % (show(s1), show(s2), show(s1 + s2),
                                            show(2 * s1 * s2 / (s1 + s2))))
    if kind == 'tsd_avg_time':
        s1, s2 = a
        return ('Equal times at two speeds make the plain average correct, because each speed holds for as long as the other.',
                'সমান সময়ত দুটা গতি হলে সাধাৰণ গড় শুদ্ধ, কাৰণ দুয়ো গতি সমান সময় থাকে।',
                '(%s + %s) / 2 = %s' % (show(s1), show(s2), show((s1 + s2) / 2)),
                'The harmonic mean (%s) belongs to equal distances, not equal times.' % show(2 * s1 * s2 / (s1 + s2)),
                'হাৰমনিক গড় (%s) সমান দূৰত্বৰ বাবে, সমান সময়ৰ নহয়।' % show(2 * s1 * s2 / (s1 + s2)),
                '%s x 2 = %s' % (show((s1 + s2) / 2), show(s1 + s2)))
    if kind == 'tsd_opposite':
        l1, l2, s1, s2 = a
        return ('Trains running towards each other close the gap at the sum of their speeds, and both lengths must be crossed.',
                'ওলোটা দিশে ধাৱমান ৰে’লৰ আপেক্ষিক গতি = গতি দুটাৰ যোগফল, আৰু দুয়োটা দীঘ পাৰ হব লাগে।',
                '%s + %s = %s; (%s + %s) / %s = %s' % (
                    show(l1), show(l2), show(l1 + l2), show(l1 + l2), '0', show(s1 + s2),
                    show((l1 + l2) / (s1 + s2))),
                'Using only one train length (%s) leaves the other train half uncrossed.' % show(
                    l1 / (s1 + s2)),
                'কেৱল এটা ৰে’লৰ দীঘ ললে (%s) আনখনৰ আধা অংশ নাপাৰ হয়।' % show(l1 / (s1 + s2)),
                '%s x %s = %s' % (show((l1 + l2) / (s1 + s2)), show(s1 + s2), show(l1 + l2)))
    if kind == 'tsd_same':
        l1, l2, s1, s2 = a
        return ('In the same direction the gap closes only at the difference of the speeds, and both lengths are crossed.',
                'একেই দিশত ব্যৱধান কেৱল গতিৰ পাৰ্থক্যৰ হাৰত কমে, আৰু দুয়োটা দীঘ পাৰ হব লাগে।',
                '%s - %s = %s; (%s + %s) / %s = %s' % (
                    show(s1), show(s2), show(s1 - s2), show(l1), show(l2), show(s1 - s2),
                    show((l1 + l2) / (s1 - s2))),
                'Adding the speeds (%s) would finish far too early, as if they ran towards each other.' % show(
                    (l1 + l2) / (s1 + s2)),
                'গতি যোগ কৰিলে (%s) বহু সোনকালে শেষ হয়, যেন ওলোটা দিশে ধাৱমান।' % show((l1 + l2) / (s1 + s2)),
                '%s x %s = %s' % (show((l1 + l2) / (s1 - s2)), show(s1 - s2), show(l1 + l2)))
    if kind == 'tsd_pole':
        l, s = a
        return ('A pole has no length, so the train has only to clear its own length.',
                'খুঁটিৰ দীঘ নাই, গতিকে ৰে’লে কেৱল নিজৰ দীঘ পাৰ হব লাগে।',
                '%s / %s = %s' % (show(l), show(s), show(l / s)),
                'Adding a platform length that does not exist would lengthen the time.',
                'নথকা প্লেটফৰ্মৰ দীঘ যোগ কৰিলে সময় বাঢ়ি যায়।',
                '%s x %s = %s' % (show(l / s), show(s), show(l)))
    if kind == 'tsd_platform':
        l, p, s = a
        return ('A platform must be cleared as well as the train, so the two lengths are added.',
                'প্লেটফৰ্ম আৰু ৰে’ল দুয়োটাই পাৰ হব লাগে, গতিকে দীঘ দুটা যোগ হয়।',
                '%s + %s = %s; %s / %s = %s' % (show(l), show(p), show(l + p), show(l + p), show(s),
                                                show((l + p) / s)),
                'Using the train length alone (%s) is the pole case, which is shorter.' % show(l / s),
                'কেৱল ৰে’লৰ দীঘ ললে (%s) খুঁটিৰ দৰে হয়, যি কম।' % show(l / s),
                '%s x %s = %s' % (show((l + p) / s), show(s), show(l + p)))
    if kind == 'tsd_late_early':
        s1, s2, t1, t2 = a
        d = s1 * s2 * (t1 + t2) / (60 * (s2 - s1))
        return ('The two runs differ in time by the minutes of lateness and earliness put together, and that gives the distance.',
                'দুয়োটা যাত্ৰাৰ সময়ৰ পাৰ্থক্য = দেৰি আৰু আগতীয়া মিনিটৰ যোগফল, তাৰ পৰাই দূৰত্ব পোৱা যায়।',
                '%s x %s x (%s + %s) / (60 x (%s - %s)) = %s' % (
                    show(s1), show(s2), show(t1), show(t2), show(s2), show(s1), show(d)),
                'Adding the two speeds (%s) would answer a speed, not the distance.' % show(s1 + s2),
                'গতি দুটা যোগ কৰিলে (%s) দূৰত্ব নহৈ গতি ওলায়।' % show(s1 + s2),
                '%s / %s = %s; %s / %s = %s' % (show(d), show(s1), show(d / s1), show(d), show(s2), show(d / s2)))
    if kind == 'tsd_speed_ratio':
        p, q = a
        return ('For the same distance the times turn round, so the slower vehicle takes the longer time.',
                'একেই দূৰত্বত সময় ওলোটা হয়, গতিকে লেহেম বাহনে বেছি সময় লয়।',
                '%s : %s -> %d : %d' % (show(p), show(q), int(q), int(p)),
                'Repeating the speed ratio (%d:%d) would say the slower vehicle is quicker.' % (int(p), int(q)),
                'গতিৰ অনুপাতকে দোহৰাই (%d:%d) লেহেম বাহনক খৰতকীয়া বুলি কোৱা হয়।' % (int(p), int(q)),
                '%s x %s = %s = %s x %s' % (show(p), show(q), show(p * q), show(q), show(p)))
    if kind == 'tsd_three_parts':
        x, y = a
        return ('One third at one speed and two thirds at another need the weighted time, which gives three times the product over the sum of the weights.',
                'এক-তৃতীয়াংশ এটা গতিত আৰু দুই-তৃতীয়াংশ আনটোত হলে ভাৰিত সময় লাগে, গতিতকৈ সময়ৰ ওজন বেছি।',
                '3 x %s x %s / (2 x %s + %s) = %s' % (show(x), show(y), show(x), show(y),
                                                      show(3 * x * y / (2 * x + y))),
                'The plain average (%s) ignores that two thirds of the journey is at the second speed.' % show(
                    (x + y) / 2),
                'সাধাৰণ গড় (%s) ললে দুই-তৃতীয়াংশ দ্বিতীয় গতিত যোৱা কথা পাহৰি যায়।' % show((x + y) / 2),
                '%s x 7 / 3 = %s' % (show(3 * x * y / (2 * x + y)), show(x * y * 7 / (2 * x + y))))
    if kind == 'tsd_overtake':
        s1, s2, lag = a
        return ('The follower closes only the gap that the leader built in the missing hours, at the difference of their speeds.',
                'পিছৰ গাড়ীয়ে আগৰ গাড়ীয়ে আগতীয়াকৈ যোৱা ব্যৱধানহে গতিৰ পাৰ্থক্যৰ হাৰত মোহাৰে।',
                '%s x %s = %s; %s / (%s - %s) = %s' % (
                    show(s1), show(lag), show(s1 * lag), show(s1 * lag), show(s2), show(s1),
                    show(s2 * lag / (s2 - s1))),
                'Dividing the gap by the faster speed alone (%s) forgets that the leader keeps moving.' % show(
                    s1 * lag / s2),
                'কেৱল খৰ গতিত ব্যৱধান ভগালে (%s) আগৰ গাড়ীও চলি থকা কথা পাহৰি যায়।' % show(s1 * lag / s2),
                '%s x %s + %s = %s x %s' % (show(s1), show(s2 * lag / (s2 - s1) + lag), show(0),
                                            show(s2), show(s2 * lag / (s2 - s1))))
    if kind == 'tsd_circular':
        track, s1, s2 = a
        return ('On a circular track the pair meets when the two speeds together have covered one full round.',
                'বৃত্তীয় পথত দুয়োৰে গতিৰ যোগফলে এটা সম্পূৰ্ণ পাক কৰিলে সিহঁত লগ হয়।',
                '%s + %s = %s; %s / %s = %s' % (show(s1), show(s2), show(s1 + s2), show(track),
                                                show(s1 + s2), show(track / (s1 + s2))),
                'Using the difference of the speeds (%s) is the same-direction case.' % show(track / (s1 - s2)),
                'গতিৰ পাৰ্থক্য ললে (%s) একেই দিশৰ ক্ষেত্ৰ হয়।' % show(track / (s1 - s2)),
                '%s x %s = %s' % (show(track / (s1 + s2)), show(s1 + s2), show(track)))
    if kind == 'tsd_walk_bus':
        v1, t1, v2, t2 = a
        return ('Each leg is speed times hours, and the two legs are added for the whole journey.',
                'প্ৰতিটো অংশ = গতি x ঘণ্টা, আৰু দুয়োটা অংশ যোগ কৰিলে গোটেই যাত্ৰা পোৱা যায়।',
                '%s x %s = %s; %s x %s = %s; %s + %s = %s' % (
                    show(v1), show(t1), show(v1 * t1), show(v2), show(t2), show(v2 * t2),
                    show(v1 * t1), show(v2 * t2), show(v1 * t1 + v2 * t2)),
                'Averaging the two speeds (%s) without the hours would lose the time split.' % show((v1 + v2) / 2),
                'ঘণ্টা নোহোৱাকৈ গতিৰ গড় ললে (%s) সময়ৰ ভাগ হেৰায়।' % show((v1 + v2) / 2),
                '%s / %s = %s; %s / %s = %s' % (show(v1 * t1), show(v1), show(t1), show(v2 * t2), show(v2),
                                                show(t2)))
    if kind == 'tsd_speed_increase':
        p = a[0]
        new = 100 + p
        return ('A speed increase of p per cent makes the new speed 100 + p, and the time falls in the same ratio.',
                'শতকৰা p গতি বৃদ্ধিত নতুন গতি 100 + p হয়, আৰু সময় সেই অনুপাতে কমে।',
                '%s x 100 / %s = %s' % (show(p), show(new), show(p * 100 / (100 + p))),
                'Answering the same p per cent (%s) would say time falls as much as speed rises.' % show(p),
                'একেই p শতাংশ (%s) উত্তৰ দিলে সময়ো সিমানেই কমা বুলি কোৱা হয়।' % show(p),
                '%s x %s / 100 = 100' % (show(new), show(100 - p * 100 / (100 + p))))
    if kind == 'tsd_stoppage':
        slower, faster = a
        return ('Running time lost in an hour is the gap between the two speeds as a part of the free-running speed.',
                'এক ঘণ্টাত হেৰোৱা সময় = গতি দুটাৰ ব্যৱধান, মুক্ত গতিৰ ভগ্নাংশ হিচাপে।',
                '(%s - %s) / %s x 60 = %s' % (show(faster), show(slower), show(faster),
                                              show((faster - slower) / faster * 60)),
                'Reading the speed gap itself (%s) as minutes needs the hour factor.' % show(faster - slower),
                'গতিৰ ব্যৱধানকেই (%s) মিনিট ধৰিলে ঘণ্টাৰ গুণক বাদ পৰে।' % show(faster - slower),
                '%s x %s / 60 = %s' % (show(slower), show(60 - (faster - slower) / faster * 60),
                                        show(slower * (60 - (faster - slower) / faster * 60) / 60)))
    if kind == 'tsd_two_parts':
        total, s1, s2 = a
        return ('Each half is divided by its own speed, and the two times are added.',
                'প্ৰতিটো আধা নিজৰ গতিৰে হৰণ কৰি সময় দুটা যোগ কৰা হয়।',
                '%s / 2 = %s; %s / %s = %s; %s / %s = %s; %s' % (
                    show(total), show(total / 2), show(total / 2), show(s1), show(total / (2 * s1)),
                    show(total / 2), show(s2), show(total / (2 * s2)),
                    show(total / (2 * s1) + total / (2 * s2))),
                'Dividing the whole distance by the average speed (%s) is right only when both halves take equal time.' % show(
                    total / ((s1 + s2) / 2)),
                'গোটেই দূৰত্বক গড় গতিৰে হৰণ কৰা (%s) কেৱল সমান সময় হ’লেহে শুদ্ধ।' % show(
                    total / ((s1 + s2) / 2)),
                '%s x %s = %s; %s x %s = %s' % (show(s1), show(total / (2 * s1)), show(total / 2),
                                                show(s2), show(total / (2 * s2)), show(total / 2)))
    raise SystemExit('unknown kind %s' % kind)


def repair(qs):
    """One late-and-early row answered 90 km while its own stem said 90 km/h, so the stem carried the answer."""
    q = qs[69]
    assert q['_kind'] == 'tsd_late_early'
    s1, s2, t1, t2 = 50, 80, 20, 10
    q['_args'] = [s1, s2, t1, t2]
    q['q']['en'] = ('A man travelling at %d km/h reaches %d minutes late, and at %d km/h reaches %d minutes early. '
                    'Find the distance.' % (s1, t1, s2, t2))
    q['q']['as'] = ('এজন মানুহে %d কি.মি./ঘণ্টা বেগেৰে গলে %d মিনিট পলমকৈ আৰু %d কি.মি./ঘণ্টা বেগেৰে গলে %d মিনিট '
                    'সোনকালে পাওঁক। দূৰত্ব উলিয়াওক।' % (s1, t1, s2, t2))
    key = Fraction(s1 * s2 * (t1 + t2), 60 * (s2 - s1))
    spare = [key * 11 / 10, key * 9 / 10, key * 12 / 10]
    idx = q['correct']
    vals, j = [], 0
    for pos in range(4):
        if pos == idx:
            vals.append(key)
        else:
            vals.append(spare[j])
            j += 1
    for o, v in zip(q['options'], vals):
        o['en'] = show(v) + ' km'
        o['as'] = show(v) + ' কি.মি.'


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        kind = q['_kind']
        unit, unit_as = UNITS[kind]
        want = calc(kind, q['_args'])
        key = q['options'][q['correct']]['en'].strip()
        if isinstance(want, str):
            if key.replace(' ', '') != want.replace(' ', ''):
                bad.append((i, kind, key, want))
                continue
            new_key = want
        else:
            if abs(float(num(key)) - float(want)) > 0.005:
                bad.append((i, kind, key, show(want)))
                continue
            new_key = show(want) + '%' if unit == '%' else show(want) + (' ' + unit if unit else '')
        if isinstance(want, str):
            for o in q['options']:
                o['as'] = o['en'].strip()
        else:
            for o in q['options']:
                shown = show(num(o['en']))
                if unit == '%':
                    o['en'], o['as'] = shown + '%', shown + ' ' + unit_as
                elif unit:
                    o['en'], o['as'] = shown + ' ' + unit, shown + ' ' + unit_as
                else:
                    o['en'] = o['as'] = shown
            assert q['options'][q['correct']]['en'] == new_key, (i, new_key, q['options'][q['correct']]['en'])
        desc_en, desc_as, formula, slip_en, slip_as, check = build(kind, q['_args'], new_key)
        tail_en = '' if unit in ('', '%') else ' ' + unit
        tail_as = '' if unit_as in ('', 'শতাংশ') else ' ' + unit_as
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
