#!/usr/bin/env python3
"""Build one explanation per visual-memory row from the figure data of that row."""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import verify_vm as V

qs = V.qs
OUT = {}

SHAPE = {3: 'triangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon', 10: 'decagon', 12: 'dodecagon'}
SHAPE_AS = {'triangle': 'ত্ৰিভুজ', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ', 'octagon': 'অষ্টভুজ',
            'decagon': 'দশভুজ', 'dodecagon': 'দ্বাদশভুজ', 'square': 'বৰ্গ', 'rectangle': 'আয়ত',
            'rhombus': 'ৰম্বছ', 'isosceles trapezium': 'সমদ্বিবাহু ট্ৰেপিজিয়াম',
            'scalene quadrilateral': 'অসমান বাহুৰ চতুৰ্ভুজ'}
HAS_LINES = {0: 'a parallelogram or a scalene triangle', 1: 'an isosceles trapezium', 2: 'a rectangle or a rhombus',
             3: 'an equilateral triangle', 4: 'a square', 5: 'a regular pentagon', 6: 'a regular hexagon',
             7: 'a regular heptagon', 8: 'a regular octagon', 9: 'a regular nonagon', 10: 'a regular decagon',
             12: 'a regular dodecagon'}


def quad_kind(pts):
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    dirs = []
    cands = [(x - cx, y - cy) for x, y in pts]
    cands += [((pts[i][0] + pts[(i + 1) % n][0]) / 2 - cx, (pts[i][1] + pts[(i + 1) % n][1]) / 2 - cy)
              for i in range(n)]
    for dx, dy in cands:
        L = math.hypot(dx, dy)
        if L <= 1e-9:
            continue
        a = math.atan2(dy / L, dx / L) % math.pi
        if not any(abs(a - b) < 0.05 or abs(abs(a - b) - math.pi) < 0.05 for b in dirs):
            dirs.append(a)
    through = 0
    for a in dirs:
        ux, uy = math.cos(a), math.sin(a)
        ref = []
        for x, y in pts:
            vx, vy = x - cx, y - cy
            t = vx * ux + vy * uy
            px, py = cx + t * ux, cy + t * uy
            ref.append((2 * px - x, 2 * py - y))
        if V.cyc_match(pts, ref) and any(math.hypot(x - rx, y - ry) < 0.2 for x, y in pts for rx, ry in ref):
            through += 1
    return 'rhombus' if through else 'rectangle'


def shape_name(pts, ax):
    n = len(pts)
    if n == 4:
        if ax == 4:
            return 'square'
        if ax == 2:
            return quad_kind(pts)
        if ax == 1:
            return 'isosceles trapezium'
        return 'scalene quadrilateral'
    return SHAPE.get(n, f'{n}-sided figure')


