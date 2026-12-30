#!/usr/bin/env python3
"""Explanations for the height and distance rows."""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import verify_hd as V

P = V.P
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
T = {30: '1/√3', 45: '1', 60: '√3'}
C = {30: '√3', 45: '1', 60: '1/√3'}
RATIO = {30: 0.5774, 45: 1.0, 60: 1.7321}


def f(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.')


def nice(x):
    """Print an exact radical where the value is one, else two decimals."""
    for d, lab in ((math.sqrt(3), '√3'), (math.sqrt(2), '√2')):
        k = x / d
        if k >= 1 and abs(k - round(k, 2)) < 0.02:
            ks = f'{k:.2f}'.rstrip('0').rstrip('.')
            return ks + lab
    if abs(x - round(x)) < 0.02:
        return str(int(round(x)))
    return f'{x:.2f}'


def name(kind):
    return {'height': ('height of the tower or cliff', 'স্তম্ভ বা শিলৰ উচ্চতা'),
            'shadow': ('length of the shadow', 'ছাঁৰ দীঘ'),
            'ladder': ('height reached on the wall', 'বেৰত ওপৰলৈ যোৱা উচ্চতা'),
            'closer': ('height of the tower', 'স্তম্ভৰ উচ্চতা'),
            'twotowers': ('distance between the two towers', 'দুটা স্তম্ভৰ মাজৰ দূৰত্ব'),
            'tree': ('height of the standing part', 'থিয় হৈ থকা অংশৰ উচ্চতা'),
            'distance': ('distance from the foot', 'পাদদেশৰ পৰা দূৰত্ব'),
            'opposite': ('distance between the two objects', 'দুটা বস্তুৰ মাজৰ দূৰত্ব')}[kind]


COT = {a: 1 / RATIO[a] for a in (30, 45, 60)}


def mistakes(kind, extra, val):
    """The usual wrong readings of the same triangle."""
    out = {}
    if kind == 'height':
        d, th = extra
        out[d * math.sin(math.radians(th))] = ('using sine where tangent belongs, which measures the line of sight',
                                               'tangent ৰ ঠাইত sine ব্যৱহাৰ কৰি')
        out[d * math.cos(math.radians(th))] = ('using cosine, which measures the line of sight',
                                               'cosine ব্যৱহাৰ কৰি')
        out[d * COT[th]] = ('dividing by tan instead of multiplying, the rule for a shadow',
                            'গুণ নকৰি tan ৰে হৰণ কৰি')
        out[val / 2] = ('half the right value', 'শুদ্ধ মানৰ আধা')
        out[val * 2] = ('twice the right value', 'শুদ্ধ মানৰ দুগুণ')
    elif kind == 'shadow':
        h, th = extra
        out[h * RATIO[th]] = ('multiplying by tan instead of dividing, which swaps the two sides',
                              'হৰণ নকৰি tan ৰে গুণ কৰি')
        out[h * math.sin(math.radians(th))] = ('using sine, which measures the line of sight',
                                              'sine ব্যৱহাৰ কৰি')
        out[h * math.cos(math.radians(th))] = ('using cosine, which measures the line of sight',
                                              'cosine ব্যৱহাৰ কৰি')
        out[val / 2] = ('half the right value', 'শুদ্ধ মানৰ আধা')
    elif kind == 'ladder':
        Ln, th = extra
        out[Ln * math.cos(math.radians(th))] = ('the distance of the foot from the wall, not the height',
                                               'বেৰৰ পৰা ভৰিৰ দূৰত্ব, উচ্চতা নহয়')
        out[Ln * RATIO[th]] = ('multiplying by tan, which mixes the two legs',
                               'tan ৰে গুণ কৰি')
        out[Ln / 2] = ('half the ladder length, with the angle ignored', 'জখলাৰ আধা, কোণ পাহৰি')
    elif kind == 'closer':
        a, x, b = extra
        out[x * RATIO[a]] = (f'{x} × tan {a}°, using the first angle with the walked distance as if it were the base',
                             f'{x} × tan {a}°, প্ৰথম কোণটো আৰু খোজটোকে ভূমি ধৰি')
        out[x * RATIO[b]] = (f'{x} × tan {b}°, using the second angle the same wrong way',
                             f'{x} × tan {b}°, দ্বিতীয় কোণটোৱেই একে ভুলেৰে')
        out[x / (COT[a] + COT[b])] = ('adding the two cotangents instead of subtracting them',
                                      'দুয়োটা cotangent যোগ কৰি, বিয়োগ নকৰি')
    elif kind == 'twotowers':
        H, h, th = extra
        out[(H - h) * RATIO[th]] = ('multiplying by tan instead of dividing', 'হৰণ নকৰি tan ৰে গুণ কৰি')
        out[H * COT[th]] = ('using the full height of the higher tower and forgetting the lower one',
                            'ওখ স্তম্ভৰ সম্পূৰ্ণ উচ্চতা লৈ চাপৰটো পাহৰি')
        out[(H + h) * COT[th]] = ('adding the two heights instead of subtracting them',
                                  'দুয়োটা উচ্চতা যোগ কৰি, বিয়োগ নকৰি')
    elif kind == 'tree':
        H, dist, th, brk = extra
        dist = V.val_of(dist)
        out[dist * RATIO[th]] = ('the height of the break above the ground, not the standing part',
                                 'ভঙা ঠাইৰ উচ্চতা, থিয় অংশ নহয়')
        out[brk] = ('the length of the broken part itself', 'ভঙা অংশৰ দীঘেই')
        out[H - dist * RATIO[th]] = ('subtracting the break height from the tree instead of the broken length',
                                     'ভঙা অংশৰ দীঘৰ সলনি ভঙা ঠাইৰ উচ্চতা বিয়োগ কৰি')
    elif kind == 'distance':
        h, th = extra
        out[h * RATIO[th]] = ('multiplying by tan instead of dividing, the height rule',
                              'হৰণ নকৰি tan ৰে গুণ কৰি, উচ্চতাৰ নিয়ম')
        out[h * math.sin(math.radians(th))] = ('using sine, which measures the line of sight',
                                              'sine ব্যৱহাৰ কৰি')
        out[h * math.cos(math.radians(th))] = ('using cosine, which measures the line of sight',
                                              'cosine ব্যৱহাৰ কৰি')
    else:
        h, a, b = extra
        out[h * (COT[a] - COT[b])] = ('subtracting the cotangents, which puts both objects on the same side',
                                      'cotangent বিয়োগ কৰি, যেন দুয়োটা বস্তু একে ফালেই')
        out[h * COT[a]] = (f'the distance to the object at {a}° only', f'কেৱল {a}° ৰ বস্তুলৈ দূৰত্ব')
        out[h * COT[b]] = (f'the distance to the object at {b}° only', f'কেৱল {b}° ৰ বস্তুলৈ দূৰত্ব')
    # a length printed in the stem and copied instead of computed (angles are not lengths)
    idx = {'height': [0], 'shadow': [0], 'ladder': [0], 'closer': [1], 'twotowers': [0, 1],
           'distance': [0], 'opposite': [0], 'tree': [0]}[kind]
    given = [extra[k] for k in idx]
    if kind == 'tree':
        given.append(V.val_of(extra[1]))
    for g in given:
        out.setdefault(float(g), (f'the length {f(g)} m copied from the stem, not worked out',
                                  f'প্ৰশ্নত দিয়া {f(g)} মিটাৰকে লৈ'))
    return out


OUT = {}
for i, q in enumerate(qs):
    kind, val, extra = V.ROWS[i]
    key = q['options'][q['correct']]['en']
    wrongs = [(j, q['options'][j]['en']) for j in range(4) if j != q['correct']]
    what, what_as = name(kind)
    if kind in ('height', 'twotowers'):
        if kind == 'height':
            d, th = extra
            en = (f'The tower, the ground distance and the line of sight form a right triangle in which the height is '
                  f'the side opposite the angle, so height = distance × tan θ = {d} × tan {th}° = {d} × {T[th]} = '
                  f'{nice(val)} m. ')
            as_ = (f'স্তম্ভ, মাটিৰ দূৰত্ব আৰু দৃষ্টিৰেখাই সমকোণী ত্ৰিভুজ গঠন কৰে, য\'ত উচ্চতা কোণৰ বিপৰীত বাহু, গতিকে '
                   f'উচ্চতা = দূৰত্ব × tan θ = {d} × tan {th}° = {d} × {T[th]} = {nice(val)} মিটাৰ। ')
            fml_en = f'{d} tan {th}°'
            fml_as = f'{d} tan {th}°'
        else:
            H, h, th = extra
            en = (f'The drop from the higher tower to the lower one is {H} − {h} = {H - h} m, and that drop faces the '
                  f'angle of depression {th}°, so the horizontal distance is {H - h} ÷ tan {th}° = {H - h} × {C[th]} = '
                  f'{nice(val)} m. ')
            as_ = (f'ওখ স্তম্ভৰ পৰা চাপৰ স্তম্ভলৈ পাৰ্থক্য {H} − {h} = {H - h} মিটাৰ, আৰু সেই পাৰ্থক্যই অৱনতি কোণ '
                   f'{th}° ৰ বিপৰীতে থাকে, গতিকে অনুভূমিক দূৰত্ব = {H - h} ÷ tan {th}° = {H - h} × {C[th]} = '
                   f'{nice(val)} মিটাৰ। ')
            fml_en = f'({H} − {h}) cot {th}°'
            fml_as = f'({H} − {h}) cot {th}°'
    elif kind in ('shadow', 'distance'):
        h, th = extra
        if kind == 'shadow':
            en = (f'The tower is the side opposite the sun angle and the shadow is the side next to it, so the shadow '
                  f'is height ÷ tan θ = {h} ÷ tan {th}° = {h} × {C[th]} = {nice(val)} m. ')
        else:
            en = (f'The flying height is the side opposite the angle of elevation and the ground distance is the side '
                  f'next to it, so the distance is height ÷ tan θ = {h} ÷ tan {th}° = {h} × {C[th]} = {nice(val)} m. ')
        word = 'shadow' if kind == 'shadow' else 'distance'
        as_ = (f'স্তম্ভটো সূৰ্যৰ কোণৰ বিপৰীত বাহু আৰু {"ছাঁ" if kind == "shadow" else "দূৰত্ব"} তাৰ কাষৰ বাহু, গতিকে '
               f'{"ছাঁ" if kind == "shadow" else "দূৰত্ব"} = উচ্চতা ÷ tan θ = {h} ÷ tan {th}° = {h} × {C[th]} = '
               f'{nice(val)} মিটাৰ। ')
        fml_en = f'{h} cot {th}°'
        fml_as = f'{h} cot {th}°'
    elif kind == 'ladder':
        Ln, th = extra
        en = (f'The ladder is the hypotenuse and the wall height is the side opposite the angle it makes with the '
              f'ground, so height = ladder × sin θ = {Ln} × sin {th}° = {nice(val)} m. ')
        as_ = (f'জখলা কৰ্ণ আৰু বেৰৰ উচ্চতা মাটিৰ লগত হোৱা কোণৰ বিপৰীত বাহু, গতিকে উচ্চতা = জখলা × sin θ = '
               f'{Ln} × sin {th}° = {nice(val)} মিটাৰ। ')
        fml_en = f'{Ln} sin {th}°'
        fml_as = f'{Ln} sin {th}°'
    elif kind == 'closer':
        a, x, b = extra
        en = (f'The tower height h is the same in both triangles, so h = {x} ÷ (cot {a}° − cot {b}°) = {x} ÷ '
              f'({C[a]} − {C[b]}) = {nice(val)} m. The step of {x} m is the difference of the two ground distances, which '
              f'is why it is divided by the difference of the cotangents. ')
        as_ = (f'দুয়োটা ত্ৰিভুজতে স্তম্ভৰ উচ্চতা h একেই, গতিকে h = {x} ÷ (cot {a}° − cot {b}°) = {x} ÷ '
               f'({C[a]} − {C[b]}) = {nice(val)} মিটাৰ। {x} মিটাৰ খোজটোৱেই দুই মাটিৰ দূৰত্বৰ পাৰ্থক্য, সেয়ে '
               f'cotangent ৰ পাৰ্থক্যই হৰণ কৰা হয়। ')
        fml_en = f'{x} ÷ (cot {a}° − cot {b}°)'
        fml_as = f'{x} ÷ (cot {a}° − cot {b}°)'
    elif kind == 'tree':
        H, dist, th, brk = extra
        en = (f'The broken part reaches the ground at {dist} m from the foot and makes {th}° with the ground, so its '
              f'length is {dist} ÷ cos {th}° = {f(brk)} m. The standing part is what is left of {H} m, that is '
              f'{H} − {f(brk)} = {nice(val)} m. ')
        as_ = (f'ভঙা অংশই পাদদেশৰ পৰা {dist} মিটাৰত মাটি স্পৰ্শ কৰি মাটিৰ লগত {th}° কোণ কৰে, গতিকে তাৰ দীঘ = '
               f'{dist} ÷ cos {th}° = {f(brk)} মিটাৰ। থিয় হৈ থকা অংশ = {H} − {f(brk)} = {nice(val)} মিটাৰ। ')
        fml_en = f'{H} − {dist} ÷ cos {th}°'
        fml_as = f'{H} − {dist} ÷ cos {th}°'
    else:  # opposite
        h, a, b = extra
        en = (f'Each object sits on its own side of the tower, so the two ground distances add: h cot {a}° + h cot {b}° '
              f'= {h} × ({C[a]} + {C[b]}) = {nice(val)} m. ')
        as_ = (f'প্ৰতিটো বস্তু স্তম্ভৰ নিজৰ নিজৰ ফালে, গতিকে দুই মাটিৰ দূৰত্ব যোগ হয়: h cot {a}° + h cot {b}° = '
               f'{h} × ({C[a]} + {C[b]}) = {nice(val)} মিটাৰ। ')
        fml_en = f'{h}(cot {a}° + cot {b}°)'
        fml_as = f'{h}(cot {a}° + cot {b}°)'

    cands = mistakes(kind, extra, val)
    hit, miss = [], []
    for j, o in wrongs:
        got = V.val_of(o)
        if got is None:
            miss.append((j, o, None))
            continue
        m = next(((a, b) for v, (a, b) in cands.items() if abs(v - got) < 0.05), None)
        if m:
            hit.append((j, o, m))
            continue
        ratio = got / val
        if abs(ratio - 2) < 0.01:
            hit.append((j, o, ('twice the right value, from doubling one side of the triangle',
                               'শুদ্ধ মানৰ দুগুণ, ত্ৰিভুজৰ এটা বাহু দুগুণ কৰি')))
        elif abs(ratio - 0.5) < 0.01:
            hit.append((j, o, ('half the right value, from halving one side',
                               'শুদ্ধ মানৰ আধা, এটা বাহু আধা কৰি')))
        elif abs(got - val * math.sqrt(3)) < 0.05 or abs(got - val / math.sqrt(3)) < 0.05:
            hit.append((j, o, ('the same figure with √3 used the other way up, that is the other ratio for this angle',
                               'একেই সংখ্যা কিন্তু √3 ওলোটা ফালে ব্যৱহাৰ কৰি')))
        else:
            miss.append((j, o, None))
    if hit:
        en += 'The wrong choices are the same triangle read wrongly: ' + '; '.join(
            f'option {L[j]}, {o}, is {w[0]}' for j, o, w in hit) + '. '
        as_ += 'ভুল বাছনিবোৰ একেই ত্ৰিভুজ ভুলকৈ পঢ়াৰ ফল: ' + '; '.join(
            f'বিকল্প {L[j]} ({o}) — {w[1]}' for j, o, w in hit) + '। '
    if miss:
        en += ('The remaining options — ' + ', '.join(f'{L[j]} ({o})' for j, o, _ in miss)
               + f' — are not any side of the triangle that the row describes, whose {what} is {nice(val)} m. ')
        as_ += ('বাকী বিকল্প — ' + ', '.join(f'{L[j]} ({o})' for j, o, _ in miss)
                + f' — এই পংক্তিৰ ত্ৰিভুজৰ কোনো বাহু নহয়, যাৰ {what_as} {nice(val)} মিটাৰ। ')
    en += f'Check: putting the given figures into {fml_en} again gives {nice(val)} m.'
    as_ += f'পৰীক্ষা: দিয়া মাপ {fml_as} ত পুনৰ বহুৱালে {nice(val)} মিটাৰ পোৱা যায়।'
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-hd-1371.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), len({v[1] for v in OUT.values()}))
for i in (0, 19, 25, 35, 84):
    print(i, '|', OUT[str(i)][0][:340])
