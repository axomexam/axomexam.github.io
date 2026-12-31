"""Rebuild the time-speed-distance explanations from each row's own arithmetic.

    python3 audit/gen_tsd.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    val = '%.2f' % float(fr)
    if '.' in val:
        val = val.rstrip('0').rstrip('.')
    return val


def num(t):
    t = t.strip()
    for suf in (' km/h', ' m/s', ' km', ' hours', ' h', ' s', ' minutes'):
        t = t.replace(suf, '')
    try:
        return Fr(t)
    except Exception:
        return None


def solve(s):
    t = s.lower()
    n = [Fr(x) for x in re.findall(r'\d+(?:\.\d+)?', s)]
    if 'walks at' in t:
        m = re.findall(r'(\d+) minutes? (late|early)', s)
        v = [Fr(int(x)) for x in re.findall(r'at (\d+) km/h', s, re.I)]
        return 'lateearly', (v[0], Fr(int(m[0][0])) / 60, v[1], Fr(int(m[1][0])) / 60)
    if 'in 5 hours at 60' in t:
        return 'faster', (n[0], n[1], n[2])
    if 'convert' in t:
        return 'conv', (n[0],)
    if 'relative speed' in t:
        return ('rel_same' if 'same direction' in t else 'rel_towards'), (n[0], n[1])
    if 'returns at' in t:
        return 'avg', (n[0], n[1])
    if 'find the distance covered' in t:
        return 'dist', (n[0], n[1])
    if 'difference in time' in t:
        return 'dt', (n[0], n[1], n[2])
    if 'will they meet' in t:
        return 'meet', (n[0], n[1], n[2])
    if 'late' in t and 'early' in t:
        pairs = re.findall(r'at (\d+) km/h (?:he )?reaches (?:his destination )?(\d+) hour', s, re.I)
        return 'lateearly', (Fr(int(pairs[0][0])), Fr(int(pairs[0][1])), Fr(int(pairs[1][0])), Fr(int(pairs[1][1])))
    if 'find the total time' in t:
        return 'tt', (n[0], n[1], n[2], n[3])
    if 'circular track' in t:
        return 'track', (n[0], n[1], n[2])
    if 'how far does the slower' in t:
        m = re.search(r'ratio (\d+) : (\d+)', s, re.I)
        d = re.search(r'distance between the towns is (\d+) km', s, re.I)
        return 'ratio_d', (Fr(int(m.group(1))), Fr(int(m.group(2))), Fr(int(d.group(1))))
    if 'ratio of speeds' in t:
        m = re.search(r'ratio of speeds of two cars is (\d+) : (\d+)', s, re.I)
        h = re.search(r'takes (\d+) hour', s, re.I)
        return 'ratio_t', (Fr(int(m.group(1))), Fr(int(m.group(2))), Fr(int(h.group(1))))
    return '?', (s,)


def answer(kind, a):
    if kind == 'conv':
        return a[0] * Fr(5, 18)
    if kind == 'dist':
        return a[0] * a[1]
    if kind == 'avg':
        return 2 * a[0] * a[1] / (a[0] + a[1])
    if kind == 'rel_same':
        return abs(a[0] - a[1])
    if kind == 'rel_towards':
        return a[0] + a[1]
    if kind == 'dt':
        return abs(a[0] / a[1] - a[0] / a[2])
    if kind == 'meet':
        return a[0] / (a[1] + a[2])
    if kind == 'lateearly':
        return (a[1] + a[3]) / (1 / a[0] - 1 / a[2])
    if kind == 'tt':
        return a[0] / a[1] + a[2] / a[3]
    if kind == 'track':
        return a[0] / (a[1] - a[2])
    if kind == 'ratio_d':
        return a[2] * a[0] / (a[0] + a[1])
    if kind == 'ratio_t':
        return a[2] * a[0] / (a[1] - a[0])
    return a[1] * a[0] / a[2]


UNIT_AS = {'km': 'কিমি', 'km/h': 'কিমি/ঘণ্টা', 'm/s': 'মি/ছে', 'hour(s)': 'ঘণ্টা', 'second(s)': 'ছেকেণ্ড'}


def unit(kind):
    if kind in ('conv',):
        return 'm/s'
    if kind in ('dist', 'lateearly'):
        return 'km'
    if kind in ('avg', 'rel_same', 'rel_towards'):
        return 'km/h'
    if kind in ('dt', 'meet', 'tt', 'track'):
        return 'hour(s)' if kind != 'track' else 'second(s)'
    if kind == 'ratio_d':
        return 'km'
    if kind == 'ratio_t':
        return 'hour(s)'
    return 'km/h'


def slips(kind, a):
    if kind == 'conv':
        v = a[0]
        return [(('the speed multiplied by 18/5 instead of 5/18', 'বেগ 5/18 ৰ সলনি 18/5 ৰে পূৰণ কৰা'),
                 v * 18 / 5),
                (('half the speed, which is neither unit', 'বেগৰ আধা, যি কোনো এককেই নহয়'), v / 2),
                (('the speed divided by 3.6 and then rounded up', 'বেগ 3.6 ৰে হৰণ কৰি ওপৰলৈ ঘূৰোৱা'),
                 v * Fr(5, 18) + 2)]
    if kind == 'dist':
        v, t = a
        return [(('speed and time added instead of multiplied', 'বেগ আৰু সময় পূৰণ নকৰি যোগ কৰা'), v + t),
                (('half of speed times time', 'বেগ x সময়ৰ আধা'), v * t / 2),
                (('twice speed times time', 'বেগ x সময়ৰ দুগুণ'), 2 * v * t)]
    if kind == 'avg':
        x, y = a
        return [(('the arithmetic mean of the two speeds', 'দুয়ো বেগৰ সাধাৰণ গড়'), (x + y) / 2),
                (('the two speeds added', 'দুয়ো বেগ যোগ কৰা'), x + y),
                (('the slower speed less the difference', 'লেহেম বেগৰ পৰা পাৰ্থক্য বাদ দিয়া'), x - (y - x))]
    if kind == 'rel_same':
        x, y = a
        return [(('the two speeds added, as if they met head on', 'দুয়ো বেগ যোগ, যেন পৰস্পৰৰ ফালে আহিছে'),
                 x + y),
                (('the faster speed alone', 'মাত্ৰ দ্ৰুত বেগ'), max(x, y)),
                (('the slower speed alone', 'মাত্ৰ লেহেম বেগ'), min(x, y))]
    if kind == 'rel_towards':
        x, y = a
        return [(('the two speeds subtracted, as if they went the same way', 'দুয়ো বেগ বিয়োগ, যেন একে দিশত'),
                 abs(x - y)),
                (('the faster speed alone', 'মাত্ৰ দ্ৰুত বেগ'), max(x, y)),
                (('the slower speed alone', 'মাত্ৰ লেহেম বেগ'), min(x, y))]
    if kind == 'dt':
        d, x, y = a
        return [(('the two times added', 'দুয়ো সময় যোগ কৰা'), d / x + d / y),
                (('the distance divided by the sum of the speeds', 'দূৰত্বক বেগৰ যোগফলেৰে হৰণ কৰা'),
                 d / (x + y)),
                (('the distance divided by the faster speed', 'দূৰত্বক দ্ৰুত বেগেৰে হৰণ কৰা'), d / max(x, y))]
    if kind == 'meet':
        d, x, y = a
        return [(('the distance divided by the difference of the speeds', 'দূৰত্বক বেগৰ পাৰ্থক্যৰে হৰণ কৰা'),
                 d / abs(x - y)),
                (('the distance divided by the faster speed', 'দূৰত্বক দ্ৰুত বেগেৰে হৰণ কৰা'), d / max(x, y)),
                (('the distance divided by the slower speed', 'দূৰত্বক লেহেম বেগেৰে হৰণ কৰা'), d / min(x, y))]
    if kind == 'lateearly':
        x, s1, y, s2 = a
        full = (s1 + s2) / (1 / x - 1 / y)
        return [(('the gap counted once instead of twice', 'ব্যৱধান এবাৰহে ধৰা, দুবাৰৰ সলনি'), full / 2),
                (('the slower speed times the late margin', 'লেহেম বেগ x দেৰিৰ ব্যৱধান'), x * s1),
                (('the faster speed times the early margin', 'দ্ৰুত বেগ x আগতীয়াৰ ব্যৱধান'), y * s2)]
    if kind == 'tt':
        d1, v1, d2, v2 = a
        return [(('the whole distance divided by the sum of the speeds', 'গোটেই দূৰত্বক বেগৰ যোগফলেৰে হৰণ কৰা'),
                 (d1 + d2) / (v1 + v2)),
                (('each distance divided by the other speed', 'প্ৰতিটো দূৰত্ব আনটো বেগেৰে হৰণ কৰা'),
                 d1 / v2 + d2 / v1),
                (('the first leg only', 'মাত্ৰ প্ৰথম ভাগ'), d1 / v1)]
    if kind == 'track':
        L, x, y = a
        return [(('the length divided by the sum of the speeds', 'পথৰ দৈৰ্ঘ্যক বেগৰ যোগফলেৰে হৰণ কৰা'),
                 L / (x + y)),
                (('the length divided by the faster speed', 'দৈৰ্ঘ্যক দ্ৰুত বেগেৰে হৰণ কৰা'), L / x),
                (('twice the length divided by the speed difference', 'দৈৰ্ঘ্যৰ দুগুণক বেগৰ পাৰ্থক্যৰে হৰণ কৰা'),
                 2 * L / (x - y))]
    if kind == 'ratio_d':
        p, q, D = a
        return [(('the faster car share, D x q/(p+q)', 'দ্ৰুত গাড়ীৰ অংশ, D x q/(p+q)'), D * q / (p + q)),
                (('the distance halved', 'দূৰত্বৰ আধা'), D / 2),
                (('the distance times p/q', 'দূৰত্ব x p/q'), D * p / q)]
    if kind == 'ratio_t':
        p, q, t = a
        return [(('the slower car time, t x q/(q-p)', 'লেহেম গাড়ীৰ সময়, t x q/(q-p)'), t * q / (q - p)),
                (('the gap itself', 'ব্যৱধানটোৱেই'), t),
                (('t x p/(q-p), one unit too few', 't x p/(q-p), এভাগ কম'), t * p / (q - p))]
    v1, t1, t2 = a
    return [(('the speed scaled the wrong way', 'বেগ ওলোটা ক্ৰমত মাপ কৰা'), v1 * t2 / t1),
            (('the two times added to the speed', 'বেগত দুয়ো সময় যোগ কৰা'), v1 + t1),
            (('the distance of the first trip', 'প্ৰথম যাত্ৰাৰ দূৰত্ব'), v1 * t1)]


def wrongs(kind, a, opts, key, ans, u):
    cands = slips(kind, a)
    ua = UNIT_AS[u]
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        v = o['_val']
        name = None
        for nm, val in cands:
            if v is None or val is None:
                continue
            if abs(Fr(v) - Fr(val)) <= Fr(1, 100):
                name = nm
                break
        if name is None:
            if v is None:
                name = ('not a value this row can give', 'এই শাৰীয়ে দিব নোৱাৰা মান')
            else:
                gap = abs(Fr(v) - Fr(ans))
                name = ('off by %s %s from the value the row gives' % (f(gap), u),
                        'শাৰীয়ে দিয়া মানৰ পৰা %s %s ব্যৱধানত' % (f(gap), ua))
        elif isinstance(name, str):
            name = (name, name)
        bits.append('%s is %s' % (o['en'], name[0]))
        bits_as.append('%s হৈছে %s' % (o['as'], name[1]))
    return '; '.join(bits), '; '.join(bits_as)


def explain(kind, a, ans, opts, key):
    if kind == 'conv':
        v = a[0]
        en = ("One kilometre is 1000 m and one hour is 3600 s, so 1 km/h = 1000/3600 = 5/18 m/s. Multiplying %s by "
              "5/18 gives %s m/s. The fraction is below one, so the number in m/s must come out smaller than the "
              "number in km/h, and every option larger than %s is out before any division. ") % (f(v), f(ans), f(v))
        as_ = ("এক কিলোমিটাৰ 1000 মি আৰু এক ঘণ্টা 3600 ছেকেণ্ড, গতিকে 1 কিমি/ঘণ্টা = 1000/3600 = 5/18 মি/ছে। %s ক 5/18 ৰে "
               "পূৰণ কৰিলে %s মি/ছে পোৱা যায়। ভগ্নাংশটো একতকৈ সৰু, গতিকে মি/ছে ৰ সংখ্যা কিমি/ঘণ্টাৰ সংখ্যাতকৈ সৰু "
               "হ'ব লাগিব, আৰু %s তকৈ ডাঙৰ যিকোনো বিকল্প হৰণৰ আগতেই বাদ। ") % (f(v), f(ans), f(v))
    elif kind == 'dist':
        v, t = a
        en = ("Distance is speed multiplied by time, so %s km/h for %s hours covers %s x %s = %s km. The two given "
              "numbers have different units, speed and time, and only multiplication turns them into a distance. ") % (
            f(v), f(t), f(v), f(t), f(ans))
        as_ = ("দূৰত্ব = বেগ x সময়, গতিকে %s কিমি/ঘণ্টা বেগেৰে %s ঘণ্টাত %s x %s = %s কিমি অতিক্ৰম হয়। দিয়া দুটা "
               "সংখ্যাৰ একক বেলেগ, বেগ আৰু সময়, আৰু মাত্ৰ পূৰণেহে সিহঁতক দূৰত্বলৈ ৰূপান্তৰ কৰে। ") % (
            f(v), f(t), f(v), f(t), f(ans))
    elif kind == 'avg':
        x, y = a
        en = ("The two halves of the journey cover the same distance at different speeds, so the average is the "
              "harmonic mean, 2xy/(x + y), not the plain average of the speeds. Here 2 x %s x %s ÷ (%s + %s) = %s km/h. "
              "The arithmetic mean would be %s, which is too high because more time is spent at the slower speed. ") % (
            f(x), f(y), f(x), f(y), f(ans), f((x + y) / 2))
        as_ = ("যাত্ৰাৰ দুয়ো আধা একেই দূৰত্ব বেলেগ বেগেৰে যায়, গতিকে গড় হৈছে হাৰমনিক গড়, 2xy/(x + y), বেগ দুটাৰ সাধাৰণ "
               "গড় নহয়। ইয়াত 2 x %s x %s ÷ (%s + %s) = %s কিমি/ঘণ্টা। সাধাৰণ গড় হ'লে %s হয়, যি বেছি, কাৰণ লেহেম "
               "বেগত বেছি সময় যায়। ") % (f(x), f(y), f(x), f(y), f(ans), f((x + y) / 2))
    elif kind == 'rel_same':
        x, y = a
        en = ("Two bodies moving the same way close the gap at the difference of their speeds, so the relative speed is "
              "%s - %s = %s km/h. Adding the two speeds is the head-on case, not this one, and using either speed alone "
              "would leave the other car standing still. ") % (f(max(x, y)), f(min(x, y)), f(ans))
        as_ = ("একে দিশত গৈ থকা দুটা বস্তুৰ মাজৰ ব্যৱধান সিহঁতৰ বেগৰ পাৰ্থক্যৰ হাৰত কমে, গতিকে আপেক্ষিক বেগ %s - %s = "
               "%s কিমি/ঘণ্টা। দুয়ো বেগ যোগ কৰাটো ইখন নহয়, পৰস্পৰৰ ফালে অহা অৱস্থা; আৰু এটা বেগৰে হ'লে আনখন গাড়ী "
               "স্থিৰ বুলি ধৰা হয়। ") % (f(max(x, y)), f(min(x, y)), f(ans))
    elif kind == 'rel_towards':
        x, y = a
        en = ("Two bodies moving towards each other close the gap at the sum of their speeds, so the relative speed is "
              "%s + %s = %s km/h. Subtracting them is the same-direction case, where the faster car pulls away slowly. ") % (
            f(x), f(y), f(ans))
        as_ = ("পৰস্পৰৰ ফালে অহা দুটা বস্তুৰ মাজৰ ব্যৱধান সিহঁতৰ বেগৰ যোগফলৰ হাৰত কমে, গতিকে আপেক্ষিক বেগ %s + %s = "
               "%s কিমি/ঘণ্টা। বিয়োগ কৰাটো একে দিশৰ ক্ষেত্ৰ, য'ত দ্ৰুত গাড়ীখনে লাহে লাহে আঁতৰি যায়। ") % (
            f(x), f(y), f(ans))
    elif kind == 'dt':
        d, x, y = a
        en = ("Each car covers the same %s km, so their times are %s ÷ %s = %s hours and %s ÷ %s = %s hours. The "
              "difference is %s hours. Adding the two times gives the total, not the gap, and the question asks only "
              "for the gap. ") % (
            f(d), f(d), f(x), f(d / x), f(d), f(y), f(d / y), f(ans))
        as_ = ("প্ৰতিখন গাড়ীয়ে একেই %s কিমি যায়, গতিকে সিহঁতৰ সময় %s ÷ %s = %s ঘণ্টা আৰু %s ÷ %s = %s ঘণ্টা। পাৰ্থক্য "
               "%s ঘণ্টা। দুয়ো সময় যোগ কৰিলে মুঠ সময় পোৱা যায়, ব্যৱধান নহয়, আৰু প্ৰশ্নত মাত্ৰ ব্যৱধানহে সোধা হৈছে। ") % (
            f(d), f(d), f(x), f(d / x), f(d), f(y), f(d / y), f(ans))
    elif kind == 'meet':
        d, x, y = a
        en = ("The two cars close the %s km together, so the gap falls at %s + %s = %s km/h and the meeting time is "
              "%s ÷ %s = %s hours. Dividing by the difference of the speeds would answer a chase, not a meeting. ") % (
            f(d), f(x), f(y), f(x + y), f(d), f(x + y), f(ans))
        as_ = ("দুয়ো গাড়ীয়ে মিলি %s কিমি ব্যৱধান কমায়, গতিকে ব্যৱধান %s + %s = %s কিমি/ঘণ্টা হাৰত কমে আৰু লগ পোৱাৰ সময় "
               "%s ÷ %s = %s ঘণ্টা। বেগৰ পাৰ্থক্যৰে হৰণ কৰিলে খেদা-যাত্ৰাৰ উত্তৰ পোৱা যায়, লগ পোৱাৰ নহয়। ") % (
            f(d), f(x), f(y), f(x + y), f(d), f(x + y), f(ans))
    elif kind == 'lateearly':
        x, s1, y, s2 = a
        gap = s1 + s2

        def margin(v):
            if v.denominator != 1:
                return ('%s minutes' % f(v * 60), '%s মিনিট' % f(v * 60))
            return ('%s hour(s)' % f(v), '%s ঘণ্টা' % f(v))

        def gap_txt(v):
            if v.denominator != 1:
                return ('%s minutes, that is %s hour' % (f(v * 60), f(v)),
                        '%s মিনিট, অৰ্থাৎ %s ঘণ্টা' % (f(v * 60), f(v)))
            return ('%s hour(s)' % f(v), '%s ঘণ্টা' % f(v))
        en = ("At %s km/h the man is %s late and at %s km/h he is %s early, so the two journey times differ by %s plus "
              "%s, which is %s. With d for the distance, d/%s - d/%s = %s, which gives d = %s km. The two margins add "
              "because one falls after the scheduled time and the other before it. ") % (
            f(x), margin(s1)[0], f(y), margin(s2)[0], margin(s1)[0], margin(s2)[0], gap_txt(gap)[0], f(x), f(y),
            f(gap), f(ans))
        as_ = ("%s কিমি/ঘণ্টাত মানুহটো %s দেৰি আৰু %s কিমি/ঘণ্টাত %s আগতীয়া, গতিকে দুয়ো যাত্ৰাৰ সময়ৰ পাৰ্থক্য %s যোগ %s, "
               "অৰ্থাৎ %s। দূৰত্ব d ধৰিলে d/%s - d/%s = %s, যাৰ পৰা d = %s কিমি। দুয়ো ব্যৱধান যোগ হয়, কাৰণ এটা "
               "নিৰ্ধাৰিত সময়ৰ পিছফালে আৰু আনটো আগফালে। ") % (
            f(x), margin(s1)[1], f(y), margin(s2)[1], margin(s1)[1], margin(s2)[1], gap_txt(gap)[1], f(x), f(y),
            f(gap), f(ans))
    elif kind == 'tt':
        d1, v1, d2, v2 = a
        en = ("The two legs are covered one after the other, so their times add: %s ÷ %s = %s hours and %s ÷ %s = %s "
              "hours, giving %s hours in all. Averaging the speeds or dividing the whole distance by the sum of the "
              "speeds throws away the fact that each speed lasted for a different distance. ") % (
            f(d1), f(v1), f(d1 / v1), f(d2), f(v2), f(d2 / v2), f(ans))
        as_ = ("দুয়ো ভাগ একেৰাহে যায়, গতিকে সময়বোৰ যোগ হয়: %s ÷ %s = %s ঘণ্টা আৰু %s ÷ %s = %s ঘণ্টা, মুঠ %s ঘণ্টা। "
               "বেগৰ গড় ল'লে বা গোটেই দূৰত্বক বেগৰ যোগফলেৰে হৰণ কৰিলে প্ৰতিটো বেগ বেলেগ দূৰত্বলৈ আছিল বুলি তথ্যটো "
               "হেৰায়। ") % (f(d1), f(v1), f(d1 / v1), f(d2), f(v2), f(d2 / v2), f(ans))
    elif kind == 'track':
        L, x, y = a
        en = ("The faster runner gains on the slower one at %s - %s = %s m/s, so one full lap of %s m is made up in "
              "%s ÷ %s = %s seconds. On a circular track the faster runner overtakes again after gaining exactly one "
              "lap, not after covering the whole track alone. ") % (
            f(x), f(y), f(x - y), f(L), f(L), f(x - y), f(ans))
        as_ = ("দ্ৰুত দৌৰবিদজনে %s - %s = %s মি/ছে হাৰত আগবাঢ়ে, গতিকে %s মি ৰ এটা পূৰ্ণ পাক %s ÷ %s = %s ছেকেণ্ডত "
               "পূৰ হয়। বৃত্তাকাৰ পথত দ্ৰুতজনে ঠিক এটা পাক আগবঢ়াৰ পিছতহে আকৌ চেৰাই যায়, নিজে গোটেই পথ অতিক্ৰম কৰাৰ "
               "পিছত নহয়। ") % (f(x), f(y), f(x - y), f(L), f(L), f(x - y), f(ans))
    elif kind == 'ratio_d':
        p, q, D = a
        en = ("The two cars share the %s km in the ratio of their speeds, %s : %s, so the whole road is %s + %s = %s "
              "parts and one part is %s ÷ %s = %s km. The slower car takes %s parts, which is %s km. The faster car "
              "takes the larger share, %s km, and that is the trap in this row. ") % (
            f(D), f(p), f(q), f(p), f(q), f(p + q), f(D), f(p + q), f(D / (p + q)), f(p), f(ans), f(D * q / (p + q)))
        as_ = ("দুয়ো গাড়ীয়ে %s কিমি বেগৰ অনুপাত %s : %s ত ভাগ কৰে, গতিকে গোটেই পথ %s + %s = %s ভাগ আৰু এভাগ %s ÷ %s = "
               "%s কিমি। লেহেম গাড়ীয়ে %s ভাগ লয়, অৰ্থাৎ %s কিমি। দ্ৰুত গাড়ীয়ে ডাঙৰ অংশ %s কিমি লয়, সেইয়াই এই "
               "শাৰীৰ ফান্দ। ") % (f(D), f(p), f(q), f(p), f(q), f(p + q), f(D), f(p + q), f(D / (p + q)), f(p),
                                  f(ans), f(D * q / (p + q)))
    elif kind == 'ratio_t':
        p, q, t = a
        en = ("Time is inversely proportional to speed, so speeds in the ratio %s : %s mean times in the ratio %s : %s. "
              "The slower car's time is the larger, and it exceeds the faster car's by one part, which the row gives as "
              "%s hour(s). One part is %s hour(s), so the faster car needs %s x %s = %s hours. ") % (
            f(p), f(q), f(q), f(p), f(t), f(t), f(p), f(t), f(ans))
        as_ = ("সময় বেগৰ ব্যস্তানুপাতিক, গতিকে %s : %s বেগৰ অনুপাতৰ অৰ্থ সময়ৰ অনুপাত %s : %s। লেহেম গাড়ীৰ সময় ডাঙৰ, "
               "আৰু সেয়া দ্ৰুত গাড়ীৰ সময়তকৈ এভাগে বেছি, যাক শাৰীয়ে %s ঘণ্টা দিছে। এভাগ = %s ঘণ্টা, গতিকে দ্ৰুত গাড়ীৰ "
               "সময় %s x %s = %s ঘণ্টা। ") % (f(p), f(q), f(q), f(p), f(t), f(t), f(p), f(t), f(ans))
    else:
        v1, t1, t2 = a
        en = ("The distance is fixed, so speed and time are inversely proportional: %s x %s = %s km, and the same "
              "distance in %s hours needs %s ÷ %s = %s km/h. Multiplying the old speed by the ratio of the times the "
              "wrong way round would slow the car down instead of speeding it up. ") % (
            f(v1), f(t1), f(v1 * t1), f(t2), f(v1 * t1), f(t2), f(ans))
        as_ = ("দূৰত্ব স্থিৰ, গতিকে বেগ আৰু সময় ব্যস্তানুপাতিক: %s x %s = %s কিমি, আৰু একেই দূৰত্ব %s ঘণ্টাত যাবলৈ "
               "%s ÷ %s = %s কিমি/ঘণ্টা লাগে। সময়ৰ অনুপাত ওলোটা কৰি পুৰণি বেগত পূৰণ কৰিলে গাড়ীখনে বেগ বঢ়োৱাৰ সলনি "
               "লেহেমীয়া হয়। ") % (f(v1), f(t1), f(v1 * t1), f(t2), f(v1 * t1), f(t2), f(ans))

    u = unit(kind)
    w_en, w_as = wrongs(kind, a, opts, key, ans, u)
    if kind == 'lateearly':
        check_en = 'Check: d = %s %s makes the two margins come out exactly as the row states, and no other option does.' % (
            f(ans), u)
        check_as = "পৰীক্ষা: d = %s %s হ'লে দুয়ো ব্যৱধান শাৰীত দিয়াৰ দৰেই হয়, আন কোনো বিকল্পই নহয়।" % (f(ans), UNIT_AS[u])
    else:
        check_en = 'Check: the working gives %s %s, and no other option carries that value.' % (f(ans), u)
        check_as = 'পৰীক্ষা: হিচাপে %s %s দিয়ে, আৰু আন কোনো বিকল্পে সেই মান নিদিয়ে।' % (f(ans), UNIT_AS[u])
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en']))
            continue
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = num(o['en'])
        key = None
        for idx, o in enumerate(q['options']):
            if o['_val'] is not None and abs(Fr(o['_val']) - Fr(ans)) <= Fr(1, 100):
                key = idx
                break
        if key is None:
            bad.append((i, kind, f(ans), [o['en'] for o in q['options']]))
            continue
        if key != q['correct']:
            bad.append((i, 'key', f(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