TEXT = {
    0: ('equilateral triangle', 3, 'lines',
        'It is a regular 3-gon, so each vertex carries one axis, running through it and the midpoint of the opposite side.',
        'ই নিয়মিত 3-ভুজ, গতিকে প্ৰতিটো শীৰ্ষবিন্দুৰ বাবে এটা অক্ষ, যিটো শীৰ্ষবিন্দু আৰু বিপৰীত বাহুৰ মধ্যবিন্দুৰ মাজেৰে যায়।'),
    1: ('square', 4, 'lines',
        'It is a regular 4-gon, so the two diagonals and the two lines through midpoints of opposite sides all work.',
        'ই নিয়মিত 4-ভুজ, গতিকে দুয়োটা কৰ্ণ আৰু বিপৰীত বাহুৰ মধ্যবিন্দুৰ মাজেৰে যোৱা দুয়োটা ৰেখাই অক্ষ।'),
    2: ('regular pentagon', 5, 'lines',
        'It is a regular 5-gon, so every vertex gets one axis, through it and the midpoint of the opposite side.',
        'ই নিয়মিত 5-ভুজ, গতিকে প্ৰতিটো শীৰ্ষবিন্দুৰ বাবে এটা অক্ষ, যিটো বিপৰীত বাহুৰ মধ্যবিন্দুৰ মাজেৰে যায়।'),
    3: ('regular hexagon', 6, 'lines',
        'It is a regular 6-gon, so three axes join opposite vertices and three join midpoints of opposite sides.',
        'ই নিয়মিত 6-ভুজ, গতিকে তিনিটা অক্ষে বিপৰীত শীৰ্ষবিন্দু আৰু তিনিটাই বিপৰীত বাহুৰ মধ্যবিন্দু যোৰায়।'),
    4: ('rectangle', 2, 'lines',
        'The diagonals are not axes because the sides are unequal, so only the two lines through midpoints of opposite sides work.',
        'বাহু সমান নোহোৱা বাবে কৰ্ণ অক্ষ নহয়; কেৱল বিপৰীত বাহুৰ মধ্যবিন্দুৰ মাজেৰে যোৱা দুয়োটা ৰেখাহে অক্ষ।'),
    5: ('rhombus', 2, 'lines',
        'The two diagonals of a rhombus bisect its angles, so each is an axis, while the lines through side midpoints are not.',
        'ৰম্বছৰ দুয়োটা কৰ্ণে কোণ দুভাগ কৰে, গতিকে প্ৰতিটোৱেই অক্ষ; বাহুৰ মধ্যবিন্দুৰ ৰেখা অক্ষ নহয়।'),
    6: ('isosceles trapezium', 1, 'lines',
        'The one axis joins the midpoints of the two parallel sides, and the sloping sides reflect into each other across it.',
        'একমাত্ৰ অক্ষই দুয়োটা সমান্তৰাল বাহুৰ মধ্যবিন্দু যোৰায়, আৰু ঢাল বাহু দুটা ইয়াৰ সাপেক্ষে এটাই আনটোত পৰে।'),
    7: ('parallelogram', 0, 'lines',
        'No reflection maps a slanted parallelogram onto itself: the diagonals are not axes and the midlines are not either.',
        'কোনো প্ৰতিফলনে ঢাল থকা সমান্তৰাল চতুৰ্ভুজক নিজৰ ওপৰত নপেলায়; কৰ্ণ আৰু মধ্যৰেখা দুয়োটা অক্ষ নহয়।'),
    8: ('regular octagon', 8, 'lines',
        'It is a regular 8-gon, so four axes join opposite vertices and four join midpoints of opposite sides.',
        'ই নিয়মিত 8-ভুজ, গতিকে চাৰিটা অক্ষে বিপৰীত শীৰ্ষবিন্দু আৰু চাৰিটাই বিপৰীত বাহুৰ মধ্যবিন্দু যোৰায়।'),
    9: ('regular heptagon', 7, 'lines',
        'It is a regular 7-gon, so it has one axis per vertex, seven in all.',
        'ই নিয়মিত 7-ভুজ, গতিকে প্ৰতিটো শীৰ্ষবিন্দুৰ বাবে এটা অক্ষ, মুঠ সাতটা।'),
    10: ('regular nonagon', 9, 'lines',
        'It is a regular 9-gon, so each of the nine vertices carries one axis.',
        'ই নিয়মিত 9-ভুজ, গতিকে নটা শীৰ্ষবিন্দুৰ প্ৰতিটোৰে এটা অক্ষ যায়।'),
    11: ('regular decagon', 10, 'lines',
        'It is a regular 10-gon, so five axes join opposite vertices and five join midpoints of opposite sides.',
        'ই নিয়মিত 10-ভুজ, গতিকে পাঁচটা অক্ষে বিপৰীত শীৰ্ষবিন্দু আৰু পাঁচটাই বিপৰীত বাহুৰ মধ্যবিন্দু যোৰায়।'),
    12: ('regular dodecagon', 12, 'lines',
        'It is a regular 12-gon, so six axes join opposite vertices and six join midpoints of opposite sides.',
        'ই নিয়মিত 12-ভুজ, গতিকে ছয়টা অক্ষে বিপৰীত শীৰ্ষবিন্দু আৰু ছয়টাই বিপৰীত বাহুৰ মধ্যবিন্দু যোৰায়।'),
    13: ('square', 4, 'order',
        'A quarter turn of 90 degrees brings a square onto itself and no smaller turn does, so the order is 4.',
        '90 ডিগ্ৰীৰ চতুৰ্থাংশ ঘূৰ্ণনে বৰ্গক নিজৰ ওপৰত পেলায়, তাৰ তলৰ কোনো ঘূৰ্ণনে নপেলায়, গতিকে ক্ৰম 4।'),
    14: ('equilateral triangle', 3, 'order',
        'A third of a turn, 120 degrees, brings it onto itself, so the order is 3.',
        'এটা তৃতীয়াংশ ঘূৰ্ণন, 120 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 3।'),
    15: ('regular pentagon', 5, 'order',
        'A fifth of a turn, 72 degrees, brings it onto itself, so the order is 5.',
        'এটা পঞ্চমাংশ ঘূৰ্ণন, 72 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 5।'),
    16: ('regular hexagon', 6, 'order',
        'A sixth of a turn, 60 degrees, brings it onto itself, so the order is 6.',
        'এটা ষষ্ঠাংশ ঘূৰ্ণন, 60 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 6।'),
    17: ('rectangle', 2, 'order',
        'Only a half turn of 180 degrees brings a non-square rectangle onto itself, so the order is 2.',
        'কেৱল 180 ডিগ্ৰীৰ আধা ঘূৰ্ণনেহে বৰ্গ নোহোৱা আয়তক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 2।'),
    18: ('regular octagon', 8, 'order',
        'An eighth of a turn, 45 degrees, brings it onto itself, so the order is 8.',
        'এটা অষ্টমাংশ ঘূৰ্ণন, 45 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 8।'),
    19: ('regular heptagon', 7, 'order',
        'A seventh of a turn brings it onto itself, so the order is 7.',
        'এটা সপ্তমাংশ ঘূৰ্ণনে ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 7।'),
    20: ('regular decagon', 10, 'order',
        'A tenth of a turn, 36 degrees, brings it onto itself, so the order is 10.',
        'এটা দশমাংশ ঘূৰ্ণন, 36 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 10।'),
    21: ('rhombus', 2, 'order',
        'Only a half turn brings a rhombus onto itself, so the order is 2.',
        'কেৱল আধা ঘূৰ্ণনে ৰম্বছক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 2।'),
    70: ('regular nonagon', 9, 'order',
        'A ninth of a turn, 40 degrees, brings it onto itself, so the order is 9.',
        'এটা নৱমাংশ ঘূৰ্ণন, 40 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 9।'),
    71: ('regular dodecagon', 12, 'order',
        'A twelfth of a turn, 30 degrees, brings it onto itself, so the order is 12.',
        'এটা দ্বাদশাংশ ঘূৰ্ণন, 30 ডিগ্ৰী, ইয়াক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 12।'),
    72: ('parallelogram', 2, 'order',
        'Only the half turn brings a parallelogram onto itself, so the order is 2.',
        'কেৱল আধা ঘূৰ্ণনে সমান্তৰাল চতুৰ্ভুজক নিজৰ ওপৰত পেলায়, গতিকে ক্ৰম 2।'),
}

