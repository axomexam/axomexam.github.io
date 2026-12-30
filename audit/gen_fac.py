#!/usr/bin/env python3
"""Explanations for the figure-analogy and odd-one-out rows, written from the figures."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
import figlib as F
from verify_fac import sig, op_between, apply

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-analogy-classification/question-001.json'
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
OUT = {}
SHAPE = {3: 'triangle', 4: 'square', 5: 'arrow', 6: 'hexagon', 10: 'star'}
SHAPE_AS = {3: 'ত্ৰিভুজ', 4: 'বৰ্গ', 5: 'বাণ', 6: 'ষড়ভুজ', 10: 'তৰা'}


def bbox(s):
    pts = next(a for t, a, _ in s['shapes'] if t == 'poly').split()
    xs = [float(p.split(',')[0]) for p in pts]
    ys = [float(p.split(',')[1]) for p in pts]
    return round(max(xs) - min(xs)), round(max(ys) - min(ys))


def verts(s):
    return len(next(a for t, a, _ in s['shapes'] if t == 'poly').split())


def shape_en(s):
    n = verts(s)
    return SHAPE.get(n) or f'stepped figure with {n} corners'


def shape_as(s):
    n = verts(s)
    return SHAPE_AS.get(n) or f'{n} কোণযুক্ত খাপ খোৱা চিত্ৰ'


def turn(n):
    """(english, assamese) phrase for n degrees clockwise."""
    n %= 360
    if n == 0:
        return 'left unturned', 'ঘূৰোৱা নাই'
    if n == 180:
        return 'turned 180 degrees', '180 ডিগ্ৰী ঘূৰোৱা'
    if n == 90:
        return 'turned 90 degrees clockwise', '90 ডিগ্ৰী ঘড়ীৰ দিশে ঘূৰোৱা'
    if n == 270:
        return 'turned 90 degrees anticlockwise', '90 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰোৱা'
    return f'turned {n} degrees clockwise', f'{n} ডিগ্ৰী ঘড়ীৰ দিশে ঘূৰোৱা'


def describe_against(s, base):
    """How figure s differs from base."""
    en, as_ = [], []
    if s['mirror'] != base['mirror']:
        side = 'a vertical mirror' if s['mirror'] == 'h' else 'water'
        side_as = 'উলম্ব দাপোন' if s['mirror'] == 'h' else 'পানী'
        en.append(f'reflected in {side}')
        as_.append(f'{side_as}ত প্ৰতিবিম্বিত')
    d = (s['rot'] - base['rot']) % 360
    if d:
        en.append(turn(d)[0])
        as_.append(turn(d)[1])
    fb = [f for t, a, f in base['shapes']]
    fs = [f for t, a, f in s['shapes']]
    if fb != fs:
        if any(f == 'shaded' for f in fs):
            en.append('shaded')
            as_.append('ভৰোৱা')
        else:
            en.append('left unshaded')
            as_.append('ভৰোৱা নহয়')
    dots_b = sum(1 for t, a, f in base['shapes'] if t == 'dot')
    dots_s = sum(1 for t, a, f in s['shapes'] if t == 'dot')
    if dots_s > dots_b:
        en.append('with the dot added')
        as_.append('বিন্দুটো যোগ কৰি')
    elif dots_s < dots_b:
        en.append('without the dot')
        as_.append('বিন্দুটো নোহোৱাকৈ')
    return ', '.join(en) or 'unchanged', ', '.join(as_) or 'অপৰিৱৰ্তিত'


GLOSS = {'Right angle': 'সমকোণ', 'Acute angle': 'সূক্ষ্মকোণ', 'Obtuse angle': 'স্থূলকোণ',
         '0° line (not a typical angle class here)': '0 ডিগ্ৰীৰ ৰেখা', 'Square': 'বৰ্গ',
         'Rectangle': 'আয়ত', 'Rhombus': 'ৰম্বছ', 'Circle': 'বৃত্ত', 'Pentagon': 'পঞ্চভুজ',
         'Cone': 'শঙ্কু', 'Cylinder': 'চিলিণ্ডাৰ', 'Sphere': 'গোলক', 'Acute': 'সূক্ষ্ম', 'Right': 'সমকোণী',
         'Obtuse': 'স্থূল', 'Reflex triangle (not a standard triangle type)': 'ৰিফ্লেক্স ত্ৰিভুজ',
         'circle': 'বৃত্ত', 'square': 'বৰ্গ', 'triangle': 'ত্ৰিভুজ', 'rectangle': 'আয়ত'}


def as_option(text):
    return GLOSS.get(text, text)


for i, q in enumerate(qs):
    key = q['options'][q['correct']]['en']
    wrongs = [(j, q['options'][j]['en']) for j in range(4) if j != q['correct']]

    if q.get('fig'):
        ss = [sig(s) for s in F.svgs(q['fig'])]
        A, B, C = ss
        op = op_between(A, B)
        kind, val = op
        opts = [sig(F.svgs(o['fig'])[0]) for o in q['options']]
        en_lead = (f'The third figure is a {verts(C)}-corner figure drawn in a {bbox(C)[0]} by {bbox(C)[1]} box. ')
        as_lead = (f'তৃতীয় চিত্ৰটো {verts(C)} কোণযুক্ত, {bbox(C)[0]} x {bbox(C)[1]} ৰ বাকচত আঁকা। ')
        if kind == 'rotate':
            en_rule = (f'In the first pair the same shape is {turn(val)[0]}, and that is the only change. '
                       f'Applying the same turn to the third figure gives the {shape_en(C)} {turn(val)[0]}.')
            as_rule = (f'প্ৰথম যোৰত একেই আকৃতি {turn(val)[1]}, তাত বাদে আন পৰিৱৰ্তন নাই। একেই ঘূৰ্ণন তৃতীয় '
                       f'চিত্ৰত প্ৰয়োগ কৰিলে {shape_as(C)} {turn(val)[1]} পোৱা যায়।')
            en_why = []
            as_why = []
            for j, _ in wrongs:
                d = (opts[j]['rot'] - C['rot']) % 360
                en_why.append(f'option {L[j]} — {turn(d)[0]}, not {turn(val)[0]}')
                as_why.append(f'বিকল্প {L[j]} — {turn(d)[1]}, {turn(val)[1]} নহয়')
        elif kind == 'mirror':
            side = 'a vertical mirror' if val == 'h' else 'water'
            side_as = 'উলম্ব দাপোন' if val == 'h' else 'পানী'
            en_rule = (f'The first pair is the same shape reflected in {side} — every point flips across the '
                       f'middle line. Doing the same to the third figure gives the {shape_en(C)} reflected in '
                       f'{side}.')
            as_rule = (f'প্ৰথম যোৰত একেই আকৃতি {side_as}ত প্ৰতিবিম্বিত — প্ৰতিটো বিন্দু মাজৰ ৰেখাৰ সিপাৰে যায়। '
                       f'তৃতীয় চিত্ৰতো একেই কৰিলে {shape_as(C)} {side_as}ত প্ৰতিবিম্বিত হয়।')
            en_why = []
            as_why = []
            for j, _ in wrongs:
                d = describe_against(opts[j], C)
                en_why.append(f'option {L[j]} — {d[0]}')
                as_why.append(f'বিকল্প {L[j]} — {d[1]}')
        elif kind == 'fill':
            en_rule = (f'The first pair keeps the outline and only fills the shape in, so the missing figure is '
                       f'the {shape_en(C)} shaded.')
            as_rule = (f'প্ৰথম যোৰত আকৃতি একেই থাকে, মাত্ৰ ভৰাই দিয়া হয়, গতিকে অনুপস্থিত চিত্ৰটো ভৰোৱা '
                       f'{shape_as(C)}।')
            en_why = []
            as_why = []
            for j, _ in wrongs:
                d = describe_against(opts[j], C)
                en_why.append(f'option {L[j]} — {d[0]}')
                as_why.append(f'বিকল্প {L[j]} — {d[1]}')
        else:
            en_rule = (f'The first pair is the same outline shape with one small dot added, so the missing '
                       f'figure is the {shape_en(C)} carrying that same dot.')
            as_rule = (f'প্ৰথম যোৰত একেই ৰেখাৰ আকৃতিৰ লগত এটা সৰু বিন্দু যোগ হয়, গতিকে অনুপস্থিত চিত্ৰটো '
                       f'সেই বিন্দুসহ {shape_as(C)}।')
            en_why = []
            as_why = []
            for j, _ in wrongs:
                d = describe_against(opts[j], C)
                en_why.append(f'option {L[j]} — {d[0]}')
                as_why.append(f'বিকল্প {L[j]} — {d[1]}')
        en_rule = en_lead + en_rule
        as_rule = as_lead + as_rule
        en_out = (f'{en_rule} The other choices do something else to the third figure: '
                  + '; '.join(en_why)
                  + f'. Check: the third figure has {verts(C)} corners in a {bbox(C)[0]} by {bbox(C)[1]} box and the key '
                    f'applies exactly that change to it, '
                    f'so option {L[q["correct"]]} is the one to mark.')
        as_out = (f'{as_rule} বাকী বাছনিবোৰে তৃতীয় চিত্ৰত আন কাম কৰে: '
                  + '; '.join(as_why)
                  + f'। পৰীক্ষা: তৃতীয় চিত্ৰত {verts(C)} কোণ আৰু {bbox(C)[0]} x {bbox(C)[1]} ৰ বাকচ, '
                    f'তাত ঠিক সেই পৰিৱৰ্তনকে কৰা বাছনিটোৱেই {L[q["correct"]]}।')
        OUT[str(i)] = (en_out, as_out)
        continue

    if not all(o.get('fig') and F.svgs(o['fig']) for o in q['options']):
        # text-only rows: rule per row, written from the option meanings
        texts = {
            85: ('The first pair doubles the count, 2 dots to 4 dots, so 3 dots must become 3 x 2 = 6 dots. '
                 'The other numbers are not double: 5 and 4 are below it, and 9 is three times 3.',
                 'প্ৰথম যোৰত সংখ্যা দুগুণ হয়, 2 বিন্দুৰ পৰা 4 বিন্দু, গতিকে 3 বিন্দু 3 x 2 = 6 বিন্দু হ\'ব। '
                 'বাকী সংখ্যাবোৰ দুগুণ নহয়।'),
            86: ('A right angle, an acute angle and an obtuse angle are the three standard classes of an angle, '
                 'each between 0 and 180 degrees. A 0 degree line is a straight line, not one of those classes.',
                 'সমকোণ, সূক্ষ্মকোণ আৰু স্থূলকোণ কোণৰ তিনিটা প্ৰচলিত শ্ৰেণী। 0 ডিগ্ৰীৰ ৰেখা সৰল ৰেখা, সেই শ্ৰেণীৰ নহয়।'),
            87: ('A polygon is named by its number of sides: a pentagon has 5 and a heptagon has 7. The other '
                 'numbers name other polygons, so 7 is the only match.',
                 'বহুভুজৰ নামে বাহুৰ সংখ্যা কয়: পঞ্চভুজৰ 5, সপ্তভুজৰ 7। বাকী সংখ্যাবোৰ আন বহুভুজৰ, গতিকে 7 য়েই শুদ্ধ।'),
            88: ('A square, a rectangle and a rhombus are all quadrilaterals built from four straight sides. A '
                 'circle has no straight side and no corner, so it is the odd one.',
                 'বৰ্গ, আয়ত আৰু ৰম্বছ চাৰি সৰল বাহুৰ চতুৰ্ভুজ। বৃত্তৰ সৰল বাহু বা কোণ নাই, গতিকে সেয়েই বেলেগ।'),
            89: ('A cone, a cylinder and a sphere are solids with three dimensions. A pentagon is a flat figure '
                 'with only length and breadth, so it is the odd one.',
                 'শঙ্কু, চিলিণ্ডাৰ আৰু গোলক ত্ৰি-মাত্ৰিক ঘনবস্তু। পঞ্চভুজ সমতল চিত্ৰ, গতিকে সেয়েই বেলেগ।'),
            90: ('Triangles are classed by angle as acute, right or obtuse, all of them below 180 degrees. A reflex '
                 'angle is larger than 180 degrees and cannot sit inside a triangle, so no reflex triangle exists.',
                 'কোণ অনুসৰি ত্ৰিভুজ সূক্ষ্ম, সমকোণী বা স্থূল — সকলো 180 ডিগ্ৰীতকৈ সৰু। ৰিফ্লেক্স কোণ 180 ডিগ্ৰীতকৈ '
                 'ডাঙৰ, ত্ৰিভুজৰ ভিতৰত থাকিব নোৱাৰে।'),
            91: ('A square, a triangle and a rectangle are closed by straight sides. The circle is the only figure '
                 'with no straight side and no corner, so it is the odd one.',
                 'বৰ্গ, ত্ৰিভুজ আৰু আয়ত সৰল বাহুৰে বন্ধ। বৃত্তৰ সৰল বাহু বা কোণ নাই, গতিকে সেয়েই বেলেগ।'),
            92: ('A triangle has 3 sides, and the same naming rule gives a hexagon 6 sides. The other numbers '
                 'belong to a pentagon (5), a heptagon (7) and an octagon (8).',
                 'ত্ৰিভুজৰ 3 বাহু, একেই নিয়মে ষড়ভুজৰ 6 বাহু। বাকী সংখ্যাবোৰ পঞ্চভুজ (5), সপ্তভুজ (7) আৰু '
                 'অষ্টভুজ (8) ৰ।'),
        }
        en_t, as_t = texts[i]
        wrong_en = '; '.join(f'option {L[j]} — {w}' for j, w in wrongs)
        wrong_as = '; '.join(f'বিকল্প {L[j]} — {as_option(w)}' for j, w in wrongs)
        OUT[str(i)] = (f'{en_t} The other choices name something that does not fit the same rule: {wrong_en}. '
                       f'Check: {key} is the only choice that keeps the relation, so option '
                       f'{L[q["correct"]]} is the one to mark.',
                       f'{as_t} বাকী বাছনিবোৰে একেই নিয়মত নিমিলে: {wrong_as}। পৰীক্ষা: কেৱল {as_option(key)} য়ে সম্পৰ্ক '
                       f'ৰাখে, গতিকে {L[q["correct"]]} বাছনি কৰিব।')
        continue

    # odd one out among four figures
    sigs = [sig(F.svgs(o['fig'])[0]) for o in q['options']]
    feats = {}
    for name, f in [('rot', lambda s: s['rot']), ('fill', lambda s: tuple(x[2] for x in s['shapes'])),
                    ('shape', lambda s: tuple(a for t, a, _ in s['shapes'] if t == 'poly'))]:
        vals = [f(s) for s in sigs]
        c = collections.Counter(vals)
        if len(c) == 2 and max(c.values()) == 3:
            feats[name] = [j for j, v in enumerate(vals) if c[v] == 1][0]
    if 'shape' in feats:
        k = q['correct']
        same = [j for j in range(4) if j != k]
        turns = [sigs[j]['rot'] for j in same]
        en_turn = ', '.join(turn(t)[0].replace('left unturned', 'as drawn') for t in turns)
        as_turn = ', '.join(turn(t)[1] for t in turns)
        en_rule = (f'Three of the figures are the same {shape_en(sigs[same[0]])} in a {bbox(sigs[same[0]])[0]} by '
                   f'{bbox(sigs[same[0]])[1]} box — {en_turn} — so the shape is what they share. Option {L[k]} is a '
                   f'{shape_en(sigs[k])} in a {bbox(sigs[k])[0]} by {bbox(sigs[k])[1]} box, a different figure.')
        as_rule = (f'তিনিটা চিত্ৰ একেই {shape_as(sigs[same[0]])} — {as_turn} — গতিকে সিহঁতৰ মিলটো আকৃতি। '
                   f'{L[k]} বাছনিটো {shape_as(sigs[k])}, বেলেগ চিত্ৰ।')
        en_why = '; '.join(f'option {L[j]} — the same {shape_en(sigs[j])} as the other two copies' for j in same)
        as_why = '; '.join(f'বিকল্প {L[j]} — বাকী দুটাৰ দৰেই {shape_as(sigs[j])}' for j in same)
    elif 'fill' in feats:
        k = q['correct']
        en_rule = (f'Three figures are the same {shape_en(sigs[k])} in a {bbox(sigs[k])[0]} by {bbox(sigs[k])[1]} '
                   f'box drawn as an outline; option {L[k]} is the only one filled in, so it is the odd one.')
        as_rule = (f'তিনিটা চিত্ৰ একেই {shape_as(sigs[k])} ৰেখাৰ; {L[k]} বাছনিটোৱেই একমাত্ৰ ভৰোৱা, গতিকে সেয়েই বেলেগ।')
        en_why = '; '.join(f'option {L[j]} — the same outline {shape_en(sigs[j])}' for j in range(4) if j != k)
        as_why = '; '.join(f'বিকল্প {L[j]} — একেই ৰেখাৰ {shape_as(sigs[j])}' for j in range(4) if j != k)
    else:
        k = q['correct']
        en_rule = (f'Three figures are the same {shape_en(sigs[k])} in a {bbox(sigs[k])[0]} by {bbox(sigs[k])[1]} '
                   f'box left unturned; option {L[k]} is the only one turned, so it is the odd one.')
        as_rule = (f'তিনিটা চিত্ৰ একেই {shape_as(sigs[k])} ঘূৰোৱা নোহোৱাকৈ; {L[k]} বাছনিটোহে ঘূৰোৱা, গতিকে সেয়েই বেলেগ।')
        en_why = '; '.join(f'option {L[j]} — the same {shape_en(sigs[j])} in the same position' for j in range(4) if j != k)
        as_why = '; '.join(f'বিকল্প {L[j]} — একেই {shape_as(sigs[j])} একেই অৱস্থানত' for j in range(4) if j != k)
    listing_en = '; '.join(f'{L[j]} — {shape_en(sigs[j])}, {turn(sigs[j]["rot"])[0]}, '
                           f'{"filled" if sigs[j]["shapes"][0][2] == "shaded" else "outline"} in a {bbox(sigs[j])[0]} by '
                           f'{bbox(sigs[j])[1]} box' for j in range(4))
    listing_as = '; '.join(f'{L[j]} — {shape_as(sigs[j])}, {turn(sigs[j]["rot"])[1]}, '
                           f'{"ভৰোৱা" if sigs[j]["shapes"][0][2] == "shaded" else "ৰেখাৰ"} ({bbox(sigs[j])[0]} x '
                           f'{bbox(sigs[j])[1]} ৰ বাকচত)' for j in range(4))
    OUT[str(i)] = (f'{en_rule} The other three are not the odd one: {en_why}. Check, figure by figure: {listing_en}; '
                   f'only {L[q["correct"]]} breaks the shared property, so option {L[q["correct"]]} is the one to mark.',
                   f'{as_rule} বাকী তিনিটা বেলেগ নহয়: {as_why}। পৰীক্ষা, চিত্ৰে চিত্ৰে: {listing_as}; কেৱল '
                   f'{L[q["correct"]]} য়ে মিলটো ভাঙে, গতিকে {L[q["correct"]]} বাছনি কৰিব।')

json.dump(OUT, open('audit/expl-fac-1365.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 8, 16, 32, 40, 48, 56, 72, 85):
    print(i, '|', OUT[str(i)][0][:300])
    print('   AS:', OUT[str(i)][1][:200])
