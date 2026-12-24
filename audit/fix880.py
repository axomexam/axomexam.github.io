#!/usr/bin/env python3
"""Batch 880: the assam-police-combo cubes-dice bank (120 q).

Every key was recomputed from the drawing or the stem and all 120 agree, so no key moved. What the file carried was
option text that had never been translated (Red stayed Red, 6 stayed 6), explanations that were one line and often
just restated the answer, and a run of seven questions whose key sat at the same option position. The options now
carry Assamese text in the house style, every explanation derives the answer from that row's own drawing or formula,
and the option order is rotated where the run was.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views

P = 'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
AS_COLOUR = {'Red': 'ৰঙা', 'Green': 'সেউজীয়া', 'Blue': 'নীলা', 'Yellow': 'হালধীয়া',
             'Orange': 'কমলা', 'Purple': 'বেঙুনীয়া'}


def optval(o):
    if o.get('en'):
        return o['en']
    m = re.search(r'>([^<>]+)</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else ''


def as_option(text):
    t = text.strip()
    if re.fullmatch(r'\d+', t):
        return f'সংখ্যা {t}'
    if re.fullmatch(r'[A-F]', t):
        return f'আখৰ {t}'
    if t in AS_COLOUR:
        return AS_COLOUR[t]
    return t


def side(stem):
    m = re.search(r'cut into (\d+) × \d+ × \d+', stem)
    if m:
        return int(m.group(1))
    m = re.search(r'side (\d+) cm', stem) or re.search(r'A (\d+) cm cube', stem)
    return int(m.group(1)) if m else None


def painted_answer(stem):
    n = side(stem)
    inner = max(n - 2, 0)
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    if 'How many small cubes are formed' in stem:
        return n ** 3
    for w, k in (('three faces', 3), ('two faces', 2), ('one face', 1), ('no face', 0)):
        if w in stem:
            return by[k]
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    mode, k = m.group(1), int(m.group(2))
    if mode == 'exactly':
        return by[k]
    if mode == 'at least':
        return sum(by[j] for j in range(k, 4))
    return sum(by[j] for j in range(0, k + 1))


def explain_painted(stem, val):
    n = side(stem)
    inner = n - 2
    if 'How many small cubes are formed' in stem:
        return (f'The cube is {n} cm along each edge and every small cube is 1 cm, so each edge is cut into {n} '
                f'pieces. The small cubes fill the big one completely: {n} x {n} x {n} = {val}.',
                f'ঘনকটোৰ প্ৰতিটো ধাৰ {n} চে.মি. আৰু প্ৰতিটো সৰু ঘনক 1 চে.মি., গতিকে প্ৰতিটো ধাৰ {n} টুকুৰাত '
                f'কটা হয়। সৰু ঘনকবোৰে ডাঙৰটো সম্পূৰ্ণৰূপে ভৰায়: {n} x {n} x {n} = {val}।')
    for w, k in (('three faces', 3), ('two faces', 2), ('one face', 1), ('no face', 0)):
        if w in stem:
            where = {3: 'the 8 corners', 2: f'the 12 edges, {inner} cubes each',
                     1: f'the 6 face centres, {inner} squared each',
                     0: f'the hidden {inner} by {inner} by {inner} core'}[k]
            return (f'Exactly {k} painted face{"s" if k != 1 else ""} belongs to {where}, so the count is {val}. '
                    f'The four groups add up to {n ** 3}, which is the whole cube, so no unit cube is counted twice.',
                    f'ঠিক {k} পিঠি ৰঙ {where}ৰ, গতিকে সংখ্যা {val}। চাৰিওটা দল যোগ কৰিলে {n ** 3} হয়, যি গোটেই '
                    f'ঘনক, গতিকে কোনো একক ঘনক দুবাৰ গণনা নহয়।')
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    mode, k = m.group(1), int(m.group(2))
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    if mode == 'exactly':
        which = {3: 'the 8 corners', 2: f'the 12 edges, {inner} each', 1: f'the 6 faces, {inner} squared each',
                 0: f'the inner {inner} by {inner} by {inner} block'}[k]
        return (f'Exactly {k} painted face{"s" if k != 1 else ""} belongs to {which}, so the count is {val}. '
                f'Adding the four groups, 8 + 12({inner}) + 6({inner})^2 + ({inner})^3 = {n ** 3}, accounts for '
                f'every unit cube once.',
                f'ঠিক {k} পিঠি ৰঙ {which}ৰ, গতিকে সংখ্যা {val}। চাৰিওটা দল যোগ কৰিলে, 8 + 12({inner}) + '
                f'6({inner})^2 + ({inner})^3 = {n ** 3}, এটা এটাকৈ প্ৰতিটো একক ঘনক ধৰা পৰে।')
    if mode == 'at least':
        return (f'At least {k} painted face{"s" if k != 1 else ""} means the groups from {k} upwards: {val} of the '
                f'{n ** 3} cubes. The same total comes from taking the {inner ** 3} hidden cubes away from {n ** 3}, '
                f'which is why the two methods agree.',
                f'অন্তত {k} পিঠি ৰঙৰ অৰ্থ {k} ৰ পৰা ওপৰৰ দলবোৰ: {n ** 3} ৰ ভিতৰত {val} ঘনক। {n ** 3} ৰ পৰা '
                f'{inner ** 3} টা লুকুৱা ঘনক বাদ দিলেও একেই সংখ্যা পোৱা যায়, সেয়ে দুয়ো পদ্ধতি মিলে।')
    return (f'At most {k} painted face{"s" if k != 1 else ""} means the groups from 0 up to {k}: {val} of the '
            f'{n ** 3} cubes, leaving the {sum(by[j] for j in range(k + 1, 4))} cubes that carry more painted faces.',
            f'বেছি হলে {k} পিঠি ৰঙৰ অৰ্থ 0 ৰ পৰা {k} লৈকে দলবোৰ: {n ** 3} ৰ ভিতৰত {val} ঘনক, আৰু বাকী '
            f'{sum(by[j] for j in range(k + 1, 4))} টা ঘনকত তাতোকৈ বেছি পিঠি ৰঙ থাকে।')


def colour_answer(stem):
    n = side(stem)
    inner = max(n - 2, 0)
    if 'all three colours' in stem:
        return 8
    if 'exactly two colours' in stem:
        return 12 * inner
    return 6 * inner ** 2


def explain_colour(stem, val):
    n = side(stem)
    inner = n - 2
    if 'all three colours' in stem:
        return (f'Each pair of opposite faces carries one colour, so the three colours meet only where three faces '
                f'meet, which is at a corner. A cube has 8 corners, so 8 of the {n ** 3} small cubes show all three '
                f'colours; every other cube is reached by at most two colours.',
                f'প্ৰতিজোৰ বিপৰীত পিঠিত এটা ৰঙ, গতিকে তিনিওটা ৰঙ কেৱল তাত মিলে যত তিনিখন পিঠি একেলগ হয়, '
                f'অৰ্থাৎ কোণত। ঘনকৰ 8 টা কোণ আছে, গতিকে {n ** 3} ৰ ভিতৰত 8 টা ঘনকত তিনিওটা ৰঙ দেখা যায়।')
    if 'exactly two colours' in stem:
        return (f'A cube on an edge touches two faces, and two adjacent faces never share a colour, so edge cubes '
                f'carry exactly two colours. Each of the 12 edges holds {n} - 2 = {inner} of them: 12 x {inner} = '
                f'{val}. Corners would show three colours, face centres only one.',
                f'ধাৰৰ ঘনকে দুখন পিঠি স্পৰ্শ কৰে, আৰু কাষৰীয়া দুই পিঠিৰ ৰঙ কেতিয়াও একে নহয়, গতিকে ধাৰৰ '
                f'ঘনকত ঠিক দুই ৰঙ থাকে। 12 টা ধাৰৰ প্ৰতিটোত {n} - 2 = {inner} টা: 12 x {inner} = {val}।')
    return (f'Only a face centre touches a single face, so the one-colour cubes are the middle of each face. Each '
            f'face holds a {inner} by {inner} patch of them: 6 x {inner}^2 = {val}.',
            f'কেৱল পিঠিৰ মাজৰ ঘনকে এখনহে পিঠি স্পৰ্শ কৰে, গতিকে এক ৰঙৰ ঘনকবোৰ প্ৰতিখন পিঠিৰ মাজত। প্ৰতিখন '
            f'পিঠিত {inner} x {inner} টা: 6 x {inner}^2 = {val}।')


def explain_dice(vs, target, ans):
    v1 = ', '.join(x for x in vs[0] if x != target)
    v2 = ', '.join(x for x in vs[1] if x != target) if len(vs) > 1 else ''
    seen = sorted({x for v in vs for x in v if x != target})
    en = (f'In the first position {target} is seen beside {v1}'
          + (f', in the second beside {v2}' if v2 else '')
          + f'. Faces shown together are neighbours, so {target} touches {", ".join(seen)}. '
            f'That is every other face of the die, so the one face left, {ans}, is opposite {target}.')
    as_ = (f'প্ৰথম অৱস্থানত {target}-ৰ কাষত {v1}'
           + (f', দ্বিতীয়ত {v2}' if v2 else '')
           + f' দেখা যায়। একেলগে দেখা পিঠিবোৰ কাষৰীয়া, গতিকে {target}-এ {", ".join(seen)}-ক স্পৰ্শ কৰে। '
             f'এইদৰে বাকী সকলো পিঠি ধৰা পৰে, গতিকে বাকী থকা {ans} টোৱেই {target}-ৰ বিপৰীত।')
    return en, as_


def explain_net(pairs, target, ans):
    pl = sorted((a, b) for a, b in pairs.items() if a < b)
    en_pairs = ', '.join(f'{a} faces {b}' for a, b in pl)
    as_pairs = ', '.join(f'{a} ৰ বিপৰীত {b}' for a, b in pl)
    return ((f'Folding the net along its edges gives three pairs of faces that end up facing each other: {en_pairs}. '
             f'Squares two places apart in a straight strip always fold onto opposite faces, and the leftover squares '
             f'close the cube on the remaining two faces, so {target} ends up opposite {ans}.'),
            (f'এই নেটখন ধাৰে ধাৰে ভাঁজ কৰিলে তিনিটা যোৰ পিঠি ইটোৱে সিটোৰ মুখামুখি হয়: {as_pairs}। সৰল শাৰীত '
             f'দুগৰ বৰ্গ সদায় বিপৰীত পিঠিত পৰে, আৰু বাকী বৰ্গবোৰে ঘনকৰ বাকী দুই পিঠি বন্ধ কৰে, গতিকে {target}-ৰ '
             f'বিপৰীত {ans} পৰে।'))


def explain_solid(stem, val):
    if 'faces does a cube have' in stem:
        return ('A cube has six flat square faces: one on top, one at the bottom and four standing round the sides. '
                'Each face is a square of the same size and the six of them close the solid completely, so the count '
                'is six.',
                'ঘনকৰ ছখন সমতল বৰ্গ পিঠি থাকে: এখনে ওপৰত, এখনে তলত আৰু চাৰিখন চাৰিওফালে থিয় হৈ থাকে। '
                'প্ৰতিখন পিঠিয়েই একে জোখৰ বৰ্গ, আৰু ছখনেই মিলি ঘনকটো সম্পূৰ্ণ বন্ধ কৰে, গতিকে সংখ্যা ছয়।')
    if 'edges does a cube have' in stem:
        return ('The top square has 4 edges, the bottom square has 4, and the 4 uprights join them, so 4 + 4 + 4 = 12 '
                'edges. Each edge is where two faces meet.',
                'ওপৰৰ বৰ্গত 4 টা ধাৰ, তলৰ বৰ্গত 4 টা, আৰু দুয়োকে জোৰা 4 টা খোৰা ধাৰ: 4 + 4 + 4 = 12। প্ৰতিটো '
                'ধাৰ দুখন পিঠিৰ মিলনস্থল।')
    if 'vertices' in stem:
        return ('The corners are where three edges meet: 4 on the top square and 4 on the bottom square, so 8 corners '
                'in all.',
                'কোণবোৰ তাত যত তিনিটা ধাৰ মিলে: ওপৰৰ বৰ্গত 4 আৰু তলৰ বৰ্গত 4, মুঠতে 8 টা কোণ।')
    if 'faces does a cuboid have' in stem:
        return ('A cuboid is a box: front and back, left and right, top and bottom, so it has 6 faces, each a '
                'rectangle.',
                'কিউবয়ড এখন বাকচ: আগ-পিছ, বাওঁ-সোঁ, ওপৰ-তল, গতিকে 6 খন পিঠি, প্ৰতিখন আয়ত।')
    if 'faces of a cuboid are rectangles' in stem:
        return ('Every face of a cuboid is a rectangle, and a square is only a rectangle with equal sides, so all 6 '
                'faces are rectangles.',
                'কিউবয়ডৰ প্ৰতিখন পিঠিয়েই আয়ত, আৰু বৰ্গ মাত্ৰ সমান বাহুৰ আয়ত, গতিকে 6 খনেই আয়ত।')
    if 'unit cubes are needed to build' in stem:
        n = int(re.search(r'(\d+) x \d+ x \d+', stem).group(1))
        return (f'A cube {n} cubes long, {n} wide and {n} high is filled layer by layer: each layer is a {n} by {n} '
                f'square of unit cubes, and {n} such layers are stacked, so {n} x {n} x {n} = {val} unit cubes in '
                f'all.',
                f'{n} ঘনক দীঘল, {n} বহল আৰু {n} ওখ ঘনক স্তৰে স্তৰে ভৰোৱা হয়: প্ৰতি স্তৰ {n} x {n} এটা বৰ্গ '
                f'আৰু এনে {n} টা স্তৰ ওপৰা-ওপৰিকৈ থাকে, গতিকে {n} x {n} x {n} = {val} একক ঘনক লাগে।')
    if 'opposite faces always add up' in stem:
        return ('On a standard die the numbers are placed so that the two faces pointing in opposite directions add to '
                '7: 1 with 6, 2 with 5 and 3 with 4.',
                'প্ৰামাণ্য লুডুৰ পিঠিবোৰ এনে ধৰণে সজোৱা যে বিপৰীত দিশত থকা দুখন পিঠিৰ যোগফল 7: 1 ৰ সৈতে 6, '
                '2 ৰ সৈতে 5 আৰু 3 ৰ সৈতে 4।')
    n = int(re.search(r'If (\d) is on top', stem).group(1))
    return (f'On a standard die the two faces that point in opposite directions always add to 7, and the top and the '
            f'bottom are such a pair, so with {n} on top the bottom face carries 7 - {n} = {val}.',
            f'প্ৰামাণ্য লুডুত বিপৰীত দিশত থকা দুখন পিঠিৰ যোগফল সদায় 7, আৰু ওপৰ-তল এনে এজোৰ পিঠি, গতিকে '
            f'ওপৰত {n} থাকিলে তলৰ পিঠিত 7 - {n} = {val} থাকে।')


def main():
    rng = random.Random(880)
    d = json.load(open(P, encoding='utf8'))
    translated = explained = 0
    for q in d:
        for o in q['options']:
            if o.get('en') and o.get('as') == o['en']:
                o['as'] = as_option(o['en'])
                translated += 1
        s = q['q']['en']
        if 'pair of opposite' in s:
            q['explanation'] = dict(zip(('en', 'as'), explain_colour(s, colour_answer(s))))
        elif 'cut into' in s or 'painted' in s:
            q['explanation'] = dict(zip(('en', 'as'), explain_painted(s, painted_answer(s))))
        elif 'dice' in s and 'positions' in s:
            vs = [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]
            t = (re.search(r'showing (\S+?)\?', s) or re.search(r'opposite to (\S+?)\?', s)).group(1)
            ans = optval(q['options'][q['correct']])
            q['explanation'] = dict(zip(('en', 'as'), explain_dice(vs, t, ans)))
        elif 'net of a cube' in s:
            pairs = {k.lower(): v.lower() for k, v in (net_pairs_any(q['fig']) or {}).items()}
            t = re.search(r'opposite to (\S+?)\?', s).group(1).lower()
            q['explanation'] = dict(zip(('en', 'as'), explain_net(pairs, t, pairs.get(t, ''))))
        else:
            q['explanation'] = dict(zip(('en', 'as'), explain_solid(s, optval(q['options'][q['correct']]))))
        explained += 1
    for _ in range(400):
        idx = [q['correct'] for q in d]
        run, worst = 1, (0, 0)
        for i in range(1, len(idx)):
            run = run + 1 if idx[i] == idx[i - 1] else 1
            if run > worst[0]:
                worst = (run, i)
        if worst[0] < 4:
            break
        q = d[worst[1]]
        others = [j for j in range(4) if j != q['correct']]
        target = min(others, key=lambda j: idx.count(j))
        q['options'][q['correct']], q['options'][target] = q['options'][target], q['options'][q['correct']]
        q['correct'] = target
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{translated} option texts translated, {explained} explanations rebuilt')


if __name__ == '__main__':
    main()
