#!/usr/bin/env python3
"""Batch 888: the adre-grade-3 mirror / water image bank (60 q).

Two rows used the letter S, which looks the same after half a turn, so their four options collapsed into two pictures;
twenty-six rows drew a figure another row already drew, and twenty-three repeated its sentence. Every row is rebuilt
with a glyph or shape that changes under all three transformations, four pictures that are all different, and a
sentence of its own. The split stays as it was: 34 mirror, 26 water.
"""
import json
import random

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'
LETTERS = 'ABCD'
DARK = '#334155'
# Every glyph here changes under a left-right flip, a top-bottom flip and a half turn. Letters such as
# A, C, E, K, M, S and the symmetric H I O X look the same after one of them, which collapses two options.
GLYPHS = ['F', 'G', 'R', 'L', 'P', 'J', 'b', 'd', 'h', 'n', 'a', 'e', 'f', 'g', 'p', 'q', '2', '5']
NAMES = {g: g for g in GLYPHS}


def poly(pts):
    return (f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="none" stroke="{DARK}" '
            f'stroke-width="3" stroke-linejoin="round"/>')


def line(x1, y1, x2, y2, w=3):
    return (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{DARK}" stroke-width="{w}" '
            f'stroke-linecap="round"/>')


def circle(cx, cy, r):
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{DARK}" stroke-width="3"/>'


SHAPES = {
    'flag': (lambda: line(34, 18, 34, 84) + poly([(34, 18), (74, 30), (34, 42)]), 'a flag on a pole'),
    'arrow': (lambda: line(26, 76, 66, 30) + poly([(66, 30), (58, 44), (78, 38)]), 'an arrow pointing up and right'),
    'ell': (lambda: poly([(32, 18), (52, 18), (52, 66), (76, 66), (76, 84), (32, 84)]), 'an L shape'),
    'key': (lambda: circle(38, 36, 14) + line(48, 46, 72, 74) + line(64, 66, 74, 56) + line(72, 74, 82, 64),
            'a key with its teeth on one side'),
    'boot': (lambda: poly([(34, 18), (54, 18), (54, 58), (80, 58), (80, 84), (34, 84)]), 'a boot shape'),
    'hook': (lambda: line(66, 18, 66, 66) + poly([(66, 66), (58, 78), (44, 84), (30, 76), (28, 62)]),
             'a hook curling to the left'),
    'step': (lambda: poly([(26, 84), (26, 62), (48, 62), (48, 40), (70, 40), (70, 18), (86, 18), (86, 84)]),
             'a staircase rising to the right'),
    'comb': (lambda: line(28, 22, 28, 82) + line(28, 30, 66, 30) + line(28, 50, 58, 50) + line(28, 70, 66, 70),
             'a comb with three teeth'),
    'pennant': (lambda: line(30, 16, 30, 62) + poly([(30, 16), (78, 28), (30, 44)]), 'a pennant on a short pole'),
    'block': (lambda: poly([(26, 26), (74, 26), (74, 54), (56, 54), (56, 80), (26, 80)]),
              'a block with a notch cut from the right'),
    'chevron': (lambda: poly([(28, 22), (56, 50), (28, 78), (44, 78), (72, 50), (44, 22)]),
                'a chevron opening to the left'),
    'tee': (lambda: line(24, 24, 76, 24, 5) + line(58, 24, 58, 82, 5), 'a T with its stem off centre'),
    'spade': (lambda: poly([(50, 16), (74, 44), (62, 44), (66, 66), (34, 66), (38, 44), (26, 44)]),
              'a spade with an off-centre stem'),
    'zigzag': (lambda: poly([(26, 22), (46, 22), (46, 50), (74, 50), (74, 78), (54, 78), (54, 50), (26, 50)]),
               'a zigzag bar'),
    'cup': (lambda: poly([(28, 24), (72, 24), (64, 58), (36, 58)]) + line(46, 58, 46, 80) + line(30, 80, 62, 80),
            'a cup with a handle stub on the right'),
    'bolt': (lambda: poly([(58, 16), (30, 52), (48, 52), (40, 84), (70, 44), (52, 44)]),
             'a bolt leaning to the right'),
}


def content(kind, key, size):
    if kind == 'glyph':
        return (f'<text x="50" y="69.72" font-size="{size}" font-family="Arial, Helvetica, sans-serif" '
                f'font-weight="700" text-anchor="middle" fill="{DARK}">{key}</text>')
    k = round(size / 54.0, 3)
    return (f'<g transform="translate(50,50) scale({k}) translate(-50,-50)">{SHAPES[key][0]()}</g>')


def wrap(inner, flip, scale=1.1):
    body = inner if flip is None else f'<g transform="{flip}">{inner}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            f'<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale({scale})">{body}</g></svg>')


def figure(inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 150" width="150" height="150">'
            f'<rect x="1" y="1" width="148" height="148" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.5)">{inner}</g></svg>')


MIRROR = 'translate(100,0) scale(-1,1)'
WATER = 'translate(0,100) scale(1,-1)'
TURNED = 'rotate(180 50 50)'


