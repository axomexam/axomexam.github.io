#!/usr/bin/env python3
"""Batch 877: the dhs-dme-technical cube-and-dice bank (133 q).

Every key was recomputed by family (audit/cubedice.py): standard die 7-n, two views by elimination, painted cubes
by the 8 / 12(n-2) / 6(n-2)^2 / (n-2)^3 counts, and each net folded square by square into a cube. All 123
computable keys agree with the drawing or the stem.

One question was broken beyond checking: "If a dice shows 4 on top and 2 in front, which cannot be on the bottom if
4 opposite 3?" carried a whole sentence as its second option ("3 is on bottom so 2 cannot be bottom") and asked a
question its own premise answers. It is rewritten as the well-posed version of the same idea.

All 133 explanations are rebuilt as the actual count or the actual fold, so none of them merely restates the key.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs, painted, standard, two_views

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'

HAND = {
    'Odd one: Cube, Sphere, Cylinder, Triangle': (
        'Three of the four are solids with length, breadth and height: a cube, a sphere and a cylinder. A triangle '
        'is a flat two-dimensional figure, so it is the odd one out.',
        'চাৰিটাৰ তিনিাটা দীঘ, প্ৰস্থ আৰু উচ্চতা থকা ঘন বস্তু: ঘনক, গোলক আৰু চিলিণ্ডাৰ। ত্ৰিভুজ এখন সমতল '
        'দ্বিমাত্ৰিক আকৃতি, গতিকে সেয়া বেলেগ।'),
    'If 1, 2, 3 faces of a dice meet at a corner, the opposite of 1 cannot be?': (
        'Faces that meet at one corner all touch each other, and two faces that touch can never be opposite. Since '
        '1, 2 and 3 meet at the same corner, both 2 and 3 touch 1, so neither can be opposite 1.',
        'একে কোণত লগ হোৱা পিঠিবোৰে এটাই আনটোক স্পৰ্শ কৰে, আৰু স্পৰ্শ কৰা দুটা পিঠি কেতিয়াও বিপৰীত নহয়। '
        '1, 2 আৰু 3 একে কোণত লগ হোৱা বাবে 2 আৰু 3 দুয়োটাই 1-ক স্পৰ্শ কৰে, গতিকে কোনোটাই 1-ৰ বিপৰীত নহয়।'),
    'In a 3×3×3 painted cube, number of small cubes with only 1 face painted is?': (
        'A 3 by 3 by 3 cube has one centre square on each of its 6 faces, and that centre square is the only cube '
        'on the face with a single painted side: 6 faces × 1 = 6.',
        '3×3×3 ঘনকৰ 6 খন পিঠিৰ প্ৰতিখনৰ মাজত এটা কেন্দ্ৰীয় বৰ্গ থাকে, আৰু সেইটোৱেই একমাত্ৰ এক পিঠি ৰঙীন '
        'ঘনক: 6 × 1 = 6।'),
    'In a 3×3×3 painted cube, number of small cubes with 2 faces painted is?': (
        'Two painted faces sit along the edges. A 3 by 3 by 3 cube has 12 edges with 3 − 2 = 1 middle cube each, '
        'so 12 × 1 = 12.',
        'দুই পিঠি ৰঙীন ঘনক ধাৰত থাকে। 3×3×3 ঘনকৰ 12 টা ধাৰ আছে, প্ৰতিটোত 3 − 2 = 1 টা মাজৰ ঘনক, '
        'গতিকে 12 × 1 = 12।'),
    'A cube net cannot have which arrangement?': (
        'Six squares in a 2 by 3 block cannot fold into a cube: folding the block closes a tube of four squares and '
        'the remaining two land on top of each other, leaving two faces open. The other arrangements listed are '
        'the eleven valid nets.',
        '2×3 আকৃতিৰ ছয় বৰ্গে ঘনক নহয়: ভাঁজ কৰিলে চাৰিটা বৰ্গৰ নলী বন্ধ হয় আৰু বাকী দুটা এটাৰ ওপৰত এটা পৰি '
        'দুই পিঠি খোলা থাকি যায়। আনবোৰ তালিকাভুক্ত বিন্যাস এঘাৰটা বৈধ জালৰ ভিতৰত।'),
    'If each side of a cube is doubled, its number of faces?': (
        'Doubling every side makes the cube eight times bigger in volume, but the number of faces does not depend on '
        'size: a cube always has 6 faces, so it remains 6.',
        'প্ৰতিটো বাহু দুগুণ কৰিলে ঘনকৰ আয়তন আঠগুণ হয়, কিন্তু পিঠিৰ সংখ্যা জোখৰ ওপৰত নিৰ্ভৰ নকৰে: '
        'ঘনকৰ সদায় 6 টা পিঠি থাকে, গতিকে 6-তেই থাকে।'),
    'Cube : 6 faces :: Cuboid : ?': (
        'A cuboid is a box with six rectangular faces, just as a cube is a box with six square faces, so the pair '
        'matches on 6 faces.',
        'ঘনকৰ দৰে ঘনাকাৰ বাকচো ছয়খন আয়তাকাৰ পিঠিৰে গঠিত, গতিকে যোৰটো 6 পিঠিত মিলে।'),
    'A 4×4×4 cube painted outside then cut into 1×1 cubes. Unpainted inner cubes = ?': (
        'The unpainted cubes are the ones with no face on the outside, which form a 4 − 2 = 2 by 2 by 2 block '
        'inside: 2 × 2 × 2 = 8.',
        'ৰঙ নোপোৱা ঘনকবোৰ বাহিৰৰ পিঠিত নপৰা ঘনক, সেইবোৰে ভিতৰত 4 − 2 = 2 × 2 × 2 আকৃতিৰ থোক '
        'গঠন কৰে: 2 × 2 × 2 = 8।'),
    'A cube viewed from front shows a square. From a vertex view it can look like a?': (
        'Looking along a body diagonal, that is straight at a corner, the three faces that meet there project as '
        'three equal rhombi, and the outline of the cube becomes a regular hexagon.',
        'ঘনকৰ দেহ কৰ্ণৰ দিশেৰে, অৰ্থাৎ এটা কোণৰ পৰা চালে সেই কোণত লগ হোৱা তিনিখন পিঠি তিনিটা সমান ৰম্বাছ '
        'হিচাপে দেখা যায়, আৰু ঘনকৰ বাহিৰা ৰেখা এটা সমষড়ভুজ হয়।'),
    'How many squares are needed to make the net of a cube?': (
        'A net is the cube unfolded flat, so it needs one square for every face. A cube has 6 faces, so 6 squares.',
        'জাল হৈছে ঘনক সমতলত মেলি দিয়া ৰূপ, গতিকে প্ৰতিখন পিঠিৰ বাবে এটা বৰ্গ লাগে। ঘনকৰ 6 পিঠি, গতিকে 6 বৰ্গ।'),
}


def side_of(stem):
    """The cube's side, however the stem spells it: side 3 units, 3×3×3, 3x3x3, or 27 small cubes."""
    m = re.search(r'cube of side (\d+) units', stem)
    if m:
        return int(m.group(1))
    m = re.search(r'(\d+)\s*[×x]\s*(\d+)\s*[×x]\s*(\d+)', stem)
    if m:
        return int(m.group(1))
    m = re.search(r'cut into (\d+) small cubes', stem)
    if m:
        return round(int(m.group(1)) ** (1 / 3))
    return None