FIXED = {
    81: ('The two crossed lines and the circle are drawn apart with no line joining them, so one stroke cannot cover both pieces; a circle, a triangle and a square are each one unbroken closed line that a single stroke can follow back to its start. A stroke can only cross a gap by lifting the pencil, which the question forbids.',
         'দুই কটা কটাৰ ৰেখা আৰু বৃত্তটো পৃথকে আঁকা, মাজত কোনো ৰেখা নাই, গতিকে এটা আঁচেৰে দুয়ো টুকুৰা ঢাকিব নোৱাৰি; বৃত্ত, ত্ৰিভুজ আৰু বৰ্গ প্ৰতিটোৱেই এডাল অখণ্ড বন্ধ ৰেখা, যাক এটা আঁচেৰে আৰম্ভণিলৈ ঘূৰাই টনা যায়। টুকুৰাৰ মাজৰ ফাঁক পাৰ হ\'বলৈ পেঞ্চিল দাঙিব লাগিব, যিটো প্ৰশ্নই নিষেধ কৰিছে।'),
    82: ('A half turn maps H onto itself because its two uprights and the crossbar sit symmetrically about the centre, so the top and the bottom of the letter trade places exactly; F, L and P all have a part on one side only and fall over under a half turn. A quarter turn would not do it either, so the answer is the one letter built on a centre of symmetry.',
         'আধা ঘূৰণত H নিজৰ ওপৰত পৰে, কাৰণ ইয়াৰ দুয়োটা থিয় ৰেখা আৰু মাজৰ ৰেখা কেন্দ্ৰৰ দুয়োকাষে সমান, গতিকে আখৰটোৰ ওপৰ আৰু তল ঠাই সলনি কৰেও একেই থাকে; F, L আৰু P ৰ এফালে অকলশৰীয়া অংশ থাকে। চতুৰ্থাংশ ঘূৰ্ণনেও কাম নিদিয়ে, গতিকে কেন্দ্ৰীয় সন্মতি থকা আখৰটোৱেই উত্তৰ।'),
    83: ('O is the only one of F, L, P and O that reflects onto itself across both a horizontal and a vertical line through its centre; the other three letters have no such pairing of strokes, because each of them carries a stem on one side and arms on the other. So O is the one figure that stays the same when the page is turned over about either axis.',
         'F, L, P আৰু O ৰ ভিতৰত O এয়েই কেন্দ্ৰৰ মাজেৰে যোৱা অনুভূমিক আৰু উলম্ব দুয়োটা ৰেখাৰ সাপেক্ষে নিজৰ ওপৰত পৰে; বাকী তিনিটা আখৰত এনে যোৰা নাই, কাৰণ প্ৰতিটোৰে এফালে ডাঁড়ি আৰু আনফালে হাত থাকে। গতিকে যিকোনো অক্ষৰ সাপেক্ষে পৃষ্ঠা ওলোটালেও O একেই থাকে।'),
    84: ('F has no mirror line at all: its upright sits on one side and its two arms point one way, so no reflection maps it onto itself. A has one vertical axis, H has two, one vertical and one horizontal, and O has both as well, so F is the only letter here that no fold can match.',
         'F ৰ কোনো প্ৰতিফলন অক্ষ নাই, কাৰণ ইয়াৰ থিয় ৰেখাৰ এফালে দুয়োটা হাত ওলাই আছে, গতিকে কোনো প্ৰতিফলনে ইয়াক নিজৰ ওপৰত নপেলায়। A ৰ এটা উলম্ব অক্ষ, H ৰ দুটা, এটা উলম্ব আৰু এটা অনুভূমিক, O ৰো দুয়োটা আছে, গতিকে ভাঁজ কৰি মিলোৱা নোযোৱা আখৰটো কেৱল F।'),
    85: ('A circle returns to its starting point without any end, so it is a closed curve; a ray starts at one point and runs on for ever, a line segment stops at two ends, and a straight line goes on at both ends, so none of the three closes. That is why the circle is the only closed curve among the four choices.',
         'বৃত্ত কোনো মূৰ নোহোৱাকৈ নিজৰ আৰম্ভণি বিন্দুত ঘূৰি আহে, গতিকে ই বন্ধ বক্ৰ; ৰশ্মি এটা বিন্দুৰ পৰা আৰম্ভ হৈ অনন্তলৈ যায়, ৰেখাখণ্ড দুয়ো মূৰত ৰয়, আৰু সৰল ৰেখা দুয়োফালে যায়, গতিকে তিনিওটাই বন্ধ নহয়। সেয়ে চাৰিটাৰ ভিতৰত বৃত্তই একমাত্ৰ বন্ধ বক্ৰ।'),
    86: ('Order 4 means the figure repeats four times in a full turn, so the matching turn is 360 divided by 4, which is 90 degrees; 180 degrees would repeat it only twice and 45 degrees would repeat it eight times, while 360 degrees is the full turn that every figure repeats at, so it fixes no order.',
         'ক্ৰম 4 মানে এটা পূৰ্ণ ঘূৰ্ণনত আকৃতিটো চাৰিবাৰ মিলে, গতিকে ঘূৰ্ণন 360 ভাগ 4, অৰ্থাৎ 90 ডিগ্ৰী; 180 ডিগ্ৰীত দুবাৰহে মিলে আৰু 45 ডিগ্ৰীত আঠবাৰ, আনহাতে 360 ডিগ্ৰী পূৰ্ণ ঘূৰ্ণ্ণন য\'ত প্ৰতিটো আকৃতিয়েই মিলে, গতিকে সেয়া ক্ৰম নিৰ্ধাৰণ নকৰে।'),
}