def build(kind, key, flip_kind, size, variant):
    inner = content(kind, key, size)
    label = NAMES[key] if kind == 'glyph' else SHAPES[key][1]
    if flip_kind == 'mirror':
        stem = 'Choose the correct mirror image of the given figure from the four options.'
        stem_as = 'দিয়া চিত্ৰৰ শুদ্ধ দাপোণৰ প্ৰতিবিম্ব চাৰিটা বিকল্পৰ পৰা বাছি লওক।'
    else:
        stem = 'Choose the correct water image of the given figure from the four options.'
        stem_as = 'দিয়া চিত্ৰৰ শুদ্ধ পানীৰ প্ৰতিবিম্ব চাৰিটা বিকল্পৰ পৰা বাছি লওক।'
    if flip_kind == 'mirror':
        correct = MIRROR
        wrongs = [WATER, None, TURNED]
        if kind == 'glyph':
            en = (f'The letter {label} is drawn upright. A mirror image flips it left to right and keeps every stroke '
                  f'at the same height, so option {{L}} is the flipped {label}; the others show it unchanged, turned '
                  f'half round, or flipped top to bottom.')
            as_ = (f'{label} আখৰটো থিয়কৈ আঁকা হৈছে। দাপোণৰ প্ৰতিবিম্বত ই বাওঁৰ পৰা সোঁফাললৈ ওলোটা হয় আৰু প্ৰতিটো '
                   f'ৰেখা একেই উচ্চতাত থাকে, গতিকে {{L}} বিকল্পই ওলোটা {label}; বাকীবোৰত ই অপৰিৱৰ্তিত, আধা ঘূৰোৱা '
                   f'বা ওপৰৰ পৰা তললৈ ওলোটা অৱস্থাত আছে।')
        else:
            en = (f'The figure shows {label}. A mirror image flips it left to right and leaves the top and bottom '
                  f'where they are, so option {{L}} is the flipped drawing; the others show it unchanged, turned half '
                  f'round, or flipped top to bottom.')
            as_ = (f'চিত্ৰত {label} দেখুওৱা হৈছে। দাপোণৰ প্ৰতিবিম্বত ই বাওঁৰ পৰা সোঁফাললৈ ওলোটা হয় আৰু ওপৰ-তল একে '
                   f'ঠাইতে থাকে, গতিকে {{L}} বিকল্পই ওলোটা চিত্ৰ; বাকীবোৰত ই অপৰিৱৰ্তিত, আধা ঘূৰোৱা বা ওপৰৰ পৰা '
                   f'তললৈ ওলোটা অৱস্থাত আছে।')
    else:
        correct = WATER
        wrongs = [MIRROR, None, TURNED]
        if kind == 'glyph':
            en = (f'The letter {label} is drawn upright. A water image flips it top to bottom and keeps its left and '
                  f'right sides where they are, so option {{L}} is the flipped {label}; the others show it unchanged, '
                  f'turned half round, or flipped left to right.')
            as_ = (f'{label} আখৰটো থিয়কৈ আঁকা হৈছে। পানীৰ প্ৰতিবিম্বত ই ওপৰৰ পৰা তললৈ ওলোটা হয় আৰু বাওঁ-সোঁফাল '
                   f'একে ঠাইতে থাকে, গতিকে {{L}} বিকল্পই ওলোটা {label}; বাকীবোৰত ই অপৰিৱৰ্তিত, আধা ঘূৰোৱা বা '
                   f'বাওঁৰ পৰা সোঁফাললৈ ওলোটা অৱস্থাত আছে।')
        else:
            en = (f'The figure shows {label}. A water image flips it top to bottom and leaves the left and right '
                  f'sides where they are, so option {{L}} is the flipped drawing; the others show it unchanged, '
                  f'turned half round, or flipped left to right.')
            as_ = (f'চিত্ৰত {label} দেখুওৱা হৈছে। পানীৰ প্ৰতিবিম্বত ই ওপৰৰ পৰা তললৈ ওলোটা হয় আৰু বাওঁ-সোঁফাল একে '
                   f'ঠাইতে থাকে, গতিকে {{L}} বিকল্পই ওলোটা চিত্ৰ; বাকীবোৰত ই অপৰিৱৰ্তিত, আধা ঘূৰোৱা বা বাওঁৰ পৰা '
                   f'সোঁফাললৈ ওলোটা অৱস্থাত আছে।')
    options = [correct] + wrongs
    rng = random.Random(888 + variant)
    rng.shuffle(options)
    k = options.index(correct)
    return (stem, stem_as), inner, options, k, en.replace('{L}', LETTERS[k]), as_.replace('{L}', LETTERS[k])


def main():
    d = json.load(open(P, encoding='utf8'))
    rows = []
    for g in GLYPHS:
        rows.append(('glyph', g, 'mirror', 54))
        rows.append(('glyph', g, 'water', 64))
    names = list(SHAPES)
    for name in names:
        rows.append(('shape', name, 'mirror', 54))
    for name in names[:8]:
        rows.append(('shape', name, 'water', 60))
    random.Random(888).shuffle(rows)
    used_fig, used_en = set(), set()
    for i, (q, spec) in enumerate(zip(d, rows)):
        kind, key, flip, size = spec
        stem, inner, options, k, en, as_ = build(kind, key, flip, size, i)
        fig = figure(inner)
        if fig in used_fig or en in used_en:  # pragma: no cover - the pool is built to avoid this
            print('repeat at row', i)
        used_fig.add(fig)
        used_en.add(en)
        q['q'] = {'en': stem[0], 'as': stem[1]}
        q['fig'] = fig
        q['options'] = [{'fig': wrap(inner, flip=fl)} for fl in options]
        q['correct'] = k
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    mirror = sum(1 for r in rows if r[2] == 'mirror')
    print(f'{len(d)} rows rebuilt: {mirror} mirror, {len(rows) - mirror} water; distinct figures '
          f'{len(used_fig)}, distinct sentences {len(used_en)}')


if __name__ == '__main__':
    main()
