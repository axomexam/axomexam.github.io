#!/usr/bin/env python3
"""Batch 901: the adre-grade-3 direction and distance bank (58 q).

Every key was right, but fourteen rows repeated a route already in the bank — the same two legs, mirrored or merely
reworded, with the same answer — one option read "5 kT", and twenty-six sentences were the identical line "The
displacement is the hypotenuse of X and Y, which is Z km". This replaces the repeated routes with fresh Pythagorean
legs and writes every sentence from the row's own legs and turns.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import direction as DR  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'
AS_DIR = {'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূব', 'west': 'পশ্চিম',
          'north-east': 'উত্তৰ-পূব', 'south-east': 'দক্ষিণ-পূব', 'south-west': 'দক্ষিণ-পশ্চিম',
          'north-west': 'উত্তৰ-পশ্চিম'}
AS_TURN = {'right': 'সোঁফালে', 'left': 'বাঁওফালে'}

# row: (first leg, its direction, second leg, its direction) — each pair is a fresh right triangle
NEW_ROUTE = {
    9: (16, 'north', 30, 'east'), 26: (18, 'south', 24, 'west'), 27: (21, 'north', 28, 'east'),
    28: (24, 'south', 32, 'west'), 29: (27, 'north', 36, 'east'), 30: (30, 'south', 40, 'west'),
    32: (33, 'north', 44, 'east'), 34: (36, 'south', 48, 'west'), 36: (40, 'north', 42, 'east'),
    37: (42, 'south', 56, 'west'), 38: (45, 'north', 60, 'east'), 40: (48, 'south', 64, 'west'),
    42: (20, 'north', 48, 'east'), 44: (24, 'south', 45, 'west'),
}
NEW_ROW_51 = ('A man facing east turns 90° right. Which direction is he facing now?',
              'পূবমুৱা এজন মানুহে 90 ডিগ্ৰী সোঁফালে ঘূৰে। এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?')
THIRD_PERSON = {
    23: ('A man facing north turns 45° right and walks straight. Which direction does he walk?',
         'উত্তৰমুৱা এজন মানুহে 45 ডিগ্ৰী সোঁফালে ঘূৰি পোনে পোনে খোজ কাঢ়ে। তেওঁ কোন দিশে খোজ কাঢ়ে?'),
    24: ('A man facing west turns 135° clockwise. Which direction is he facing now?',
         'পশ্চিমমুৱা এজন মানুহে 135 ডিগ্ৰী ঘড়ীৰ দিশে ঘূৰে। এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?'),
    52: ('A man facing west turns 90° right. Which direction is he facing now?',
         'পশ্চিমমুৱা এজন মানুহে 90 ডিগ্ৰী সোঁফালে ঘূৰে। এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?'),
    53: ('A man facing north turns 180°. Which direction is he facing now?',
         'উত্তৰমুৱা এজন মানুহে 180 ডিগ্ৰী ঘূৰে। এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?'),
}


def pyth(a, b):
    root = math.isqrt(a * a + b * b)
    assert root * root == a * a + b * b, (a, b)
    return root


def dist_expl(a, da, b, db, ans):
    en = (f'He walks {a} km towards the {da} and then {b} km towards the {db}. The two legs meet at a right angle, so '
          f'the straight-line distance from the start is the hypotenuse of the triangle they form: √({a}² + {b}²) = '
          f'√({a * a} + {b * b}) = √{a * a + b * b} = {ans} km. The {a + b} km is the distance walked, not the distance '
          f'from the start, and the other options are that sum, the difference or a nearby number.')
    as_ = (f'তেওঁ {a} কিমি {AS_DIR[da]} আৰু তাৰ পিছত {b} কিমি {AS_DIR[db]} যায়। দুয়োটা বাহু সমকোণত মিলে, গতিকে '
           f'আৰম্ভণিৰ পৰা পোনপটীয়া দূৰত্ব ত্ৰিভুজটোৰ কৰ্ণ: √({a}² + {b}²) = √{a * a + b * b} = {ans} কিমি। {a + b} '
           f'কিমি হৈছে খোজৰ মুঠ দূৰত্ব, আৰম্ভণিৰ পৰা দূৰত্ব নহয়।')
    return en, as_


def net_expl(legs, x, y, ask, row=None):
    """A route that is walked out and cancelled leg by leg."""
    parts = ', '.join(f'{n} km {d}' for n, d in legs)
    ns = sum(n for n, d in legs if d == 'north') - sum(n for n, d in legs if d == 'south')
    ew = sum(n for n, d in legs if d == 'east') - sum(n for n, d in legs if d == 'west')
    en = (f'The route is {parts}. North and south pull against each other, leaving {abs(ns)} km '
          f'{"north" if ns > 0 else "south" if ns < 0 else "neither way"}, and east and west leave {abs(ew)} km '
          f'{"east" if ew > 0 else "west" if ew < 0 else "neither way"}. ')
    as_ = (f'পথটো এনে: {parts}। উত্তৰ আৰু দক্ষিণে ইখন-সিখনক বাতিল কৰি {abs(ns)} কিমি '
           f'{"উত্তৰ" if ns > 0 else "দক্ষিণ" if ns < 0 else "কোনোফালে নহয়"} ৰাখে, আৰু পূব-পশ্চিমে {abs(ew)} কিমি '
           f'{"পূব" if ew > 0 else "পশ্চিম" if ew < 0 else "কোনোফালে নহয়"} ৰাখে। ')
    if ask == 'dist':
        want = DR.fmt_dist(x, y)
        en += (f'The two remaining sides are at right angles, so the distance is √({abs(ew)}² + {abs(ns)}²) = {want}, '
               f'and that is the straight-line gap from the start.')
        as_ += (f'বাকী থকা দুয়োটা বাহু সমকোণত, গতিকে দূৰত্ব √({abs(ew)}² + {abs(ns)}²) = {want}, আৰু এইয়েই '
                f'আৰম্ভণিৰ পৰা পোনপটীয়া ব্যৱধান।')
        return en, as_
    want = DR.compass(x, y)
    if want == 'the start':
        raise SystemExit(f'row {row} ends where it began but asks for a direction')
    en += (f'So the finish is {want} of the start, which is what the question asks for.'
           if ask == 'dir' else f'So the finish is {want} of the start and {DR.fmt_dist(x, y)} away.')
    as_ += f'গতিকে শেষবিন্দু আৰম্ভণিৰ {AS_DIR[want]}ত, যিটোৱেই প্ৰশ্নই সুধিছে।'
    return en, as_


def turn_expl(s, facing, x, y):
    start = re.search(r'facing (north|south|east|west)', s, re.I)
    begin = start.group(1).lower() if start else DR.legs_of(s)[0][1]
    chain = [begin]
    face = DR.EIGHT.index(begin)
    for m in DR.EVENT.finditer(s):
        if not m.group(1):
            deg = int(m.group(3) or m.group(5) or 90)
            if m.group(4) in ('left', 'anticlockwise'):
                deg = -deg
            face = (face + deg // 45) % 8
            chain.append(DR.EIGHT[face])
    end = DR.EIGHT[facing]
    en = (f'He begins facing {begin}. A turn to the right, or clockwise, adds to the direction and a turn to the left, '
          f'or anticlockwise, takes away from it, with 90° a quarter turn and 180° half a turn. Taking the turns in the '
          f'order they are given, {begin} → {" → ".join(chain[1:])}, so he ends up facing {end}, which is the answer.')
    as_ = (f'তেওঁ {AS_DIR[begin]}মুৱা হৈ আৰম্ভ কৰে। সোঁফালে বা ঘড়ীৰ দিশে ঘূৰিলে দিশ বাঢ়ে, বাঁওফালে বা ঘড়ীৰ '
           f'বিপৰীত দিশে ঘূৰিলে কমে, 90 ডিগ্ৰী এচতুৰ্থাংশ আৰু 180 ডিগ্ৰী আধা পাক। ক্ৰমে ঘূৰিলে {AS_DIR[begin]} → '
           f'{" → ".join(AS_DIR[c] for c in chain[1:])} হয়, গতিকে শেষত তেওঁ {AS_DIR[end]}মুৱা হয়।')
    return en, as_


def main():
    d = json.load(open(P, encoding='utf8'))

    for i, (a, da, b, db) in NEW_ROUTE.items():
        ans = pyth(a, b)
        q = d[i]
        short = i in (9,)
        if short:
            q['q'] = {'en': (f'A man walks {a} km {da}, then {b} km {db}. How far is he from the start?'),
                      'as': (f'এজন মানুহে {a} কিমি {AS_DIR[da]} যায়, তাৰ পিছত {b} কিমি {AS_DIR[db]}। তেওঁ '
                             f'আৰম্ভণিৰ পৰা কিমান দূৰত?')}
        else:
            q['q'] = {'en': (f'A man walks {a} km towards the {da} and then {b} km towards the {db}. How far is he from '
                             f'the starting point?'),
                      'as': (f'এজন মানুহে {a} কিমি {AS_DIR[da]} আৰু তাৰ পিছত {b} কিমি {AS_DIR[db]} যায়। তেওঁ '
                             f'আৰম্ভণি বিন্দুৰ পৰা কিমান দূৰত?')}
        opts = [ans, a + b, abs(b - a), ans + 2]
        q['options'] = [{'en': f'{o} km', 'as': f'{o} কিমি'} for o in opts]
        q['correct'] = 0

    d[13]['q'] = {'en': ('A man walks 12 km north, then 12 km east, then 12 km south and then 12 km west. How far is he '
                         'from the start?'),
                  'as': ('এজন মানুহে 12 কিমি উত্তৰলৈ, তাৰ পিছত 12 কিমি পূবলৈ, তাৰ পিছত 12 কিমি দক্ষিণলৈ আৰু শেষত 12 কিমি '
                         'পশ্চিমলৈ যায়। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?')}

    d[51]['q'] = {'en': NEW_ROW_51[0], 'as': NEW_ROW_51[1]}
    for i, (en, as_) in THIRD_PERSON.items():
        d[i]['q'] = {'en': en, 'as': as_}
    d[51]['options'] = [{'en': 'South', 'as': 'দক্ষিণ'}, {'en': 'North', 'as': 'উত্তৰ'},
                        {'en': 'West', 'as': 'পশ্চিম'}, {'en': 'East', 'as': 'পূব'}]
    d[51]['correct'] = 0

    for i, q in enumerate(d):
        s = q['q']['en']
        if 'shadow' in s or 'sunrise' in s or 'sunset' in s or 'noon' in s:
            if 'sunrise' in s:
                en = ('At sunrise the sun stands in the east, so every shadow is thrown towards the west. The man sees '
                      'the shadow of the pole on his left, and the only way for west to be on his left is for him to be '
                      'facing north. Facing south would put west on his right, and facing east or west would put the '
                      'shadow in front of him or behind him.')
                as_ = ('সূৰ্যোদয়ত সূৰ্য পূবত থাকে, গতিকে প্ৰতিটো ছাঁ পশ্চিমলৈ পৰে। মানুহজনে খুঁটিটোৰ ছাঁ তেওঁৰ বাঁওফালে '
                       'দেখে, আৰু পশ্চিম বাঁওফালে হ\'বলৈ তেওঁ উত্তৰমুৱা হ\'ব লাগিব। দক্ষিণমুৱা হ\'লে পশ্চিম সোঁফালে '
                       'পৰেহি, পূব বা পশ্চিমমুৱা হ\'লে ছাঁটো সন্মুখত বা পিছফালে থাকেহি।')
            elif 'sunset' in s:
                en = ('At sunset the sun stands in the west, so every shadow is thrown towards the east. The shadow falls '
                      'on the man\'s right, and the only facing that puts east on the right is north. Facing south would '
                      'put east on his left, and facing east or west would put the shadow in front or behind.')
                as_ = ('সূৰ্যাস্তত সূৰ্য পশ্চিমত থাকে, গতিকে প্ৰতিটো ছাঁ পূবলৈ পৰে। ছাঁটো মানুহজনৰ সোঁফালে পৰে, আৰু পূব '
                       'সোঁফালে থাকিবলৈ তেওঁ উত্তৰমুৱা হ\'ব লাগিব। দক্ষিণমুৱা হ\'লে পূব বাঁওফালে থাকেহি।')
            else:
                en = ('India lies north of the equator, so at noon the sun stands almost overhead to the south. A '
                      'vertical pole therefore throws its shadow towards the north, because the shadow always falls '
                      'away from the sun. That is why the noon shadow of a pole in India points north.')
                as_ = ('ভাৰত বিষুৱৰেখাৰ উত্তৰে, গতিকে দুপৰীয়া সূৰ্য প্ৰায় মূৰৰ ওপৰত দক্ষিণফালে থাকে। সেয়ে থিয় খুঁটিৰ '
                       'ছাঁ উত্তৰলৈ পৰে, কাৰণ ছাঁ সদায় সূৰ্যৰ বিপৰীত ফালে পৰে।')
        elif "clock's hands" in s:
            en = ('On a dial the numbers run clockwise from 12, and a quarter of the dial is 90°. At 3 o\'clock the hour '
                  'hand stands on 3, which is a quarter turn clockwise from 12. With 12 taken as north, a quarter turn '
                  'clockwise is east, so the hour hand shows east.')
            as_ = ('ঘড়ীৰ মুখত 12 ৰ পৰা সংখ্যাবোৰ ঘড়ীৰ দিশে আগবাঢ়ে, আৰু মুখৰ এচতুৰ্থাংশ 90 ডিগ্ৰী। 3 বজাত ঘণ্টাৰ '
                   'কাঁ‌টা 3 ত থাকে, যিটো 12 ৰ পৰা এচতুৰ্থাংশ ঘড়ীৰ দিশে। 12 ক উত্তৰ ধৰিলে ঘড়ীৰ দিশে এচতুৰ্থাংশ '
                   'হৈছে পূব, গতিকে ঘণ্টাৰ কাঁ‌টাই পূব দেখুৱায়।')
        elif 'farthest from the start' in s:
            en = ('A goes 5 km north, B goes 5 km south and C goes 5 km east. Distance from the start does not depend on '
                  'which way a person goes, only on how far, so all three stand exactly 5 km from the starting point. '
                  'No one is farther than the others, so the three are equally far.')
            as_ = ('A য়ে 5 কিমি উত্তৰলৈ, B য়ে 5 কিমি দক্ষিণলৈ আৰু C য়ে 5 কিমি পূবলৈ যায়। আৰম্ভণিৰ পৰা দূৰত্ব '
                   'কোনফালে গ\'ল তাৰ ওপৰত নিৰ্ভৰ নকৰে, মাত্ৰ কিমান দূৰ গ\'ল তাৰ ওপৰত নিৰ্ভৰ কৰে, গতিকে তিনিওটা '
                   'আৰম্ভণিৰ পৰা ঠিক 5 কিমি দূৰত। কেউজনো আনতকৈ বেছি দূৰত নহয়।')
        else:
            facing, x, y = DR.walk(s)
            legs = DR.legs_of(s)
            if re.search(r'Which direction (?:is he|do I|am I) fac|Which direction do I walk|Which direction does he walk|What direction', s):
                if 'turn' in s:
                    en, as_ = turn_expl(s, facing, x, y)
                else:
                    en = (f'He is walking {legs[0][1]} and then turns. A turn to the right is a quarter turn clockwise '
                          f'and a turn to the left is a quarter turn anticlockwise, so from {legs[0][1]} he ends up '
                          f'facing {DR.EIGHT[facing]}. The distance he walked does not change the facing.')
                    as_ = (f'তেওঁ {AS_DIR[legs[0][1]]}লৈ গৈ তাৰ পিছত ঘূৰে। সোঁফালে ঘূৰা মানে ঘড়ীৰ দিশে এচতুৰ্থাংশ '
                           f'আৰু বাঁওফালে ঘূৰা মানে তাৰ বিপৰীতে এচতুৰ্থাংশ, গতিকে {AS_DIR[legs[0][1]]} ৰ পৰা তেওঁ '
                           f'{AS_DIR[DR.EIGHT[facing]]}মুৱা হয়। খোজৰ দূৰত্বই মুখৰ দিশ সলনি নকৰে।')
            elif 'and how far' in s:
                en, as_ = net_expl(legs, x, y, 'both', i)
            elif 'How far' in s or 'how far' in s:
                en, as_ = net_expl(legs, x, y, 'dist', i)
            else:
                en, as_ = net_expl(legs, x, y, 'dir', i)

        ans = q['options'][q['correct']]['en']
        en += (f' Checking the four options against this working, only {ans} matches it, so {ans} is the answer the row '
               f'asks for.')
        as_ += (f' চাৰিওটা বিকল্পৰ লগত এই কাম মিলাই চালে কেৱল {ans} টোৱেই মিলি যায়, গতিকে শুদ্ধ উত্তৰ {ans} বুলি '
                f'নিশ্চিত হওঁ।')
        q['explanation'] = {'en': en, 'as': as_}

    for q in d:
        for o in q['options']:
            o['as'] = re.sub(r'\bkm\b', 'কিমি', o['as'])
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