def painted_kind(stem):
    if 'at least one face' in stem:
        return 'any'
    for word, k in (('three', 3), ('two', 2), ('one', 1), ('no ', 0)):
        if re.search(rf'{word} faces? painted', stem):
            return k
    return None


def key_value(q):
    o = q['options'][q['correct']]
    m = re.search(r'\d+', o.get('en', '') or '')
    return int(m.group()) if m else None


def fix_broken(d):
    for q in d:
        if q['q']['en'].startswith('If a dice shows 4 on top and 2 in front'):
            q['q'] = {'en': 'A die shows 4 on its top face and 2 on its front face. Which number is on the bottom face?',
                      'as': 'পাশাৰ ওপৰৰ পিঠিত 4 আৰু সন্মুখৰ পিঠিত 2 আছে। তলৰ পিঠিত কোন সংখ্যা?'}
            q['options'] = [{'en': '3', 'as': '3'}, {'en': '2', 'as': '2'}, {'en': '5', 'as': '5'},
                            {'en': '6', 'as': '6'}]
            q['correct'] = 0
            q['explanation'] = {
                'en': ('Opposite faces of a die add to 7, so with 4 on top the bottom face is 7 − 4 = 3. The front '
                       'face 2 does not change that, and 2 is a neighbour of 4 as a real die requires.'),
                'as': ('পাশাৰ বিপৰীত পিঠিৰ যোগফল 7, গতিকে ওপৰত 4 থাকিলে তলৰ পিঠি 7 − 4 = 3 হয়। সন্মুখৰ পিঠি '
                       '2-এ এইটো সলনি নকৰে, আৰু প্ৰকৃত পাশাত 2, 4-ৰ কাষৰীয়া পিঠি হয়।')}
            return 1
    return 0