def cellstr(cs):
    return ', '.join(f'({x},{y})' for x, y in cs)


def text_row(i):
    q = qs[i]
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    if i in FIXED:
        return FIXED[i][0], FIXED[i][1]
    name, n, kind, why, why_as = TEXT[i]
    if kind == 'lines':
        fact = f'{name.capitalize()} has exactly {n} line{"s" if n != 1 else ""} of symmetry. {why}'
        fact_as = f'{name} ৰ প্ৰতিফলন অক্ষ ঠিক {n} টা। {why_as}'
        cl = '; '.join(f'{w} is the count for {HAS_LINES.get(int(w), "another shape")}, not for this one' for w in wrongs)
        cl_as = '; '.join(f'{w} আন আকৃতিৰ সংখ্যা, এই আকৃতিৰ নহয়' for w in wrongs)
    else:
        fact = f'{name.capitalize()} has rotational symmetry of order {n}. {why}'
        fact_as = f'{name} ৰ ঘূৰ্ণন সন্মতিৰ ক্ৰম {n}। {why_as}'
        cl = '; '.join(
            f'{w} would need a turn of {360 // int(w) if 360 % int(w) == 0 else round(360 / int(w))} degrees to repeat'
            for w in wrongs)
        cl_as = '; '.join(f'{w} হ\'লে {360 // int(w) if 360 % int(w) == 0 else round(360 / int(w))} ডিগ্ৰী ঘূৰ্ণনত '
                          f'মিলিব লাগিল' for w in wrongs)
    return f'{fact} {cl}.', f'{fact_as} {cl_as}।'


