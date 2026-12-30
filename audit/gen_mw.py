#!/usr/bin/env python3
"""Build mirror / water image explanations from each row's own transforms and dot position."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_mw as V

qs = V.qs
L = 'ABCD'
OUT = {}

R_X, R_Y = V.R_X, V.R_Y
ROT180 = (-1, 0, 100, 0, -1, 100)
ID = (1, 0, 0, 0, 1, 0)


def apply(m, p):
    return (m[0] * p[0] + m[1] * p[1] + m[2], m[3] * p[0] + m[4] * p[1] + m[5])


def inv(m):
    a, b, c, d, e, f = m
    det = a * e - b * d
    ia, ib, id_, ie = e / det, -b / det, -d / det, a / det
    return (ia, ib, -(ia * c + ib * f), id_, ie, -(id_ * c + ie * f))


def describe(rel):
    """what an option does to the drawing, from its own extra transform"""
    if V.same(rel, ID):
        return ('left the drawing exactly as it is', 'চিত্ৰটো যেনে আছে তেনেই ৰাখিছে')
    if V.same(rel, R_X):
        return ('flipped it left to right', 'বাওঁ-সোঁ ওলোটাইছে')
    if V.same(rel, R_Y):
        return ('flipped it top to bottom, which is the water image', 'ওপৰ-তল ওলোটাইছে, সেয়া পানীৰ প্ৰতিবিম্ব')
    if V.same(rel, ROT180):
        return ('turned it upside down with a half turn', 'আধা ঘূৰ্ণন দি ওপৰ-তল সলনি কৰিছে')
    det = rel[0] * rel[4] - rel[1] * rel[3]
    if det > 0:
        import math
        ang = round(math.degrees(math.atan2(rel[3], rel[0])))
        return (f'turned it by {ang} degrees', f'{ang} ডিগ্ৰী ঘূৰাইছে')
    return ('flipped it about a slanted line', 'এডাল হেলনীয়া ৰেখাৰ সাপেক্ষে ওলোটাইছে')


def quad(x, y):
    v = 'top' if y < 50 else 'bottom'
    h = 'left' if x < 50 else 'right'
    return f'{v} {h}'


QUAD_AS = {'top right': 'ওপৰ সোঁ', 'top left': 'ওপৰ বাওঁ', 'bottom right': 'তল সোঁ', 'bottom left': 'তল বাওঁ'}

TEXT = {
 80: ('A vertical mirror reverses the figure left to right, so digit 2 comes out as a reversed 2 and never as an exact copy of another digit. The three other choices are true of a mirror image — it is a reversed 2, it is laterally inverted and it differs from the original — so only "the same as digit 5 exactly" is the false one the stem asks for.',
      'উলম্ব দাপোণে চিত্ৰটো বাওঁ-সোঁ ওলোটায়, গতিকে 2 অংক ওলোটা 2 হৈ পৰে, আন অংকৰ হুবহু নকল নহয়। বাকী তিনিটা উক্তি দাপোণ প্ৰতিবিম্বৰ ক্ষেত্ৰত সঁচা — ই ওলোটা 2, কাষলৈ উলটি যোৱা, আৰু মূল 2ৰ পৰা বেলেগ — গতিকে অসত্যটো কেৱল "ঠিক 5 অংকৰ দৰে"।',
      'the mirror image of 2 is a reversed 2, not the digit 5, so the false claim is "exactly the same as 5"'),
 81: ('The water image is the reflection in a horizontal line, and H is built from two uprights and a crossbar, so flipping it top to bottom leaves exactly the same letter. I, N and X do not survive that flip as an H, and a half turn or a side mirror would not produce H either.',
      'পানীৰ প্ৰতিবিম্ব অনুভূমিক ৰেখাত প্ৰতিফলন, আৰু H দুটা থিয় ৰেখা আৰু এডাল মাজৰ ৰেখাৰে গঠিত, গতিকে ওপৰ-তল ওলোটালেও আখৰটো একেই থাকে। I, N আৰু X এনে ওলোটনিৰ পিছত H নহয়।',
      'H is unchanged by a top-bottom flip, so the water image of H is H'),
 82: ('A mirror on the right reverses the order of the letters and turns each one sideways, so CODE reads EDOC with every letter laterally inverted. CDOE keeps the letters out of order, CODE is unchanged and ODEC swaps the wrong pair, so none of them is the mirror image.',
      'সোঁফালৰ দাপোণে আখৰৰ ক্ৰম ওলোটায় আৰু প্ৰতিটো আখৰ কাষলৈ ঘূৰায়, গতিকে CODE ৰ প্ৰতিবিম্ব EDOC। CDOE ত ক্ৰম ভুল, CODE অপৰিৱৰ্তিত, ODEC ত ভুল যোৰা সলনি হৈছে।',
      'the mirror reverses the order, so CODE becomes EDOC'),
 83: ('The water image is the reflection in a horizontal line, and 0 is symmetric about its centre, so its water image is 0 itself. An 8 has two loops, a 6 and a 9 each turn into the other under a half turn, so none of them is the water image of 0.',
      'পানীৰ প্ৰতিবিম্ব অনুভূমিক ৰেখাত প্ৰতিফলন, আৰু 0 কেন্দ্ৰৰ সাপেক্ষে সমমিত, গতিকে ইয়াৰ পানীৰ প্ৰতিবিম্ব 0 নিজেই। 8 ৰ দুটা বৃত্ত, 6 আৰু 9 আধা ঘূৰ্ণণত এটাই আনটো হয়।',
      '0 is unchanged by a top-bottom flip, so the water image of 0 is 0'),
 84: ('A mirror on the right reverses the order of the letters and turns each one sideways, so TIME reads EMIT. TIME is unchanged, ETIM moves only the last letter and MITE moves only the first, so only EMIT is the full mirror image.',
      'সোঁফালৰ দাপোণে আখৰৰ ক্ৰম ওলোটায় আৰু প্ৰতিটো আখৰ কাষলৈ ঘূৰায়, গতিকে TIME ৰ প্ৰতিবিম্ব EMIT। TIME অপৰিৱৰ্তিত, ETIM ত মাত্ৰ শেষ আখৰ, MITE ত মাত্ৰ প্ৰথম আখৰ সলনি হৈছে।',
      'the mirror reverses the order, so TIME becomes EMIT'),
 85: ('The water image is the reflection in a horizontal line, and W has two arms sloping up from a middle point, so a top-bottom flip turns it into M. W is unchanged, V loses its middle peak and A has a crossbar, so only M answers the flip.',
      'পানীৰ প্ৰতিবিম্ব অনুভূমিক ৰেখাত প্ৰতিফলন, আৰু W ৰ দুটা হাত মাজৰ বিন্দুৰ পৰা ওপৰলৈ যায়, গতিকে ওপৰ-তল ওলোটালে M হয়। W অপৰিৱৰ্তিত, V ৰ মাজৰ শিখৰ নাই, A ত আড়ি ৰেখা আছে।',
      'a top-bottom flip turns W into M'),
 86: ('A vertical mirror keeps every point at the same height and swaps left with right, so a digit looks the same only when it is symmetric that way. 0 is such a digit; 2, 3 and 5 all lean one way, so each of them changes into something else in the mirror.',
      'উলম্ব দাপোণে উচ্চতা একেই ৰাখি বাওঁ-সোঁ সলনি কৰে, গতিকে তেনে সমমিতি থকা অংকহে একেই দেখা যায়। 0 তেনে অংক; 2, 3 আৰু 5 এফালে হালি থাকে, গতিকে দাপোণত সিহঁত সলনি হয়।',
      '0 is symmetric left to right, so it is the digit that a vertical mirror leaves alone'),
 87: ('The water image is the reflection in a horizontal line, so the loop of 6 moves from the bottom to the top and the digit becomes 9. 6 is unchanged, 8 stays 8 under that flip and 0 stays 0, so only 9 is the water image of 6.',
      'পানীৰ প্ৰতিবিম্ব অনুভূমিক ৰেখাত প্ৰতিফলন, গতিকে 6 ৰ বৃত্তটো তলৰ পৰা ওপৰলৈ যায় আৰু অংকটো 9 হয়। 6 অপৰিৱৰ্তিত, 8 ৰ 8 থাকে, 0 ৰ 0 থাকে।',
      'a top-bottom flip turns 6 into 9'),
}

FIN_AS = {80: '2 ৰ দাপোণ প্ৰতিবিম্ব ওলোটা 2, 5 নহয়, গতিকে অসত্যটো "ঠিক 5 অংকৰ দৰে"', 81: 'ওপৰ-তল ওলোটনিত H অপৰিৱৰ্তিত, গতিকে H ৰ পানীৰ প্ৰতিবিম্ব H', 82: 'দাপোণে ক্ৰম ওলোটায়, গতিকে CODE ৰ প্ৰতিবিম্ব EDOC', 83: 'ওপৰ-তল ওলোটনিত 0 অপৰিৱৰ্তিত, গতিকে 0 ৰ পানীৰ প্ৰতিবিম্ব 0', 84: 'দাপোণে ক্ৰম ওলোটায়, গতিকে TIME ৰ প্ৰতিবিম্ব EMIT', 85: 'ওপৰ-তল ওলোটনিত W ৰ পৰা M হয়', 86: '0 বাওঁ-সোঁ সমমিত, গতিকে উলম্ব দাপোণত সেয়াই অপৰিৱৰ্তিত থাকে', 87: 'ওপৰ-তল ওলোটনিত 6 ৰ পৰা 9 হয়'}

for i, q in enumerate(qs):
    if 'fig' not in q:
        en, as_, fin = TEXT[i]
        OUT[str(i)] = (en + f' Check: {fin}.', as_ + ' পৰীক্ষা: ' + FIN_AS[i] + '।')
        continue

    mirror = 'mirror image' in q['q']['en']
    G = V.net(q['fig'])
    Gi = inv(G)
    want = V.mul(R_X if mirror else R_Y, G)
    cm = re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', q['fig'])
    dot0 = (float(cm.group(1)), float(cm.group(2)))
    dg = apply(G, dot0)
    dk = apply(want, dot0)
    k = q['correct']

    rule_en = ('A mirror image flips the drawing left to right about a vertical line: every point keeps its height and '
               'moves to the other side, so a point at x lands at 100 minus x.'
               if mirror else
               'A water image flips the drawing top to bottom about a horizontal line: every point keeps its side and '
               'moves to the other end, so a point at y lands at 100 minus y.')
    rule_as = ('দাপোণ প্ৰতিবিম্বে চিত্ৰখন উলম্ব ৰেখাৰ সাপেক্ষে বাওঁ-সোঁ ওলোটায়: প্ৰতিটো বিন্দুৰ উচ্চতা একেই থাকে আৰু '
               'বিপৰীত ফালে যায়, গতিকে x বিন্দু 100-x ত পৰে।'
               if mirror else
               'পানীৰ প্ৰতিবিম্বে চিত্ৰখন অনুভূমিক ৰেখাৰ সাপেক্ষে ওপৰ-তল ওলোটায়: প্ৰতিটো বিন্দুৰ কাষ একেই থাকে আৰু '
               'বিপৰীত মূৰত যায়, গতিকে y বিন্দু 100-y ত পৰে।')

    pts = re.search(r'points="([^"]+)"', q['fig']).group(1).split()
    corners = [apply(G, tuple(float(v) for v in c.split(','))) for c in pts]
    moved = [apply(want, tuple(float(v) for v in c.split(','))) for c in pts]
    far = max(range(len(corners)), key=lambda t: abs(moved[t][0] - corners[t][0]) + abs(moved[t][1] - corners[t][1]))
    x1, y1 = corners[far]
    lx, ly = moved[far]
    x1, y1, lx, ly = (round(v, 1) for v in (x1, y1, lx, ly))

    if mirror:
        spec_en = (f'In the given drawing the dot sits at the {quad(*dg)}, and the mirror image must put it at the '
                   f'{quad(*dk)}, the same height on the other side.')
        spec_as = (f'দিয়া চিত্ৰত বিন্দুটো {QUAD_AS[quad(*dg)]} আছে, দাপোণ প্ৰতিবিম্বত সেয়া {QUAD_AS[quad(*dk)]} '
                   f'থাকিব লাগে, অৰ্থাৎ একেই উচ্চতাত বিপৰীত ফালে।')
        kind_en, kind_as = 'the left-right flip', 'বাওঁ-সোঁ ওলোটনি'
    else:
        spec_en = (f'In the given drawing the dot sits at the {quad(*dg)}, and the water image must put it at the '
                   f'{quad(*dk)}, the same side at the other end.')
        spec_as = (f'দিয়া চিত্ৰত বিন্দুটো {QUAD_AS[quad(*dg)]} আছে, পানীৰ প্ৰতিবিম্বত সেয়া {QUAD_AS[quad(*dk)]} '
                   f'থাকিব লাগে, অৰ্থাৎ একেই কাষত বিপৰীত মূৰত।')
        kind_en, kind_as = 'the top-bottom flip', 'ওপৰ-তল ওলোটনি'

    spec_en += (f' The outline has {len(pts)} corners, and the corner that moves furthest, at ({x1:g},{y1:g}), has '
                f'to land at ({lx:g},{ly:g}).')
    spec_as += (f' আকৃতিটোৰ {len(pts)} টা চুক আছে, আৰু আটাইতকৈ বেছি যোৱা চুকটো ({x1:g},{y1:g}) ৰ পৰা ({lx:g},{ly:g}) '
                f'লৈ যাব লাগে।')

    wrong_en, wrong_as = [], []
    for j, o in enumerate(q['options']):
        if j == k:
            continue
        rel = V.mul(V.net(o['fig']), Gi)
        de, da = describe(rel)
        dj = apply(V.net(o['fig']), dot0)
        wrong_en.append(f'option {L[j]} {de} and leaves the dot at the {quad(*dj)}')
        wrong_as.append(f'বিকল্প {L[j]} এ {da} আৰু বিন্দুটো {QUAD_AS[quad(*dj)]} ৰাখে')

    en = (f'{rule_en} {spec_en} Option {L[k]} is the only one that shows {kind_en}: the other three are not that '
          f'flip, because {"; ".join(wrong_en)}. Check: only option {L[k]} has the dot at the {quad(*dk)} with '
          f'{"its height kept" if mirror else "its side kept"}, so it is the answer.')
    as_ = (f'{rule_as} {spec_as} কেৱল বিকল্প {L[k]} ত {kind_as} দেখা যায়: বাকী তিনিটা সেই ওলোটনি নহয়, কাৰণ '
           f'{"; ".join(wrong_as)}। পৰীক্ষা: কেৱল বিকল্প {L[k]} ত বিন্দুটো {QUAD_AS[quad(*dk)]} ত আছে আৰু '
           f'{"উচ্চতা একেই" if mirror else "কাষ একেই"}, গতিকে সেয়াই উত্তৰ।')
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-mw-1359.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 20, 56, 80):
    print(i, '|', OUT[str(i)][0][:320])
    print('   AS:', OUT[str(i)][1][:220])
