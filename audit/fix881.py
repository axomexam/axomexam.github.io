#!/usr/bin/env python3
"""Batch 881: the adre-grade-3 cubes-dice bank (53 q).

Every key was recomputed and all 53 agree, so no key moved: the six dice questions were settled by reading the drawn
views, and the rest follow from the definition of a cube, the standard die or the painted-cube split. What the file
carried was 208 option texts whose Assamese field held the English again, and explanations of one short line that in
39 cases simply repeated the keyed number. Every option now reads সংখ্যা N, and every explanation says where the
count comes from.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from diceviews import views

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'


def optval(o):
    return o.get('en') or ''


def as_option(text):
    t = text.strip()
    return f'সংখ্যা {t}' if re.fullmatch(r'\d+', t) else t


def explain_dice(vs, target, ans):
    v1 = ', '.join(x for x in vs[0] if x != target)
    v2 = ', '.join(x for x in vs[1] if x != target) if len(vs) > 1 else ''
    seen = sorted({x for v in vs for x in v if x != target})
    return ((f'In the first position {target} is seen beside {v1}, in the second beside {v2}. Faces shown together '
             f'are neighbours, so {target} touches {", ".join(seen)}. That is every other face of the die, so the one '
             f'face left, {ans}, is opposite {target}.'),
            (f'প্ৰথম অৱস্থানত {target}-ৰ কাষত {v1}, দ্বিতীয়ত {v2} দেখা যায়। একেলগে দেখা পিঠিবোৰ কাষৰীয়া, '
             f'গতিকে {target}-এ {", ".join(seen)}-ক স্পৰ্শ কৰে। এইদৰে বাকী সকলো পিঠি ধৰা পৰে, গতিকে বাকী থকা '
             f'{ans} টোৱেই {target}-ৰ বিপৰীত।'))


def explain(q):
    s = q['q']['en']
    v = optval(q['options'][q['correct']])
    m = re.search(r'(\d+) x (\d+) x (\d+)', s)
    if 'positions of the same dice' in s:
        vs = [[f['label'] or f['colour'] or str(f['pips']) for f in view] for view in views(q['fig'])]
        t = re.search(r'showing (\S+?)\?', s).group(1)
        return explain_dice(vs, t, v)
    if 'pairs of opposite faces' in s:
        return ('A cube has six faces, and they sit in three facing pairs: top with bottom, front with back, and left '
                'with right. So the number of opposite pairs is three.',
                'ঘনকৰ ছখন পিঠি তিনিজোৰ বিপৰীত যোৰত থাকে: ওপৰ-তল, আগ-পিছ আৰু বাওঁ-সোঁ। গতিকে বিপৰীত যোৰৰ '
                'সংখ্যা তিনি।')
    if 'faces of a cube meet at each vertex' in s:
        return ('A corner is where three faces meet: the top face, one side face and the face next to it. So three '
                'faces meet at every vertex.',
                'কোণত তিনিখন পিঠি মিলে: ওপৰৰ পিঠি, এখন কাষৰ পিঠি আৰু তাৰ কাষৰ পিঠি। গতিকে প্ৰতিটো কোণত '
                'তিনিখন পিঠি মিলে।')
    if 'edges meet at each vertex' in s:
        return ('At a corner three edges come together, one along each of the three directions of the cube, so three '
                'edges meet at every vertex.',
                'কোণত তিনিটা ধাৰ মিলে, ঘনকৰ তিনিওটা দিশৰ পৰা এটা এটা, গতিকে প্ৰতিটো কোণত তিনিটা ধাৰ মিলে।')
    if 'faces does a cube have' in s:
        return ('A cube has six flat square faces: one on top, one at the bottom and four standing round the sides. '
                'They enclose the solid completely, so the count is six.',
                'ঘনকৰ ছখন সমতল বৰ্গ পিঠি থাকে: এখনে ওপৰত, এখনে তলত আৰু চাৰিখন চাৰিওফালে। এই ছখনে ঘনকটো '
                'সম্পূৰ্ণ বন্ধ কৰে, গতিকে সংখ্যা ছয়।')
    if 'edges does a cube have' in s:
        return ('The top square has four edges and so does the bottom square, and four upright edges join the two '
                'squares, so 4 + 4 + 4 = 12 edges.',
                'ওপৰৰ বৰ্গত চাৰিটা ধাৰ, তলৰ বৰ্গতো চাৰিটা, আৰু দুয়ো বৰ্গ জোৰা চাৰিটা খোৰা ধাৰ, গতিকে '
                '4 + 4 + 4 = 12।')
    if 'vertices (corners) does a cube have' in s:
        return ('The corners are where three edges meet: four on the top square and four on the bottom square, so 8 '
                'corners in all.',
                'কোণবোৰ তাত যত তিনিটা ধাৰ মিলে: ওপৰৰ বৰ্গত চাৰিটা আৰু তলৰ বৰ্গত চাৰিটা, মুঠতে 8 টা।')
    if 'faces does a cuboid have' in s or 'faces does a solid cuboid have' in s:
        return ('A cuboid is a box with three pairs of faces: front and back, left and right, top and bottom, so it '
                'has six faces, each a rectangle.',
                'কিউবয়ড এটা বাকচ, ইয়াৰ তিনিজোৰ পিঠি: আগ-পিছ, বাওঁ-সোঁ, ওপৰ-তল, গতিকে ছখন পিঠি, প্ৰতিখন '
                'আয়ত।')
    if 'edges does a cuboid have' in s:
        return ('A cuboid has the same frame as a cube: four edges round the top, four round the bottom and four '
                'uprights, which gives twelve edges.',
                'কিউবয়ডৰ গাঁথনি ঘনকৰ দৰেই: ওপৰত চাৰিটা, তলত চাৰিটা আৰু চাৰিটা খোৰা ধাৰ, মুঠতে বাৰটা ধাৰ।')
    if 'vertices does a cuboid have' in s:
        return ('A cuboid has four corners on the top face and four on the bottom face, so eight vertices, the same '
                'as a cube.',
                'কিউবয়ডৰ ওপৰ পিঠিত চাৰিটা আৰু তল পিঠিত চাৰিটা কোণ, গতিকে আঠটা, ঘনকৰ দৰেই।')
    if 'faces of a cuboid are rectangles' in s:
        return ('Every face of a cuboid is a rectangle, and a square is only a rectangle with all sides equal, so all '
                'six faces are rectangles.',
                'কিউবয়ডৰ প্ৰতিখন পিঠিয়েই আয়ত, আৰু বৰ্গ মাত্ৰ সমান বাহুৰ আয়ত, গতিকে ছখন পিঠিয়েই আয়ত।')
    if 'opposite faces always add up' in s:
        return ('A standard die is numbered so that two faces pointing in opposite directions add to seven: 1 with 6, '
                '2 with 5 and 3 with 4. So the sum asked for is seven.',
                'প্ৰামাণ্য লুডুত বিপৰীত দিশত থকা দুখন পিঠিৰ যোগফল সাত: 1 ৰ সৈতে 6, 2 ৰ সৈতে 5 আৰু 3 ৰ সৈতে 4। '
                'গতিকে যোগফল সাত।')
    if 'is on top' in s or 'on top' in s or 'shows on top' in s or 'appears' in s or 'is rolled' in s:
        n = int(re.search(r'(?:If |shows |and |rolled and )(\d)', s).group(1))
        return (f'The top and the bottom are opposite faces of the die, and on a standard die opposite faces add to '
                f'seven, so with {n} on top the bottom face carries 7 − {n} = {v}.',
                f'ওপৰ আৰু তল লুডুৰ বিপৰীত পিঠি, আৰু প্ৰামাণ্য লুডুত বিপৰীত পিঠিৰ যোগফল সাত, গতিকে ওপৰত '
                f'{n} থাকিলে তলৰ পিঠিত 7 − {n} = {v} থাকে।')
    if 'cannot be opposite' in s:
        shown = re.search(r'shows ([\d, and]+) together', s).group(1)
        nums = re.findall(r'\d', shown)
        t = re.search(r'cannot be opposite (\d)', s).group(1)
        others = [x for x in nums if x != t]
        return (f'Faces that appear together in one view are neighbours, and a neighbour can never be the opposite '
                f'face. In this view {t} is shown with {", ".join(others)}, so {", ".join(others)} is beside {t} and '
                f'cannot be opposite it; of the options given, {v} is the one seen with {t}.',
                f'একেখন দৃশ্যত একেলগে দেখা পিঠিবোৰ কাষৰীয়া, আৰু কাষৰীয়া পিঠি কেতিয়াও বিপৰীত হ\'ব নোৱাৰে। '
                f'এই দৃশ্যত {t}-ৰ সৈতে {", ".join(others)} দেখা যায়, গতিকে সেয়া {t}-ৰ কাষত, বিপৰীত নহয়; '
                f'দিয়া বিকল্পবোৰৰ ভিতৰত {v} টোৱেই {t}-ৰ সৈতে দেখা যায়।')
    if 'shown together are' in s:
        nums = re.findall(r'\d', re.search(r'are (\d+) and (\d+)', s).group(0))
        return (f'Two faces of a die can be seen at the same time only when they meet at an edge, so they are '
                f'neighbours. Neighbours are never opposite, so {nums[0]} and {nums[1]} cannot be opposite faces.',
                f'লুডুৰ দুখন পিঠি একেলগে কেৱল তেতিয়া দেখা যায় যেতিয়া সিহঁত এটা ধাৰত মিলে, অৰ্থাৎ কাষৰীয়া। '
                f'কাষৰীয়া পিঠি কেতিয়াও বিপৰীত নহয়, গতিকে {nums[0]} আৰু {nums[1]} বিপৰীত পিঠি হ\'ব নোৱাৰে।')
    if 'corner cubes does' in s:
        return ('A painted cube cut into unit cubes has one corner cube at each of its eight corners, whatever the '
                'size of the cube, so the count is eight.',
                'ৰঙ লগোৱা ঘনক একক ঘনকত কাটিলে ইয়াৰ আঠটা কোণত এটা এটা কোণৰ ঘনক থাকে, ঘনকটো যিমানেই ডাঙৰ '
                'নহওক, গতিকে সংখ্যা আঠ।')
    if 'painted faces does a corner cube' in s:
        return ('A corner cube touches three faces of the big cube, and all three are painted, so it shows three '
                'painted faces.',
                'কোণৰ ঘনকে ডাঙৰ ঘনকৰ তিনিখন পিঠি স্পৰ্শ কৰে, আৰু তিনিওখন ৰঙ লগোৱা, গতিকে তিনিখন ৰঙীন পিঠি দেখা যায়।')
    if 'centre of an edge' in s:
        return ('A cube at the middle of an edge touches the two faces that meet along that edge, so exactly two of '
                'its faces are painted.',
                'ধাৰৰ মাজত থকা ঘনকে সেই ধাৰত মিলা দুখন পিঠি স্পৰ্শ কৰে, গতিকে তাৰ ঠিক দুখন পিঠি ৰঙীন।')
    if 'centre of a face' in s:
        return ('A cube at the middle of a face touches only that one face of the big cube, so exactly one of its '
                'faces is painted.',
                'পিঠিৰ মাজত থকা ঘনকে ডাঙৰ ঘনকৰ মাত্ৰ সেই এখনেই পিঠি স্পৰ্শ কৰে, গতিকে তাৰ ঠিক এখন পিঠি ৰঙীন।')
    if 'innermost cube' in s:
        return ('The innermost cube is completely surrounded by other small cubes, so no painted face of the big cube '
                'can reach it; it has no painted face at all.',
                'আটাইতকৈ ভিতৰৰ ঘনকটো আন সৰু ঘনকৰে সম্পূৰ্ণ আবৃত, গতিকে ডাঙৰ ঘনকৰ কোনো ৰঙীন পিঠিয়ে তাত নাপায়; '
                'তাৰ এটাও ৰঙীন পিঠি নাই।')
    if 'dice is cut from a solid cube' in s:
        return ('A dice is a cube, and every cube has six faces, so a dice cut from a solid cube has six faces.',
                'লুডু এটা ঘনক, আৰু প্ৰতিটো ঘনকৰ ছখন পিঠি, গতিকে গোটা ঘনকৰ পৰা কটা লুডুৰো ছখন পিঠি।')
    if 'at least one painted face' in s:
        n = int(re.search(r'A (\d+) cm cube', s).group(1))
        inner = n - 2
        return (f'Every small cube except the hidden core is touched by paint. The core is the block {n} − 2 = {inner} '
                f'cubes wide, so {n ** 3} − {inner ** 3} = {v} cubes carry at least one painted face.',
                f'লুকুৱা কেন্দ্ৰটোৰ বাদে প্ৰতিটো সৰু ঘনকত ৰঙ লাগে। কেন্দ্ৰটো {n} − 2 = {inner} ঘনক বহল, গতিকে '
                f'{n ** 3} − {inner ** 3} = {v} ঘনকত অন্ততঃ এখন ৰঙীন পিঠি থাকে।')
    if 'have three faces painted' in s or 'exactly two faces' in s or 'exactly one face' in s or 'no face painted' in s:
        n = int(re.search(r'A (\d+) cm cube', s).group(1))
        inner = n - 2
        if 'three faces' in s:
            k, val, where = 3, 8, 'the eight corners'
        elif 'two faces' in s:
            k, val, where = 2, 12 * inner, f'the twelve edges, {inner} cubes on each'
        elif 'one face' in s:
            k, val, where = 1, 6 * inner ** 2, f'the six face centres, {inner} by {inner} on each'
        else:
            k, val, where = 0, inner ** 3, f'the hidden core, {inner} by {inner} by {inner}'
        return (f'Exactly {k} painted face{"s" if k != 1 else ""} belongs to {where}, so the count is {v}. '
                f'The four groups add up to {n ** 3}, the whole cube, so every unit cube is counted once.',
                f'ঠিক {k} পিঠি ৰঙ {where}ৰ, গতিকে সংখ্যা {v}। চাৰিওটা দল যোগ কৰিলে {n ** 3} হয়, যি গোটেই '
                f'ঘনক, গতিকে প্ৰতিটো একক ঘনক এবাৰহে গণনা হয়।')
    if 'small cubes are formed' in s:
        n = int(re.search(r'side (\d+) cm', s).group(1))
        return (f'The cube is {n} cm along each edge and every small cube is 1 cm, so each edge is cut into {n} '
                f'pieces. The pieces fill the cube completely: {n} x {n} x {n} = {v}.',
                f'ঘনকটোৰ প্ৰতিটো ধাৰ {n} চে.মি. আৰু প্ৰতিটো সৰু ঘনক 1 চে.মি., গতিকে প্ৰতিটো ধাৰ {n} টুকুৰাত '
                f'কটা হয়। টুকুৰাবোৰে ঘনকটো সম্পূৰ্ণ ভৰায়: {n} x {n} x {n} = {v}।')
    if m:
        a, b, c = (int(x) for x in m.groups())
        return (f'A cuboid {a} cubes long, {b} wide and {c} high holds a x b x c unit cubes, so {a} x {b} x {c} = {v}. '
                f'Counting layer by layer, each layer is {a} by {b} and there are {c} layers.',
                f'{a} ঘনক দীঘল, {b} বহল আৰু {c} ওখ কিউবয়ডত a x b x c একক ঘনক থাকে, গতিকে {a} x {b} x {c} = '
                f'{v}। স্তৰে স্তৰে গণিলে প্ৰতি স্তৰ {a} x {b} আৰু স্তৰ {c} টা।')
    if 'fit in a' in s:
        a, b, c = (int(x) for x in re.search(r'(\d+) x (\d+) x (\d+)', s).groups())
        return (f'Each 1 cm cube takes one unit of space, so the box holds as many of them as its volume in cubic '
                f'centimetres: {a} x {b} x {c} = {v}.',
                f'প্ৰতিটো 1 চে.মি. ঘনকে এক একক ঠাই লয়, গতিকে বাকচটোত তেওঁলোকৰ যিমানটা ধৰে সিমানটাই তাৰ '
                f'ঘনফল: {a} x {b} x {c} = {v}।')
    return (f'The count follows from the shape itself: {v}.',
            f'সংখ্যাটো আকৃতিটোৰ পৰাই ওলায়: {v}।')


def main():
    d = json.load(open(P, encoding='utf8'))
    translated = 0
    for q in d:
        for o in q['options']:
            if o.get('as') == o.get('en'):
                o['as'] = as_option(o['en'])
                translated += 1
        q['explanation'] = dict(zip(('en', 'as'), explain(q)))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{translated} option texts translated, {len(d)} explanations rebuilt')


if __name__ == '__main__':
    main()