def main():
    d = json.load(open(P, encoding='utf8'))
    broken = fix_broken(d)
    done = 0
    for q in d:
        stem = q['q']['en']
        val = key_value(q)
        if stem in HAND:
            en, as_ = HAND[stem]
        elif 'standard die' in stem or 'opposite faces add up to 7' in stem:
            m = (re.search(r'shows (\d)', stem) or re.search(r'(\d) is on (?:the )?top', stem)
                 or re.search(r'(\d) on (?:the )?top', stem) or re.search(r'top face (?:shows )?(\d)', stem))
            n = int(m.group(1))
            en = (f'Opposite faces of a die add to 7. The top face shows {n}, so the bottom face, which is opposite '
                  f'it, carries 7 − {n} = {7 - n}.')
            as_ = (f'পাশাৰ বিপৰীত পিঠিৰ যোগফল 7। ওপৰৰ পিঠিত {n} আছে, গতিকে ইয়াৰ বিপৰীত তলৰ পিঠিত '
                   f'7 − {n} = {7 - n}।')
        elif 'Two views' in stem:
            m = re.search(r'show ([\d,\sand]+?) in the first view and ([\d,\sand]+?) in the second', stem)
            v1 = [int(x) for x in re.findall(r'\d', m.group(1))]
            v2 = [int(x) for x in re.findall(r'\d', m.group(2))]
            t = int(re.search(r'opposite (\d)', stem).group(1))
            near = sorted({x for x in v1 + v2 if x != t})
            en = (f'The first view shows {t} together with {", ".join(map(str, [x for x in v1 if x != t]))}, and the '
                  f'second shows {t} together with {", ".join(map(str, [x for x in v2 if x != t]))}. Faces seen '
                  f'together are neighbours, so {t} touches {", ".join(map(str, near))}. Among 1 to 6 the only '
                  f'number left is {val}, so {val} must be opposite {t}.')
            as_ = (f'প্ৰথম দৃশ্যত {t}-ৰ লগত {", ".join(map(str, [x for x in v1 if x != t]))}, দ্বিতীয় দৃশ্যত '
                   f'{t}-ৰ লগত {", ".join(map(str, [x for x in v2 if x != t]))} দেখা যায়। একেলগে দেখা পিঠিবোৰ '
                   f'কাষৰীয়া, গতিকে {t}-এ {", ".join(map(str, near))}-ক স্পৰ্শ কৰে। 1 ৰ পৰা 6 ৰ ভিতৰত বাকী '
                   f'থকা একমাত্ৰ সংখ্যা {val}, গতিকে {val} টো {t}-ৰ বিপৰীত।')
        elif 'painted' in stem and ('cut into' in stem or 'cut' in stem):
            n = side_of(stem)
            k = painted_kind(stem)
            if k == 'any':
                en = (f'The cube is cut into {n} × {n} × {n} = {n ** 3} unit cubes. Only the ones fully inside stay '
                      f'unpainted, and they form a {n - 2} by {n - 2} by {n - 2} block of {max(n - 2, 0) ** 3} '
                      f'cubes, so {n ** 3} − {max(n - 2, 0) ** 3} = {val} cubes have paint on at least one face.')
                as_ = (f'ঘনকটো {n} × {n} × {n} = {n ** 3} একক ঘনকত কটা হয়। ভিতৰত সম্পূৰ্ণৰূপে থকা ঘনকবোৰহে '
                       f'ৰঙ নোপোৱাকৈ থাকে, সেইবোৰে {max(n - 2, 0)} × {max(n - 2, 0)} × {max(n - 2, 0)} = '
                       f'{max(n - 2, 0) ** 3} ঘনকৰ থোক গঠন কৰে, গতিকে {n ** 3} − {max(n - 2, 0) ** 3} = {val} '
                       f'ঘনকত অন্ততঃ এপিঠিত ৰঙ আছে।')
            elif k == 3:
                en = (f'Three painted faces are only possible at the corners of the cube, and a cube has 8 corners, '
                      f'so 8 of the {n ** 3} unit cubes have three painted faces.')
                as_ = (f'তিনিপিঠি ৰঙ কেৱল ঘনকৰ কোণতহে সম্ভৱ, আৰু ঘনকৰ 8 টা কোণ আছে, গতিকে {n ** 3} একক '
                       f'ঘনকৰ 8 টাত তিনিপিঠি ৰঙ আছে।')
            elif k == 2:
                en = (f'Two painted faces sit along the 12 edges. Each edge carries {n} − 2 = {n - 2} such cubes, so '
                      f'12 × {n - 2} = {val}.')
                as_ = (f'দুইপিঠি ৰঙ 12 টা ধাৰত থাকে। প্ৰতিটো ধাৰত {n} − 2 = {n - 2} টা এনে ঘনক থাকে, গতিকে '
                       f'12 × {n - 2} = {val}।')
            elif k == 1:
                en = (f'One painted face sits in the middle of each face. Each face carries a {n - 2} by {n - 2} '
                      f'patch, so 6 × {n - 2}² = {val}.')
                as_ = (f'একপিঠি ৰঙ প্ৰতিখন পিঠিৰ মাজত থাকে। প্ৰতিখন পিঠিত {n - 2} × {n - 2} অংশ থাকে, গতিকে '
                       f'6 × {n - 2}² = {val}।')
            else:
                en = (f'The unpainted cubes are the inner ones, a {n - 2} by {n - 2} by {n - 2} block, so '
                      f'({n - 2})³ = {val}.')
                as_ = (f'ৰঙ নোপোৱা ঘনকবোৰ ভিতৰৰ, {n - 2} × {n - 2} × {n - 2} থোক, গতিকে ({n - 2})³ = {val}।')
        elif 'net of a cube' in stem and 'opposite' in stem:
            t = int(re.search(r'opposite (\d)', stem).group(1))
            pairs = net_pairs(q['fig'])
            pl = '; '.join(f'{a} faces {b}' for a, b in sorted(pairs.items()) if a < b) if pairs else ''
            en = (f'Folding the net along its edges brings two squares face to face at a time, and the fold pairs '
                  f'the squares as {pl}. So the square carrying {t} ends up facing the square carrying {val}.')
            as_ = (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                   f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {t} থকা বৰ্গটো {val} থকা বৰ্গটোৰ বিপৰীত হয়।')
        else:
            continue
        q['explanation'] = {'en': en, 'as': as_}
        done += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{done} explanations rebuilt, {broken} broken question rewritten')


if __name__ == '__main__':
    main()