def main():
    seen = {}
    for i, q in enumerate(qs):
        en = q['q']['en']
        textless = not q['options'][0]['en'].strip()
        k = q['correct']

        if 'nets will' in en:
            det = [(j, sorted(V.cells(q['options'][j]['fig'])), V.folds(V.cells(q['options'][j]['fig'])))
                   for j in range(len(q['options']))]
            cs = ', '.join(f'({x},{y})' for x, y in [d for d in det if d[0] == k][0][1])
            fact = (f'Option {k} lays its six squares at {cs}. Folding them up, the six squares land on six different '
                    f'faces, so the net closes into a cube with no overlap.')
            fact_as = (f'বিকল্প {k} ৰ ছয়টা বৰ্গ {cs} স্থানত আছে। ভাঁজ কৰিলে ছয়টা বৰ্গ ছয়টা বেলেগ পৃষ্ঠত পৰে, '
                       f'গতিকে ই ঘনকত বন্ধ হয়।')
            cl, cla = [], []
            for j, cs2, f in det:
                if j == k:
                    continue
                if f:
                    cl.append(f'option {j} puts its squares at {cellstr(cs2)} and folds cleanly, so it is not the one '
                              f'that fails')
                    cla.append(f'বিকল্প {j} ৰ বৰ্গবোৰ {cellstr(cs2)} ত আছে আৰু ভাঁজ হয়, গতিকে ই বিফল নহয়')
                else:
                    cl.append(f'option {j} puts its squares at {cellstr(cs2)}, which folds two squares onto one face')
                    cla.append(f'বিকল্প {j} ৰ বৰ্গবোৰ {cellstr(cs2)} ত আছে, গতিকে দুটা বৰ্গ একে পৃষ্ঠত পৰে')
            OUT[i] = (fact, '; '.join(cl) + '.', fact_as, '; '.join(cla) + '।')

        elif re.search(r'line[s]? of symmetry', en) and textless:
            det = [(j, V.axes(V.poly(q['options'][j]['fig']))) for j in range(len(q['options']))]
            want = int(re.search(r'exactly (\d+) line', en).group(1))
            names = {j: shape_name(V.poly(q['options'][j]['fig']), ax) for j, ax in det}
            fact = (f'Option {k} is {names[k]} and it has exactly {want} line{"s" if want != 1 else ""} of symmetry, '
                    f'which is what the stem asks for; {"its axis carries" if want == 1 else "its axes carry"} every '
                    f'corner onto another corner of the same figure.')
            fact_as = (f'বিকল্প {k} এটা {SHAPE_AS.get(names[k], names[k])} আৰু ইয়াৰ প্ৰতিফলন অক্ষ ঠিক {want} টা, '
                       f'যিটো প্ৰশ্নই বিচাৰিছে; অক্ষে প্ৰতিটো চুক আন চুকত পেলায়।')
            cl = [f'option {j} is {names[j]} with {ax} line{"s" if ax != 1 else ""}' for j, ax in det if j != k]
            cla = [f'বিকল্প {j} {SHAPE_AS.get(names[j], names[j])}, অক্ষ {ax} টা' for j, ax in det if j != k]
            OUT[i] = (fact, '; '.join(cl) + '.', fact_as, '; '.join(cla) + '।')

        elif 'one stroke' in en and textless:
            det = [(j, V.euler_stats(q['options'][j]['fig'])) for j in range(len(q['options']))]
            ok, odd, comps, _, nverts = [d for d in det if d[0] == k][0][1]
            where = V.odd_points(q['options'][k]['fig'])
            loc = (' at ' + ' and '.join(f'({int(x)},{int(y)})' for x, y in where)) if 0 < len(where) <= 2 else ''
            nlines = len(re.findall(r'<line', q['options'][k]['fig']))
            pts = sorted({(float(a), float(b)) for a, b, c, d in re.findall(
                r'x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', q['options'][k]['fig'])
                for a, b in ((a, b), (c, d))})
            plist = ', '.join(f'({x:g},{y:g})' for x, y in pts[:8])
            where = V.odd_points(q['options'][k]['fig'])
            loc = (' at ' + ' and '.join(f'({int(x)},{int(y)})' for x, y in where)) if 0 < len(where) <= 2 else ''
            fact = (f'Option {k} draws {nlines} straight lines between {plist}, meeting at {nverts} points in {comps} '
                    f'piece{"s" if comps != 1 else ""} with {odd} odd point{"s" if odd != 1 else ""}{loc}. A single '
                    f'stroke needs one connected drawing with 0 or 2 odd points, so this figure '
                    f'{"can" if ok else "cannot"} be traced without lifting the pencil.')
            fact_as = (f'বিকল্প {k} ৰ {nlines} ডাল ৰেখা {plist} ৰ মাজত আছে, সেয়া {nverts} টা বিন্দুত লগ লাগি {comps} '
                       f'টা টুকুৰা হয় আৰু {odd} টা অযুগ্ম বিন্দু থাকে। এটা আঁচৰ বাবে ছবিখন এটা সংযুক্ত হ\'ব লাগে আৰু '
                       f'অযুগ্ম বিন্দু 0 বা 2 টা হ\'ব লাগে, গতিকে এই ছবিখন {"টনা যায়" if ok else "টনা নাযায়"}।')
            cl, cla = [], []
            for j, (o_ok, o_odd, o_comp, _, _) in det:
                if j == k:
                    continue
                if o_ok:
                    cl.append(f'option {j} also passes with {o_odd} odd points in {o_comp} piece'
                              f'{"s" if o_comp != 1 else ""}, so it is not the failing one')
                    cla.append(f'বিকল্প {j} য়ো {o_odd} টা অযুগ্ম বিন্দুৰে পাৰ হয়, গতিকে ই বিফল নহয়')
                else:
                    cl.append(f'option {j} fails with {o_odd} odd points in {o_comp} piece'
                              f'{"s" if o_comp != 1 else ""}')
                    cla.append(f'বিকল্প {j} ৰ {o_odd} টা অযুগ্ম বিন্দু আৰু {o_comp} টা টুকুৰা, গতিকে পাৰ নহয়')
            OUT[i] = (fact, '; '.join(cl) + '.', fact_as, '; '.join(cla) + '।')

        elif 'turned through' in en or 'same orientation' in en:
            req = 0 if 'same orientation' in en else int(re.search(r'through (\d+) degrees', en).group(1))
            gb = V.body(q['fig'])
            det = [(j, V.mirrored(V.tf(q['options'][j]['fig'])), V.rot(V.tf(q['options'][j]['fig'])),
                    V.body(q['options'][j]['fig']) == gb) for j in range(len(q['options']))]
            mm = re.search(r'the given (.+?) turned through', en) or re.search(
                r'the same ([A-Za-z-]+) as the one shown', en)
            shape = mm.group(1).strip()
            fact = (f'Option {k} is the given {shape} turned {req} degrees with no mirror flip, which is exactly what '
                    f'the stem asks for; a mirror image would reverse the {shape} and a different angle would leave it '
                    f'facing elsewhere.')
            fact_as = (f'বিকল্প {k} দিয়া {shape} আকৃতিটো {req} ডিগ্ৰী ঘূৰোৱা, দাপোন-প্ৰতিবিম্ব নহয়, যিটো প্ৰশ্নই '
                       f'বিচাৰিছে; দাপোনত ৰূপটো ওলোটা হৈ যায়।')
            cl, cla = [], []
            for j, m, a, same in det:
                if j == k:
                    continue
                if m:
                    cl.append(f'option {j} is a mirror image turned {a} degrees')
                    cla.append(f'বিকল্প {j} দাপোন-প্ৰতিবিম্ব, {a} ডিগ্ৰী ঘূৰোৱা')
                else:
                    cl.append(f'option {j} is the outline turned {a} degrees, not {req}')
                    cla.append(f'বিকল্প {j} {a} ডিগ্ৰী ঘূৰোৱা, {req} নহয়')
            OUT[i] = (fact, '; '.join(cl) + '.', fact_as, '; '.join(cla) + '।')

        else:
            fact, fact_as = text_row(i)
            OUT[i] = (fact, '', fact_as, '')

        sig = (q['q']['en'], tuple(
            (tuple(sorted(re.findall(r'x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', o.get('fig') or '')))
             or (o.get('fig') or o['en'])) for o in q['options']))
        if sig in seen and OUT[i][0]:
            prev = seen[sig]
            OUT[i] = (OUT[i][0] + f' This row repeats the same four figures as question {prev + 1}, so the same '
                      f'figure wins again.', OUT[i][1], OUT[i][2], OUT[i][3])
        seen.setdefault(sig, i)

    json.dump({str(k): v for k, v in OUT.items()}, open('audit/expl-vm-1356.json', 'w', encoding='utf8'),
              ensure_ascii=False, indent=0)
    print('rows', len(OUT), 'distinct facts', len({v[0] for v in OUT.values()}))
    for i in (0, 13, 22, 28, 34, 46, 62, 81):
        print(i, '|', OUT[i][0][:230])
        print('   ', OUT[i][1][:200])
        print('   AS:', OUT[i][2][:110], '||', OUT[i][3][:90])


if __name__ == '__main__':
    main()
