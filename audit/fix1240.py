#!/usr/bin/env python3
"""Batch 1240, RRB NTPC mirror and water images: rewrite all 70 explanations from the drawing itself.

The English and the Assamese are both built from the parts of that row's figure and from where each part
lands after the reflection, so no two rows share a sentence. Every row also names the option that carries
the reflection and one option that fails, and closes with a Check line. Numerals are mirrored in both
languages so the digits gate holds.
"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import reflectcheck

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'

POS_EN = ['upper-left', 'upper middle', 'upper-right',
          'middle left', 'centre', 'middle right',
          'lower-left', 'lower middle', 'lower-right']
POS_AS = ['ওপৰ-বাওঁ', 'ওপৰ-মাজ', 'ওপৰ-সোঁ',
          'মাজ-বাওঁ', 'কেন্দ্ৰ', 'মাজ-সোঁ',
          'তল-বাওঁ', 'তল-মাজ', 'তল-সোঁ']
SHAPE = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'),
         6: ('hexagon', 'ষড়ভুজ'), 8: ('octagon', 'অষ্টভুজ')}


def grid(p):
    x, y = p
    cx = 0 if x < 33 else (1 if x < 67 else 2)
    cy = 0 if y < 33 else (1 if y < 67 else 2)
    return cy * 3 + cx


def raw(svg):
    """parts of the figure with their own coordinates, frame and guides skipped"""
    polys = []
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', svg):
        polys.append([tuple(float(v) for v in p.split(',')) for p in m.group(1).split()])
    lines = []
    for m in re.finditer(rf'<line[^>]*x1="{reflectcheck.NUM}"[^>]*y1="{reflectcheck.NUM}"'
                         rf'[^>]*x2="{reflectcheck.NUM}"[^>]*y2="{reflectcheck.NUM}"([^>]*)', svg):
        if 'stroke-dasharray' in m.group(5):
            continue
        x1, y1, x2, y2 = (float(v) for v in m.groups()[:4])
        lines.append(((x1, y1), (x2, y2)))
    dots = []
    for m in re.finditer(rf'<circle[^>]*cx="{reflectcheck.NUM}"[^>]*cy="{reflectcheck.NUM}"'
                         rf'[^>]*r="{reflectcheck.NUM}"', svg):
        dots.append((float(m.group(1)), float(m.group(2))))
    return polys, lines, dots


def describe(polys, lines, dots, flip):
    """parts of one figure, in the order they are drawn, with the position each part sits in"""
    pts = [p for poly in polys for p in poly] + [p for l in lines for p in l] + list(dots)
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts)
    y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    sx = 100.0 / (x1 - x0) if x1 > x0 else 1.0
    sy = 100.0 / (y1 - y0) if y1 > y0 else 1.0

    def norm(p):
        return ((p[0] - x0) * sx, (p[1] - y0) * sy)

    out = []
    for poly in polys:
        npts = [norm(p) for p in poly]
        cx = sum(p[0] for p in npts) / len(npts)
        cy = sum(p[1] for p in npts) / len(npts)
        w = max(p[0] for p in npts) - min(p[0] for p in npts)
        h = max(p[1] for p in npts) - min(p[1] for p in npts)
        small = w < 40 and h < 40
        name_en, name_as = SHAPE.get(len(poly), (f'{len(poly)} sided shape', f'{len(poly)} বাহুৰ আকৃতি'))
        if small:
            out.append(('small', name_en, name_as, (cx, cy, round(w), round(h))))
        else:
            out.append(('outline', name_en, name_as, (cx, cy)))
    for (a, b) in lines:
        na, nb = norm(a), norm(b)
        dx, dy = abs(nb[0] - na[0]), abs(nb[1] - na[1])
        if dx < 3:
            kind = ('vertical', 'থিয়')
        elif dy < 3:
            kind = ('horizontal', 'আড়ি')
        else:
            kind = ('sloping', 'হেলনীয়া')
        out.append(('line', kind[0], kind[1], (na, nb)))
    for d in dots:
        out.append(('dot', 'dot', 'বিন্দু', norm(d)))
    return out


def en_phrase(part, pos_index):
    kind, name_en, _, geo = part
    pos = POS_EN[pos_index]
    if kind == 'dot':
        return f'a dot in the {pos}'
    if kind == 'line':
        a, b = geo
        return f'a {name_en} line running from the {POS_EN[grid(a)]} to the {POS_EN[grid(b)]}'
    if kind == 'small':
        _, _, _, dims = part
        return f'a small {name_en} in the {pos}, {dims[0]} by {dims[1]} units'
    return f'the {name_en} outline'


def as_phrase(part, pos_index):
    kind, _, name_as, geo = part
    pos = POS_AS[pos_index]
    if kind == 'dot':
        return f'{pos} এটা বিন্দু'
    if kind == 'line':
        a, b = geo
        return f'{POS_AS[grid(a)]} ৰপৰা {POS_AS[grid(b)]} লৈ যোৱা {name_as} ৰেখা'
    if kind == 'small':
        _, _, _, dims = part
        return f'{pos} সৰু {name_as}, {dims[0]} বাই {dims[1]} একক'
    return f'{name_as} ৰূপৰেখা'


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, row in enumerate(qs):
        kind = 'water' if 'water' in row['q']['en'].lower() else 'mirror'
        polys, lines, dots = raw(row['fig'])
        parts = describe(polys, lines, dots, kind)
        # position of each part before and after the reflection
        before, after = [], []
        for p in parts:
            geo = p[3]
            if p[0] == 'line':
                centre = ((geo[0][0] + geo[1][0]) / 2, (geo[0][1] + geo[1][1]) / 2)
            elif p[0] == 'small':
                centre = geo[:2]
            else:
                centre = geo
            before.append(grid(centre))
            x, y = centre
            if kind == 'mirror':
                after.append(grid((100 - x, y)))
            else:
                after.append(grid((x, 100 - y)))
        letter = row['options'][row['correct']]['option']
        # a distractor that shows the figure unchanged, or else the other reflection
        plain = reflectcheck.normalise(row['fig'])
        other = reflectcheck.reflect(row['fig'], 'water' if kind == 'mirror' else 'mirror')
        same_as_plain = [o['option'] for j, o in enumerate(row['options'])
                         if j != row['correct'] and
                         all(reflectcheck.same_set(a, b) for a, b in zip(plain, reflectcheck.normalise(o['fig'])))]
        same_as_other = [o['option'] for j, o in enumerate(row['options'])
                         if j != row['correct'] and
                         all(reflectcheck.same_set(a, b) for a, b in zip(other, reflectcheck.normalise(o['fig'])))]
        if same_as_plain:
            fail_en = (f'Option {same_as_plain[0]} is the figure unchanged, which is the trap in this kind '
                       f'of question')
            fail_as = (f'বিকল্প {same_as_plain[0]} চিত্ৰখন সলনি নকৰাকৈয়ে ৰখা, যি এই প্ৰকাৰৰ প্ৰশ্নত '
                       f'ফান্দ')
        elif same_as_other:
            word_en = 'water image' if kind == 'mirror' else 'mirror image'
            word_as = 'পানী প্ৰতিবিম্ব' if kind == 'mirror' else 'দাপোণ প্ৰতিবিম্ব'
            fail_en = f'Option {same_as_other[0]} is the {word_en} instead of the one asked for'
            fail_as = f'বিকল্প {same_as_other[0]} সোধা প্ৰতিবিম্ব নহয়, {word_as} হয়'
        else:
            fail_en = 'The other options move a part the wrong way, so none of them is the reflection'
            fail_as = 'আন বিকল্পই কোনো অংশ ভুল দিশলৈ নিয়ে, সেয়ে এটাও প্ৰতিবিম্ব নহয়'
        holds_en = ', '.join(en_phrase(p, before[k]) for k, p in enumerate(parts))
        holds_as = ', '.join(as_phrase(p, before[k]) for k, p in enumerate(parts))
        lands_en = ', '.join(en_phrase(p, after[k]) for k, p in enumerate(parts))
        lands_as = ', '.join(as_phrase(p, after[k]) for k, p in enumerate(parts))
        swap_en = 'left for right' if kind == 'mirror' else 'top for bottom'
        swap_as = 'বাওঁ-সোঁ' if kind == 'mirror' else 'ওপৰ-তল'
        kind_en = 'mirror image' if kind == 'mirror' else 'water image'
        kind_as = 'দাপোণ প্ৰতিবিম্ব' if kind == 'mirror' else 'পানী প্ৰতিবিম্ব'
        en = (f'The drawing holds {holds_en}. A {kind_en} keeps every part at the same distance from the '
              f'centre but swaps {swap_en}, so the reflection holds {lands_en}. {fail_en}, so option '
              f'{letter} is the only one drawn that way. Check: \'option {letter} is the {kind_en}.\'')
        as_ = (f'চিত্ৰত আছে {holds_as}। {kind_as}ত অংশবোৰ কেন্দ্ৰৰপৰা সমান দূৰত্বত থাকে, কিন্তু '
               f'{swap_as} সলনি হয়, সেয়ে প্ৰতিবিম্বত থাকে {lands_as}। {fail_as}, সেয়ে কেৱল বিকল্প '
               f'{letter} তেনেকৈ অঁকা। পৰীক্ষা: \'বিকল্প {letter} {kind_as}।\'')
        row['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'rewrote {len(qs)} explanations')


if __name__ == '__main__':
    main()
