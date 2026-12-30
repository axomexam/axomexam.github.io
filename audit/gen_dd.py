#!/usr/bin/env python3
"""Build explanations for the direction-distance bank from each row's own legs."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'
qs = json.load(open('/tmp/b1354w3.json', encoding='utf8'))
D = {'north': (0, 1), 'south': (0, -1), 'east': (1, 0), 'west': (-1, 0)}
ASD = {'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূব', 'west': 'পশ্চিম'}
KEYAS = {'North-East': 'উত্তৰ-পূব', 'North-West': 'উত্তৰ-পশ্চিম', 'South-East': 'দক্ষিণ-পূব',
         'South-West': 'দক্ষিণ-পশ্চিম'}
DIRAS = KEYAS

TURN = {
    '0': ("Facing north, a right turn of 90° swings the face one quarter clockwise, and one quarter clockwise from north is east. "
          "The turn is exactly one quarter, so the face lands on the next compass point, which is east.",
          "West is what a left turn gives, south what two right turns give, and north what no turn at all gives, so none of them "
          "follows a single right turn",
          "উত্তৰলৈ মুখ কৰি 90° সোঁফালে ঘূৰিলে মুখ ঘড়ীৰ দিশে এচুক ঘূৰে, আৰু উত্তৰৰ পৰা ঘড়ীৰ দিশে এচুক হৈছে পূব। "
          "ঘূৰণটো ঠিক এচুক, গতিকে মুখ পৰৱৰ্তী দিশ পূবত পৰে।",
          "পশ্চিম হবলৈ বাওঁফালে ঘূৰিব লাগিলহেঁতেন, দক্ষিণ হবলৈ দুটা সোঁ ঘূৰণ লাগে, উত্তৰ হবলৈ এটাও ঘূৰণ নহব"),
    '3': ("Each right turn moves the face a quarter clockwise, so north goes to east and a second turn to south.",
          "East is only one turn, west is two turns the other way, and north is no turn at all.",
          "প্ৰতিটো সোঁ ঘূৰণে মুখ ঘড়ীৰ দিশে এচুক ঘূৰায়, গতিকে উত্তৰৰ পৰা পূব আৰু দ্বিতীয় ঘূৰণত দক্ষিণ।",
          "পূব হবলৈ এটা ঘূৰণহে লাগে, পশ্চিম হবলৈ বিপৰীত দিশে দুটা, উত্তৰ হবলৈ এটাও নহয়"),
}


def legs_of(en):
    return [(int(n), d) for n, d in re.findall(r'(\d+) km (north|south|east|west)', en)]


def net(legs):
    dx = sum(n * D[d][0] for n, d in legs)
    dy = sum(n * D[d][1] for n, d in legs)
    return dx, dy


def side(v, pos, neg):
    return (abs(v), pos if v > 0 else neg) if v else (0, '')


out = {}
for i, q in enumerate(qs):
    en, asq = q['q']['en'], q['q']['as']
    key = q['options'][q['correct']]['en']
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    if str(i) in TURN:
        fact, why, fact_as, why_as = TURN[str(i)]
        out[str(i)] = (fact, why, fact_as, why_as + '।')
        continue
    legs = legs_of(en)
    walk_en = 'The walk is ' + ', then '.join(f'{n} km {d}' for n, d in legs) + '. '
    walk_as = 'খোজবোৰ হৈছে ' + ', তাৰ পিছত '.join(f'{n} কিঃমিঃ {ASD[d]}লৈ' for n, d in legs) + '। '
    dx, dy = net(legs)
    walk = sum(n for n, _ in legs)
    ax, ayd = abs(dx), abs(dy)
    hyp = int(round(math.hypot(dx, dy)))
    axs, ays = side(dx, 'east', 'west'), side(dy, 'north', 'south')
    asx, asy = side(dx, 'পূব', 'পশ্চিম'), side(dy, 'উত্তৰ', 'দক্ষিণ')
    if len(legs) == 1:
        n, d = legs[0]
        fact = (f'{walk_en}There is no turn, so he stands exactly {n} km {d} of the start and the distance is {n} km.')
        fact_as = (f'{walk_as}ঘূৰণ নাই, গতিকে আৰম্ভণিৰ পৰা {n} কিঃমিঃ {ASD[d]}ত থাকে আৰু দূৰত্ব {n} কিঃমিঃ।')
        why, why_as = [], []
        for w in wrongs:
            v = int(re.sub(r'\D', '', w))
            if v == 2 * n:
                why.append(f'{w} doubles the single walk')
                why_as.append(f'{w} এ এটা খোজকে দুগুণ কৰে')
            else:
                why.append(f'{w} does not match the one leg of {n} km')
                why_as.append(f'{w} এ {n} কিঃমিঃ ৰ এটা খোজৰ সৈতে নিমিলে')
    elif 'direction' in en:
        d_en = ('north' if dy > 0 else 'south') + '-east' if dx > 0 else ('north' if dy > 0 else 'south') + '-west'
        fact = (f'{walk_en}The net is {ax} km {"east" if dx > 0 else "west"} and {ayd} km {"north" if dy > 0 else "south"}, '
                f'so he stands in the {key.lower()} quarter from the start.')
        fact_as = (f'{walk_as}নিট হয় {asx[0]} কিঃমিঃ {asx[1]} আৰু {asy[0]} কিঃমিঃ {asy[1]}, গতিকে আৰম্ভণিৰ পৰা '
                   f'{KEYAS[key]} দিশত থাকে।')
        why, why_as = [], []
        for w in wrongs:
            wrong_side = []
            if 'West' in w and dx > 0:
                wrong_side.append('west')
            if 'East' in w and dx < 0:
                wrong_side.append('east')
            if 'South' in w and dy > 0:
                wrong_side.append('south')
            if 'North' in w and dy < 0:
                wrong_side.append('north')
            bad = ' and the '.join(wrong_side) if wrong_side else 'that quarter'
            where = f'{"north" if dy > 0 else "south"} and {"east" if dx > 0 else "west"}'
            why.append(f'{w} would need him to stand to the {bad}, while the legs leave him {where} of the start')
            why_as.append(f'{w} হবলৈ {DIRAS[w]} ফালে যোৱা খোজ লাগিলহেঁতেন, কিন্তু তেওঁ '
                          f'{asx[1]} আৰু {asy[1]} ফালেহে আছে')
    elif not dx or not dy:
        d = 'north' if dy > 0 else ('south' if dy < 0 else ('east' if dx > 0 else 'west'))
        n = abs(dx) or abs(dy)
        fact = (f'{walk_en}The two legs lie on one line, so the net is a single run of {n} km {d} and the '
                f'distance is {n} km.')
        fact_as = (f'{walk_as}দুয়োটা খোজ একে ৰেখাত, গতিকে নিট এটা {n} কিঃমিঃ {ASD[d]} খোজ, আৰু দূৰত্ব {n} কিঃমিঃ।')
        why, why_as = [], []
        for w in wrongs:
            v = int(re.sub(r'\D', '', w))
            if v == walk:
                why.append(f'{w} adds both legs as if they went the same way')
                why_as.append(f'{w} এ দুয়োটা খোজ একে ফালে বুলি যোগ কৰে')
            elif v == ax * ayd or v == 2 * n:
                why.append(f'{w} doubles the net run of {n} km')
                why_as.append(f'{w} এ {n} কিঃমিঃ ৰ নিট খোজ দুগুণ কৰে')
            else:
                why.append(f'{w} is neither the net run of {n} km nor the walk of {walk} km')
                why_as.append(f'{w} এ {n} কিঃমিঃ নিট খোজো নহয়, {walk} কিঃমিঃ খোজো নহয়')
    else:
        fact = (f'{walk_en}The net is {ax} km {"east" if dx > 0 else "west"} and {ayd} km {"north" if dy > 0 else "south"}, '
                f'so the straight-line distance is the hypotenuse of {ax} and {ayd}, which is {hyp} km.')
        fact_as = (f'{walk_as}নিট হয় {asx[0]} কিঃমিঃ {asx[1]} আৰু {asy[0]} কিঃমিঃ {asy[1]}, গতিকে সৰলৰেখাৰ দূৰত্ব '
                   f'{ax} আৰু {ayd} ৰ সমকোণী ত্ৰিভুজৰ কৰ্ণ, অৰ্থাৎ {hyp} কিঃমিঃ।')
        why, why_as = [], []
        for w in wrongs:
            v = int(re.sub(r'\D', '', w))
            if v == walk:
                why.append(f'{w} adds every leg together, as if he walked one straight line')
                why_as.append(f'{w} এ সকলো খোজ যোগ কৰে, যেন সৰলৰেখাত খোজ কাঢ়িছে')
            elif v == abs(ax - ayd):
                why.append(f'{w} subtracts one net leg from the other')
                why_as.append(f'{w} এ এটা নিট খোজ আনটোৰ পৰা বাদ দিয়ে')
            elif v == ax * ayd:
                why.append(f'{w} multiplies the two net legs')
                why_as.append(f'{w} এ দুটা নিট খোজ পূৰণ কৰে')
            elif len(why) == 0:
                why.append(f'{w} fits neither the hypotenuse of {ax} and {ayd} nor the walk of {walk} km')
                why_as.append(f'{w} এ {ax} আৰু {ayd} ৰ কৰ্ণও নহয়, {walk} কিঃমিঃ খোজো নহয়')
            elif len(why) == 1:
                why.append(f'{w} would need both net legs to lie on one line, which they do not')
                why_as.append(f'{w} হবলৈ দুয়োটা নিট খোজ একে ৰেখাত হব লাগিলহেঁতেন, যি নহয়')
            else:
                why.append(f'{w} comes from no pair of legs in this walk')
                why_as.append(f'{w} এই খোজৰ কোনো যোৰৰ পৰাও নাহে')
    out[str(i)] = (fact, '; '.join(why) + '.', fact_as, ', '.join(why_as) + '।')

json.dump(out, open('audit/expl-dd-1354.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
for i in ('0', '1', '32', '48', '76', '82', '86'):
    print(i, '|', out[i][0])
    print('   ', out[i][1])
    print('   AS:', out[i][2])
