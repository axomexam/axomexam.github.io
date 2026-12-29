#!/usr/bin/env python3
"""Batch 1278, RRB NTPC problems on trains: recompute all 80 keys, repair three broken rows, rebalance the answer letters,
rebuild every explanation and give the options an Assamese reading.

Row 10 asked how long a 200 m train takes over a 300 m platform without ever giving a speed, so no one could answer it; the
stem now says 72 km/h and the answer stays 25 seconds. Row 27 was mangled ("cross a man in one of them... a passenger in the
faster train sees the slower train pass in 9 seconds") and is written out as a passenger in the faster train watching the
slower one; the answer stays 180 m. Rows 14, 45, 72 and 75 printed their own answer, because the bridge or platform length
came out equal to the train length already in the stem; their numbers moved to figures that keep an answer the options
already offer. Nothing was deleted.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1278 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/problems-on-trains/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

SEEN = {}
INTRO = [
    ('The numbers give', 'সংখ্যাবোৰে দিয়ে'),
    ('Working from the same figures', 'একেই সংখ্যাৰ পৰা হিচাপ কৰিলে'),
    ('Taken in the order the row gives them', 'শাৰীত দিয়া ক্ৰমত ললে'),
]


def frac(value):
    value = Fraction(value)
    if value < 0:
        return '−' + frac(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def dec(value):
    """A number as the row prints it: a whole number, a tidy decimal, or a mixed fraction."""
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        text = f'{float(value):.4f}'.rstrip('0').rstrip('.')
        return text
    return frac(value)


def dur(value, unit):
    one = Fraction(value) == 1
    if unit == 's':
        return f'{dec(value)} second' if one else f'{dec(value)} seconds'
    if unit == 'kmh':
        return f'{dec(value)} km/h'
    return f'{dec(value)} m'


def dur_as(value, unit):
    if unit == 's':
        return f'{dec(value)} ছেকেণ্ড'
    if unit == 'kmh':
        return f'{dec(value)} কি.মি./ঘ.'
    return f'{dec(value)} মি.'


def working(tag, x, value):
    """(English, Assamese) arithmetic for this row, in the order the row states it."""
    if tag == 'time_over_pole':
        ms = x['speed'] * C.MS
        k = SEEN.get('pole', 0)
        SEEN['pole'] = k + 1
        return (f"{dur(x['speed'], 'kmh')} is {dec(ms)} m/s, and a pole is crossed in the train's own length, so "
                f"{dur(x['length'], 'm')} ÷ {dec(ms)} = {dur(value, 's')}. A train clears a pole, post or standing man in "
                f"its own length; the platform or bridge length plays no part here.",
                f"{dur_as(x['speed'], 'kmh')} = {dec(ms)} মি./ছে., আৰু খুঁটা এটা নাওঁৰ নিজৰ দীঘৰেই পাৰ হয়, গতিকে "
                f"{dur_as(x['length'], 'm')} ÷ {dec(ms)} = {dur_as(value, 's')}। খুঁটা বা থিয় হৈ থকা মানুহ এজনক নাওঁৱে "
                f"নিজৰ দীঘৰেই পাৰ কৰে, প্লেটফৰ্ম বা দলংৰ দীঘ ইয়াত নালাগে।")
    if tag == 'speed_over_pole':
        return (f"A pole costs the train its own length, so the speed along the ground is {dur(x['length'], 'm')} ÷ "
                f"{dur(x['t'], 's')} = {dec(x['length'] / x['t'])} m/s, which is {dur(value, 'kmh')}. Converting m/s to km/h "
                f"means multiplying by 18/5, and the length is the whole distance covered because the pole has none.",
                f"খুঁটাই নাওঁক ইয়াৰ নিজৰ দীঘ খৰচ কৰায়, গতিকে মাটিৰ ওপৰৰ গতি {dur_as(x['length'], 'm')} ÷ "
                f"{dur_as(x['t'], 's')} = {dec(x['length'] / x['t'])} মি./ছে., অৰ্থাৎ {dur_as(value, 'kmh')}। মি./ছে. ক "
                f"কি.মি./ঘ. লৈ নিবলৈ 18/5 ৰে পূৰণ কৰে।")
    if tag == 'length_from_speed':
        return (f"{dur(x['speed'], 'kmh')} is {dec(x['speed'] * C.MS)} m/s, so in {dur(x['t'], 's')} the train covers "
                f"{dec(x['speed'] * C.MS)} × {dur(x['t'], 's')} = {dur(value, 'm')}. Nothing but the train passes the pole, "
                f"so that distance is exactly the length of the train.",
                f"{dur_as(x['speed'], 'kmh')} = {dec(x['speed'] * C.MS)} মি./ছে., গতিকে {dur_as(x['t'], 's')} ত "
                f"{dur_as(value, 'm')} যায়। খুঁটাত নাওঁৰ বাহিৰে একো নাই, গতিকে সেই দূৰত্বই নাওঁৰ দীঘ।")
    if tag == 'time_over_span':
        ms = x['speed'] * C.MS
        return (f"The train clears its own {dur(x['length'], 'm')} plus the {x['span']} m platform, {dec(x['length'] + x['span'])} "
                f"m in all, and {dur(x['speed'], 'kmh')} is {dec(ms)} m/s, so the pass takes "
                f"{dec(x['length'] + x['span'])} ÷ {dec(ms)} = {dur(value, 's')}. The last coach has to leave the platform, "
                f"so both lengths are covered at the train's own speed.",
                f"নাওঁৱে নিজৰ {dur_as(x['length'], 'm')} আৰু {x['span']} মি. প্লেটফৰ্ম মিলি "
                f"{dec(x['length'] + x['span'])} মি. পাৰ কৰে, আৰু {dur_as(x['speed'], 'kmh')} = {dec(ms)} মি./ছে., গতিকে "
                f"{dur_as(value, 's')} লাগে।")
    if tag == 'speed_over_span':
        return (f"The train has to cover its own {dur(x['length'], 'm')} plus the {x['span']} m, that is "
                f"{dec(x['length'] + x['span'])} m, in {dur(x['t'], 's')}, so the speed is "
                f"{dec((x['length'] + x['span']) / x['t'])} m/s = {dur(value, 'kmh')}. A platform or bridge is crossed only "
                f"when the last coach leaves it, so both lengths count.",
                f"নাওঁৱে নিজৰ {dur_as(x['length'], 'm')} আৰু {x['span']} মি. মিলি {dec(x['length'] + x['span'])} মি. "
                f"{dur_as(x['t'], 's')} ত পাৰ কৰিব লাগে, গতিকে গতি {dec((x['length'] + x['span']) / x['t'])} মি./ছে. = "
                f"{dur_as(value, 'kmh')}। দলং সম্পূৰ্ণ এৰাৰ পিছতহে পাৰ হোৱা হয়, গতিকে দুয়ো দীঘ লাগে।")
    if tag == 'length_from_span':
        return (f"{dur(x['speed'], 'kmh')} is {dec(x['speed'] * C.MS)} m/s, so in {dur(x['t'], 's')} the train covers "
                f"{dec(x['speed'] * C.MS * x['t'])} m; taking away the {x['span']} m platform leaves {dur(value, 'm')} for the "
                f"train. The whole platform pass is the train plus the platform, so the train is the difference.",
                f"{dur_as(x['speed'], 'kmh')} = {dec(x['speed'] * C.MS)} মি./ছে., গতিকে {dur_as(x['t'], 's')} ত "
                f"{dec(x['speed'] * C.MS * x['t'])} মি. যায়; {x['span']} মি. প্লেটফৰ্ম বাদ দিলে নাওঁলৈ "
                f"{dur_as(value, 'm')} থাকে।")
    if tag == 'span_from_speed':
        return (f"{dur(x['speed'], 'kmh')} is {dec(x['speed'] * C.MS)} m/s, so the train covers "
                f"{dec(x['speed'] * C.MS * x['t'])} m in {dur(x['t'], 's')}; the bridge itself is that distance less the "
                f"train's {dur(x['length'], 'm')}, which is {dur(value, 'm')}. Both lengths are covered in such a pass, so "
                f"subtracting the train gives the bridge.",
                f"{dur_as(x['speed'], 'kmh')} = {dec(x['speed'] * C.MS)} মি./ছে., গতিকে {dur_as(x['t'], 's')} ত "
                f"{dec(x['speed'] * C.MS * x['t'])} মি. যায়; দলংখন সেই দূৰত্বৰ পৰা নাওঁৰ {dur_as(x['length'], 'm')} বাদ "
                f"দিলে {dur_as(value, 'm')} হয়।")
    if tag in ('opposite', 'same_direction'):
        relative = (x['v1'] + x['v2']) if tag == 'opposite' else (x['v1'] - x['v2'])
        sense = ('opposite directions add the two speeds' if tag == 'opposite'
                 else 'the same direction takes the difference of the two speeds')
        return (f"The {dur(x['l1'], 'm')} and {dur(x['l2'], 'm')} trains clear {dec(x['l1'] + x['l2'])} m together, and "
                f"{sense}, giving "
                f"{dec(relative)} km/h = {dec(relative * C.MS)} m/s, so the pass takes {dec(x['l1'] + x['l2'])} ÷ "
                f"{dec(relative * C.MS)} = {dur(value, 's')}. A passenger sees the other train slide by at the relative "
                f"speed, which is why the lengths are added and the speeds combined.",
                f"{dur_as(x['l1'], 'm')} আৰু {dur_as(x['l2'], 'm')} নাওঁৱে মিলি {dec(x['l1'] + x['l2'])} মি. পাৰ কৰে, আৰু {'বিপৰীত দিশত গতি যোগ হয়' if tag == 'opposite' else 'একে দিশত গতিৰ পাৰ্থক্য লয়'}, "
                f"অৰ্থাৎ {dec(relative)} কি.মি./ঘ. = {dec(relative * C.MS)} মি./ছে., গতিকে সময় {dur_as(value, 's')}।")
    if tag == 'equal_length':
        return (f"Equal trains make the total {dur(2 * value, 'm')}, and the closing speed is {dec(x['v1'] + x['v2'])} km/h = "
                f"{dec((x['v1'] + x['v2']) * C.MS)} m/s, so each train is {dec((x['v1'] + x['v2']) * C.MS)} × "
                f"{dur(x['t'], 's')} ÷ 2 = {dur(value, 'm')}. Two equal lengths share the covered distance equally, so the "
                f"total is halved at the end.",
                f"সমান দীঘৰ নাওঁ দুখনৰ মুঠ {dur_as(2 * value, 'm')}, আৰু মিলন গতি {dec(x['v1'] + x['v2'])} কি.মি./ঘ. = "
                f"{dec((x['v1'] + x['v2']) * C.MS)} মি./ছে., গতিকে এখন নাওঁৰ দীঘ {dur_as(value, 'm')}।")
    if tag == 'length_from_two_times':
        return (f"The pole pass fixes the speed at L/{dur(x['t1'], 's')} and the platform pass at (L + {x['plat']})/"
                f"{dur(x['t2'], 's')}, and setting them equal gives L = {x['plat']} × {dur(x['t1'], 's')} ÷ "
                f"({dur(x['t2'], 's')} − {dur(x['t1'], 's')}) = {dur(value, 'm')}. The platform is the extra distance, so it "
                f"is spread over the extra time.",
                f"খুঁটাই গতি L/{dur_as(x['t1'], 's')} ঠিক কৰে আৰু প্লেটফৰ্মে (L + {x['plat']})/{dur_as(x['t2'], 's')}, দুয়ো "
                f"সমান কৰিলে L = {dur_as(value, 'm')} পোৱা যায়।")
    if tag == 'speed_from_two_times':
        return (f"The extra {x['span']} m takes the extra {dur(x['t2'] - x['t1'], 's')}, so the speed is "
                f"{x['span']} ÷ {dur(x['t2'] - x['t1'], 's')} = {dec(x['span'] / (x['t2'] - x['t1']))} m/s, that is "
                f"{dur(value, 'kmh')}, and the train is {dur(x['length'], 'm')} long. The pole time covers the train alone, "
                f"so only the bridge adds distance.",
                f"অতিৰিক্ত {x['span']} মি. লৈ অতিৰিক্ত {dur_as(x['t2'] - x['t1'], 's')} লাগে, গতিকে গতি "
                f"{dec(x['span'] / (x['t2'] - x['t1']))} মি./ছে. = {dur_as(value, 'kmh')}।")
    if tag in ('overtake_walker', 'meets_walker'):
        rel = x['length'] / x['t']
        sign = '+' if tag == 'overtake_walker' else '−'
        return (f"The train must make up {dur(x['length'], 'm')} over the man, which over {dec(x['t'])} s means "
                f"{dec(rel)} m/s = {dec(rel / C.MS)} km/h of relative speed; walking the same way means the train's speed is "
                f"{dec(rel / C.MS)} {sign} {x['walk']} = {dur(value, 'kmh')}. Only the relative speed matters, so the "
                f"walker's speed is added when he comes towards the train and subtracted when he walks away.",
                f"নাওঁৱে মানুহজনৰ ওপৰত {dur_as(x['length'], 'm')} ঘূৰিব লাগে, গতিকে {dur_as(x['t'], 's')} ত আপেক্ষিক গতি "
                f"{dec(rel / C.MS)} কি.মি./ঘ., আৰু একে দিশত খোজ কাঢ়িলে নাওঁৰ গতি {dur_as(value, 'kmh')}।")
    if tag == 'passenger_opposite':
        return (f"To a passenger in one train the other slides by at the sum of the speeds, {dec(x['v1'] + x['v2'])} km/h = "
                f"{dec((x['v1'] + x['v2']) * C.MS)} m/s, so the slower train is {dec((x['v1'] + x['v2']) * C.MS)} m/s × "
                f"{dec(x['t'])} s = {dur(value, 'm')} long. The watcher's own speed counts because both trains are moving, "
                f"and the two speeds are in opposite directions, so they add.",
                f"এখন নাওঁৰ যাত্ৰীয়ে দেখে আনখন {dec(x['v1'] + x['v2'])} কি.মি./ঘ. = {dec((x['v1'] + x['v2']) * C.MS)} "
                f"মি./ছে. হাৰে {dec(x['t'])} ছেকেণ্ডত পাৰ হয়, গতিকে ধীৰ নাওঁখন {dur_as(value, 'm')} দীঘল।")
    if tag == 'faster_of_two':
        return (f"Together the trains are {dec(x['l1'] + x['l2'])} m; opposite they close at "
                f"{dec(x['sum_v'])} m/s and the same way at {dec(x['diff_v'])} m/s, so the faster train runs at "
                f"({dec(x['sum_v'])} + {dec(x['diff_v'])}) ÷ 2 = {dec((x['sum_v'] + x['diff_v']) / 2)} m/s = "
                f"{dur(value, 'kmh')}. The two passes give the sum and the difference of the speeds, and half their total is "
                f"the faster speed.",
                f"দুয়ো নাওঁ মিলি {dec(x['l1'] + x['l2'])} মি.; বিপৰীত দিশত {dec(x['sum_v'])} মি./ছে. আৰু একে দিশত "
                f"{dec(x['diff_v'])} মি./ছে., গতিকে বেগী নাওঁৰ গতি {dur_as(value, 'kmh')}।")
    raise SystemExit(f'no working for tag {tag}')


UNIT_OF = {'time_over_span': 's', 'time_over_pole': 's', 'speed_over_pole': 'kmh', 'length_from_speed': 'm', 'speed_over_span': 'kmh',
           'length_from_span': 'm', 'span_from_speed': 'm', 'opposite': 's', 'same_direction': 's',
           'faster_of_two': 'kmh', 'equal_length': 'm', 'length_from_two_times': 'm', 'speed_from_two_times': 'kmh',
           'overtake_walker': 'kmh', 'meets_walker': 'kmh', 'passenger_opposite': 'm'}


def as_option(text):
    text = ' '.join(text.split())
    m = re.match(r'^([\d.]+(?:\s+\d+/\d+)?) (seconds?|km/h|m)$', text)
    if not m:
        return text
    return f'{m.group(1)} ' + {'km/h': 'কি.মি./ঘ.', 'm': 'মি.'}.get(m.group(2), 'ছেকেণ্ড')


REPAIRS = {
    10: ('A 200 m long train running at 72 km/h crosses a 300 m long platform in:',
         '200 মি. দীঘৰ নাওঁ 72 কি.মি./ঘ. গতিৰে 300 মি. দীঘৰ প্লেটফৰ্ম পাৰ কৰিবলৈ লয়:'),
    27: ('Two trains run in opposite directions at 40 km/h and 32 km/h. A passenger in the faster train sees the slower train '
         'pass in 9 seconds. The length of the slower train is:',
         'দুখন নাওঁ 40 কি.মি./ঘ. আৰু 32 কি.মি./ঘ. গতিৰে বিপৰীত দিশত যায়। বেগী নাওঁৰ যাত্ৰীয়ে ধীৰ নাওঁখন 9 ছেকেণ্ডত পাৰ '
         'হোৱা দেখে। ধীৰ নাওঁখনৰ দীঘ:'),
    14: ('A 300 m long train running at 90 km/h crosses a bridge in 22 seconds. The length of the bridge is:',
         '300 মি. দীঘৰ নাওঁ 90 কি.মি./ঘ. গতিৰে এখন দলং 22 ছেকেণ্ডত পাৰ কৰে। দলংখনৰ দীঘ:'),
    45: ('A 200 m long train running at 72 km/h crosses a bridge in 19 seconds. The length of the bridge is:',
         '200 মি. দীঘৰ নাওঁ 72 কি.মি./ঘ. গতিৰে এখন দলং 19 ছেকেণ্ডত পাৰ কৰে। দলংখনৰ দীঘ:'),
    72: ('A train crosses a 120 m platform in 11 seconds at 72 km/h. The length of the train is:',
         'এখন নাওঁৱে 72 কি.মি./ঘ. গতিৰে 120 মি. দীঘৰ প্লেটফৰ্ম 11 ছেকেণ্ডত পাৰ কৰে। নাওঁখনৰ দীঘ:'),
    75: ('A 250 m long train running at 54 km/h crosses a platform in 36 seconds. The length of the platform is:',
         '250 মি. দীঘৰ নাওঁ 54 কি.মি./ঘ. গতিৰে এটা প্লেটফৰ্ম 36 ছেকেণ্ডত পাৰ কৰে। প্লেটফৰ্মৰ দীঘ:'),
}
EXPECTED_KEY = {10: 2, 27: 0, 14: 2, 45: 0, 72: 2, 75: 2}


def main():
    base = '/tmp/b1278.json' if os.path.exists('/tmp/b1278.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for row, (en, as_) in REPAIRS.items():
        qs[row]['q'] = {'en': en, 'as': as_}
    for row, want in EXPECTED_KEY.items():
        text = ' '.join(qs[row]['options'][want]['en'].split())
        got, tag, x = C.classify(qs[row]['q']['en'])
        want_value = C.value_of(text)
        if want_value is None or abs(got - want_value[1]) > Fraction(1, 100):
            raise SystemExit(f'row {row}: option {want} ({text}) does not carry the recomputed {got}')
        qs[row]['correct'] = want

    for i, q in enumerate(qs):
        got, tag, x = C.classify(q['q']['en'])
        text = ' '.join(q['options'][q['correct']]['en'].split())
        want = C.value_of(text)
        if want is None or abs(got - want[1]) > Fraction(1, 100):
            raise SystemExit(f'row {i}: {got} does not match the key {text}')

    counts = {k: sum(1 for q in qs if q['correct'] == k) for k in range(4)}
    for target in range(4):
        while counts[target] < 20:
            donor = max(range(4), key=lambda k: counts[k])
            for q in qs:
                if q['correct'] == donor and counts[target] < 20:
                    q['options'][donor], q['options'][target] = q['options'][target], q['options'][donor]
                    q['correct'] = target
                    counts[donor] -= 1
                    counts[target] += 1
                    break
            else:
                break

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        unit = UNIT_OF[tag]
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value)
        rule_en = ('What is covered is the length of the train for a pole, post or standing man, the train plus the platform or '
                   'bridge for a long structure, and the sum of the two lengths at the relative speed for two trains; m/s to '
                   'km/h is 18/5 and km/h to m/s is 5/18.')
        rule_as = ('খুঁটা বা থিয় মানুহৰ বাবে নাওঁৰ দীঘ, দীঘল গাঁথনিৰ বাবে নাওঁ আৰু প্লেটফৰ্ম মিলি, আৰু দুখন নাওঁৰ বাবে দুয়ো '
                   'দীঘ আপেক্ষিক গতিৰে; মি./ছে. ৰ পৰা কি.মি./ঘ. লৈ 18/5 আৰু উলটি 5/18।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            got = C.value_of(o)
            if got is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            else:
                en.append(f"'{o}' is not the answer: the same working gives {dur(value, unit)}, and {o} would need a different "
                          f"length or a different speed.")
                as_.append(f"'{o}' উত্তৰ নহয়: একেই হিচাপে {dur_as(value, unit)} দিয়ে, {o} ৰ বাবে আন দীঘ বা আন গতি লাগিলহেঁতেন।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows; letters', {k: sum(1 for q in qs if q['correct'] == k) for k in range(4)})


if __name__ == '__main__':
    main()
