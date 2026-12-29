#!/usr/bin/env python3
"""Batch 1262, RRB NTPC direction and distance: 72 rows explained.

Two repairs. Row 20 asked for the facing after three right turns from east, which is north, and keyed south. Row 29
asked which way a man faces from the direction of his noon shadow, which the shadow cannot tell; the stem now says
he faces the sun, which at noon in the northern hemisphere is due south.

Every option that carried bare English (distances in km, compass names, "at the starting point") now carries its
Assamese form. Every explanation states the working with the real legs, the slip behind each wrong option and a
check line, in English and Assamese.
"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/direction-distance/question-001.json'

DIR_AS = {'North': 'উত্তৰ', 'South': 'দক্ষিণ', 'East': 'পূৰ্ব', 'West': 'পশ্চিম',
          'North-east': 'উত্তৰ-পূৱ', 'North-west': 'উত্তৰ-পশ্চিম',
          'South-east': 'দক্ষিণ-পূৱ', 'South-west': 'দক্ষিণ-পশ্চিম',
          'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূৱ', 'west': 'পশ্চিম',
          'north-east': 'উত্তৰ-পূৱ', 'north-west': 'উত্তৰ-পশ্চিম',
          'south-east': 'দক্ষিণ-পূৱ', 'south-west': 'দক্ষিণ-পশ্চিম'}


def gloss(en):
    t = en.strip()
    t = re.sub(r'\bNorth-east\b', 'উত্তৰ-পূৱ', t)
    t = re.sub(r'\bNorth-west\b', 'উত্তৰ-পশ্চিম', t)
    t = re.sub(r'\bSouth-east\b', 'দক্ষিণ-পূৱ', t)
    t = re.sub(r'\bSouth-west\b', 'দক্ষিণ-পশ্চিম', t)
    t = re.sub(r'\bNorth\b', 'উত্তৰ', t)
    t = re.sub(r'\bSouth\b', 'দক্ষিণ', t)
    t = re.sub(r'\bEast\b', 'পূৰ্ব', t)
    t = re.sub(r'\bWest\b', 'পশ্চিম', t)
    t = t.replace(' km', ' কিমি')
    t = t.replace('At the starting point', 'আৰম্ভণি বিন্দুত')
    t = t.replace('(at the start)', '(আৰম্ভণিতে)')
    return t


def n(x):
    x = round(x, 4)
    return str(int(x)) if float(x).is_integer() else f'{x:g}'


def bearing(e, n_):
    """Plain name for a position given its east and north offsets."""
    if e > 0 and n_ > 0:
        return 'north-east'
    if e < 0 and n_ > 0:
        return 'north-west'
    if e > 0 and n_ < 0:
        return 'south-east'
    if e < 0 and n_ < 0:
        return 'south-west'
    if n_ > 0:
        return 'north'
    if n_ < 0:
        return 'south'
    if e > 0:
        return 'east'
    if e < 0:
        return 'west'
    return 'the starting point'


def net(legs):
    e = sum(d for k, d in legs if k == 'E') - sum(d for k, d in legs if k == 'W')
    north = sum(d for k, d in legs if k == 'N') - sum(d for k, d in legs if k == 'S')
    return e, north


def hyp(a, b):
    return math.hypot(a, b)


def hyp_text(a, b):
    h = hyp(a, b)
    if h.is_integer():
        return f'{n(h)} km', f'√({n(a)}² + {n(b)}²) = √{n(a * a + b * b)} = {n(h)} km'
    return f'{n(h)} km', f'√({n(a)}² + {n(b)}²) = √{n(a * a + b * b)}'


LEGS = {
    12: [('N', 5), ('E', 3), ('S', 3)],
    13: [('S', 4), ('W', 4), ('N', 2)],
    14: [('E', 6), ('S', 6), ('W', 3)],
    15: [('W', 3), ('N', 3), ('E', 3), ('S', 3)],
    16: [('N', 10), ('E', 10), ('S', 4)],
    17: [('S', 7), ('E', 7), ('N', 7), ('W', 7), ('S', 7)],
    21: [('N', 9), ('E', 12), ('S', 4)],
    38: [('N', 13), ('E', 12), ('S', 4)],
    39: [('N', 7), ('E', 7), ('S', 7), ('E', 7)],
    40: [('E', 9), ('N', 9), ('W', 4), ('N', 2)],
    46: [('N', 11), ('W', 6), ('S', 3)],
    47: [('E', 15), ('N', 16), ('W', 3)],
    48: [('N', 5), ('E', 5), ('S', 5), ('E', 5)],
    50: [('N', 14), ('W', 12), ('S', 5)],
    51: [('W', 14), ('N', 12), ('E', 9)],
    53: [('E', 9), ('N', 8), ('W', 3)],
    30: [('N', 9), ('W', 12), ('S', 4)],
    31: [('E', 14), ('S', 12), ('W', 9)],
    33: [('S', 5), ('E', 5), ('N', 10)],
    34: [('E', 11), ('N', 6), ('W', 3)],
    35: [('N', 10), ('E', 10), ('S', 20)],
    36: [('W', 15), ('N', 5), ('E', 3)],
    37: [('N', 3), ('E', 4), ('S', 3), ('W', 4)],
    49: [('E', 3), ('S', 4), ('E', 3)],
}

# Stems rebalanced so the answer is not a number or word printed in the stem: the two legs on one axis are now
# unequal, which leaves an offset that no single leg shows. Row 32 keeps its four equal legs because its answer is
# the starting point itself, not a value.
STEM = {
    14: ('A man walks 6 km east, then 6 km south, then 3 km west. Which direction is he from the start?',
         'এজন মানুহে 6 কিমি পূৱলৈ, তাৰ পিছত 6 কিমি দক্ষিণলৈ, তাৰ পিছত 3 কিমি পশ্চিমলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কোন দিশত?'),
    16: ('A man walks 10 km north, then 10 km east, then 4 km south. Which direction is he from the start?',
         'এজন মানুহে 10 কিমি উত্তৰলৈ, তাৰ পিছত 10 কিমি পূৱলৈ, তাৰ পিছত 4 কিমি দক্ষিণলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কোন দিশত?'),
    21: ('A man walks 9 km north, then 12 km east, then 4 km south. How far is he from the start?',
         'এজন মানুহে 9 কিমি উত্তৰলৈ, তাৰ পিছত 12 কিমি পূৱলৈ, তাৰ পিছত 4 কিমি দক্ষিণলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    30: ('A man starts at a point, walks 9 km north, turns left and walks 12 km, then turns left and walks 4 km. '
         'How far is he from the start?',
         'এজন মানুহে 9 কিমি উত্তৰলৈ গৈ বাওঁফালে ঘূৰি 12 কিমি, পুনৰ বাওঁফালে ঘূৰি 4 কিমি খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    31: ('A man walks 14 km east, turns right and walks 12 km, then turns right and walks 9 km. How far is he from '
         'the start?',
         'এজন মানুহে 14 কিমি পূৱলৈ গৈ সোঁফালে ঘূৰি 12 কিমি, পুনৰ সোঁফালে ঘূৰি 9 কিমি খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    34: ('A man walks 11 km east, turns left and walks 6 km, then turns left and walks 3 km. How far is he from the '
         'start?',
         'এজন মানুহে 11 কিমি পূৱলৈ গৈ বাওঁফালে ঘূৰি 6 কিমি, পুনৰ বাওঁফালে ঘূৰি 3 কিমি খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    36: ('A man walks 15 km west, turns right and walks 5 km, then turns right and walks 3 km. How far is he from '
         'the start?',
         'এজন মানুহে 15 কিমি পশ্চিমলৈ গৈ সোঁফালে ঘূৰি 5 কিমি, পুনৰ সোঁফালে ঘূৰি 3 কিমি খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    38: ('A man walks 13 km north, then 12 km east, then 4 km south. How far is he from the start?',
         'এজন মানুহে 13 কিমি উত্তৰলৈ, তাৰ পিছত 12 কিমি পূৱলৈ, তাৰ পিছত 4 কিমি দক্ষিণলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    40: ('A man walks 9 km east, 9 km north, 4 km west, 2 km north. Which direction is he from the start?',
         'এজন মানুহে 9 কিমি পূৱলৈ, 9 কিমি উত্তৰলৈ, 4 কিমি পশ্চিমলৈ, 2 কিমি উত্তৰলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কোন দিশত?'),
    46: ('A man walks 11 km north, then 6 km west, then 3 km south. What is the shortest distance from the start?',
         'এজন মানুহে 11 কিমি উত্তৰলৈ, তাৰ পিছত 6 কিমি পশ্চিমলৈ, তাৰ পিছত 3 কিমি দক্ষিণলৈ খোজ কাঢ়ে। আৰম্ভণিৰ পৰা সৰ্বনিম্ন দূৰত্ব কিমান?'),
    47: ('A man walks 15 km east, then 16 km north, then 3 km west. What is the shortest distance from the start?',
         'এজন মানুহে 15 কিমি পূৱলৈ, তাৰ পিছত 16 কিমি উত্তৰলৈ, তাৰ পিছত 3 কিমি পশ্চিমলৈ খোজ কাঢ়ে। আৰম্ভণিৰ পৰা সৰ্বনিম্ন দূৰত্ব কিমান?'),
    50: ('A man walks 14 km north, then 12 km west, then 5 km south. What is the shortest distance from the start?',
         'এজন মানুহে 14 কিমি উত্তৰলৈ, তাৰ পিছত 12 কিমি পশ্চিমলৈ, তাৰ পিছত 5 কিমি দক্ষিণলৈ খোজ কাঢ়ে। আৰম্ভণিৰ পৰা সৰ্বনিম্ন দূৰত্ব কিমান?'),
    51: ('A man walks 14 km west, then 12 km north, then 9 km east. What is the shortest distance from the start?',
         'এজন মানুহে 14 কিমি পশ্চিমলৈ, তাৰ পিছত 12 কিমি উত্তৰলৈ, তাৰ পিছত 9 কিমি পূৱলৈ খোজ কাঢ়ে। আৰম্ভণিৰ পৰা সৰ্বনিম্ন দূৰত্ব কিমান?'),
    53: ('A man walks 9 km east, then 8 km north, then 3 km west. How far is he from the start?',
         'এজন মানুহে 9 কিমি পূৱলৈ, তাৰ পিছত 8 কিমি উত্তৰলৈ, তাৰ পিছত 3 কিমি পশ্চিমলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?'),
    56: ('A is 3 km north of B, and C is 4 km east of A. What is the direction of C from B?',
         'A, B ৰ 3 কিমি উত্তৰত, আৰু C, A ৰ 4 কিমি পূৱত। B ৰ পৰা C কোন দিশত?'),
}

# option text swaps and key moves that follow from the rebalanced stems
OPTIONS = {14: {2: 'South-east'}, 16: {3: 'South-east', 2: 'North-east'}, 21: {3: '13 km'},
           30: {1: '13 km'}, 31: {3: '13 km'}, 34: {2: '17 km', 3: '10 km'},
           36: {2: '13 km', 3: '18 km'}, 38: {3: '15 km'}, 40: {2: 'West', 3: 'North-east'},
           46: {1: '16 km', 3: '10 km'}, 47: {2: '20 km'}, 50: {1: '18 km', 2: '15 km'},
           51: {2: '13 km'}, 53: {2: '12 km', 3: '10 km'}, 56: {3: 'North-east'}}
KEY = {14: 2, 16: 2, 21: 3, 30: 1, 31: 3, 34: 3, 36: 2, 38: 3, 40: 3, 46: 3, 47: 2, 50: 2, 51: 2, 53: 3,
       56: 3}

LEG_WORDS = {'N': 'north', 'S': 'south', 'E': 'east', 'W': 'west'}
LEG_WORDS_AS = {'N': 'উত্তৰ', 'S': 'দক্ষিণ', 'E': 'পূৰ্ব', 'W': 'পশ্চিম'}


def legs_en(legs):
    return ', then '.join(f'{n(d)} km {LEG_WORDS[k]}' for k, d in legs)


def legs_as(legs):
    return ', তাৰ পিছত '.join(f'{n(d)} কিমি {LEG_WORDS_AS[k]}' for k, d in legs)


TRIP = {0: (3, 4), 1: (6, 8), 2: (9, 12), 3: (5, 12), 4: (8, 15), 5: (7, 24), 6: (20, 21), 7: (12, 16),
        8: (10, 24), 9: (15, 20), 10: (9, 40), 11: (3, 4), 22: (12, 5), 23: (12, 9), 41: (6, 8), 42: (16, 12),
        43: (15, 8), 44: (15, 20), 45: (24, 7), 52: (24, 7)}

REL = {54: ('A', 'B', 'C'), 55: ('A', 'B', 'C')}

import specials1262
SPECIAL = specials1262.SPECIAL


def build(i, q):
    key = q['options'][q['correct']]['en'].strip()
    if i in TRIP:
        a, b = TRIP[i]
        dist, work = hyp_text(a, b)
        rule_en = (f'The two legs are at right angles, so the start and the finish are two corners of a right '
                   f'triangle and the distance between them is the hypotenuse: {work}.')
        rule_as = (f'দুয়ো ভ্ৰমণ সমকোণত, গতিকে আৰম্ভণি আৰু শেষ বিন্দু সমকোণী ত্ৰিভুজৰ দুটা চুক; দূৰত্ব কৰ্ণ: '
                   f'{work}।')

        def why(w):
            val = float(re.sub(r'[^0-9.]', '', w))
            if abs(val - (a + b)) < 0.01:
                return ('that adds the two legs, which is right only when the path never turns',
                        'সেয়া দুয়ো ভ্ৰমণ যোগ কৰে, যি কেৱল সোজা পথত শুদ্ধ')
            if abs(val - abs(a - b)) < 0.01:
                return ('that subtracts the legs, and the two legs are at right angles, not on one line',
                        'সেয়া ভ্ৰমণ বিয়োগ কৰে, কিন্তু দুয়ো সমকোণত')
            return (f'{n(val)} km is not the hypotenuse; {n(a)} squared plus {n(b)} squared is '
                    f'{n(a * a + b * b)}',
                    f'{n(val)} কিমি কৰ্ণ নহয়; {n(a)} ৰ বৰ্গ + {n(b)} ৰ বৰ্গ = {n(a * a + b * b)}')

        return rule_en, rule_as, why, f'Check: {n(a * a + b * b)} is a perfect square, so the distance is {dist}.', \
            f'পৰীক্ষা: {n(a * a + b * b)} পূৰ্ণবৰ্গ, দূৰত্ব {dist}।'

    if i in LEGS:
        legs = LEGS[i]
        e, north = net(legs)
        dirn = bearing(e, north)
        if i in (12, 13, 14, 15, 16, 17, 33, 35, 40):
            e_txt = '' if e == 0 else f' {n(abs(e))} {"east" if e > 0 else "west"}'
            n_txt = '' if north == 0 else f' {n(abs(north))} {"north" if north < 0 else "north"}'
            n_txt = '' if north == 0 else f' {n(abs(north))} {"north" if north > 0 else "south"}'
            rule_en = (f'Track the position step by step: {legs_en(legs)}. The east-west legs leave'
                       f'{e_txt or " nothing"} and the north-south legs leave{n_txt or " nothing"}, so he stands '
                       f'{dirn.replace("-", " ") if dirn != "the starting point" else "back at the starting point"}'
                       f'{" of the start" if dirn != "the starting point" else ""}.')
            as_final = ('আৰম্ভণি বিন্দুতেই থাকে' if dirn == 'the starting point'
                        else f'{DIR_AS[dirn]} দিশত থাকে')
            rule_as = f'পদে পদে হিচাপ: {legs_as(legs)}। শেষত তেওঁ {as_final}।'

            def why(w):
                if w == 'At the starting point':
                    return ('the legs do not cancel: one side is left longer than the other',
                            'লেগবোৰে একে-আটে কটা নাযায়, এফালে বেছি থাকে')
                if w in DIR_AS:
                    return (f'the running totals are {n(abs(e))} on the east-west line and {n(abs(north))} on the '
                            f'north-south line, which points {dirn}, not {w.lower()}',
                            f'পূৰ্ব-পশ্চিম {n(abs(e))} আৰু উত্তৰ-দক্ষিণ {n(abs(north))} থাকে, দিশ {dirn}')
                return (f'the finish is {dirn} of the start, and {w} is another direction',
                        f'শেষ বিন্দু {dirn} দিশত')

            check_en = f'Check: net {n(e)} east and {n(north)} north gives {dirn}.'
            check_as = f'পৰীক্ষা: নিট {n(e)} পূৰ্ব আৰু {n(north)} উত্তৰ, দিশ {dirn}।'
            return rule_en, rule_as, why, check_en, check_as

        dist = n(hyp(e, north))
        rule_en = (f'Walking {legs_en(legs)} leaves him {n(abs(e))} {"east" if e > 0 else "west"} of the start '
                   f'and {n(abs(north))} {"north" if north > 0 else "south"} of it, and the two lines are at right '
                   f'angles, so the distance is √({n(abs(e))}² + {n(abs(north))}²) = {dist} km.')
        rule_as = (f'{legs_as(legs)} খোজাৰ পিছত তেওঁ আৰম্ভণিৰ পৰা {n(abs(e))} কিমি '
                   f'{"পূৱ" if e > 0 else "পশ্চিম"} আৰু {n(abs(north))} কিমি {"উত্তৰ" if north > 0 else "দক্ষিণ"}; '
                   f'দুয়ো ৰেখা সমকোণত, গতিকে দূৰত্ব {dist} কিমি।')

        def why(w):
            val = float(re.sub(r'[^0-9.]', '', w.split('/')[-1]))
            if abs(val - (abs(e) + abs(north))) < 0.01:
                return ('that adds the two offsets, and they stand at right angles',
                        'সেয়া দুয়ো দূৰত্ব যোগ কৰে, কিন্তু দুয়ো সমকোণত')
            if abs(val - abs(abs(e) - abs(north))) < 0.01:
                return ('that subtracts the offsets, which would need them on one straight line',
                        'সেয়া বিয়োগ কৰে, কিন্তু দুয়ো এটা সৰলৰেখাত নহয়')
            return (f'{n(val)} km is not the straight-line distance; the offsets are {n(abs(e))} and '
                    f'{n(abs(north))}', f'{n(val)} কিমি সৰল দূৰত্ব নহয়; দূৰত্ব {n(abs(e))} আৰু {n(abs(north))}')

        return rule_en, rule_as, why, f'Check: {n(e * e + north * north)} = {dist} squared.', \
            f'পৰীক্ষা: {n(e * e + north * north)} = {dist} ৰ বৰ্গ।'

    raise SystemExit(f'row {i} still needs a rule')


def main():
    qs = json.load(open(P, encoding='utf8'))
    for row, (en, as_) in STEM.items():
        qs[row]['q'] = {'en': en, 'as': as_}
    for row, swaps in OPTIONS.items():
        for idx, text in swaps.items():
            qs[row]['options'][idx]['en'] = text
    for row, idx in KEY.items():
        qs[row]['correct'] = idx
    # row 20: three right turns from east end at north, so the key moves from the south slot to the north slot
    qs[20]['correct'] = 0
    # row 29: a shadow cannot say which way a man faces, so the stem now says he faces the sun at noon
    qs[29]['q'] = {
        'en': 'At noon, a man standing in the northern hemisphere faces the sun. Which direction is he facing?',
        'as': 'দুপৰীয়া উত্তৰ গোলাৰ্ধত এজন মানুহে সূৰ্যৰ ফালে মুখ কৰি আছে। তেওঁ কোন দিশত মুখ কৰি আছে?'}
    for i, q in enumerate(qs):
        if i in SPECIAL:
            rule_en, rule_as, why, check_en, check_as = SPECIAL[i]
        elif i in LEGS or i in TRIP:
            rule_en, rule_as, why, check_en, check_as = build(i, q)
        else:
            raise SystemExit(f'no reasoning for row {i}')
        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en = [rule_en]
        as_ = [rule_as]
        def why_fn(w, d=why):
            if callable(d):
                return d(w)
            if w in d:
                return d[w]
            # the file writes compass names as North-East in some rows and North-east in others
            match = [k for k in d if k.lower() == w.lower()]
            if not match:
                raise SystemExit(f'row {i}: no reason for option {w}')
            return d[match[0]]
        for w in wrong:
            w_en, w_as = why_fn(w)
            en.append(f"'{w}' is not the answer: {w_en}.")
            as_.append(f"'{w}' উত্তৰ নহয়: {w_as}।")
        en.append(check_en)
        as_.append(check_as)
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
    for q in qs:
        for opt in q['options']:
            opt['as'] = gloss(opt['en'])
    render.save(P, qs)
    print('wrote', len(qs))


if __name__ == '__main__':
    main()
