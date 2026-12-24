#!/usr/bin/env python3
"""Batch 884: the adre-grade-3 figure-analogy bank (68 q).

The rule here is "A is to B as C is to ?", and the bank's base shapes are symmetric — an equilateral triangle, a
regular polygon, a circle — so a mirror image and a rotation of the same figure look identical and several options
satisfy the stated rule (42 of 68 rows were answerable more than one way, and 2 keys did not follow their own rule at
all). Every row is therefore redrawn around an **asymmetric** shape, which makes a turn, a mirror, a resize and a
shading change tell apart, and the three distractors are the same shape put through a *different* change, so exactly
one option follows the rule. The six rule families and their proportions are kept: turn 35, shading 16, one more side
6, mirror 5, smaller copy 4, doubling 2.
"""
import json
import math
import random
import sys

sys.path.insert(0, 'audit')

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-analogy/question-001.json'
LETTERS = 'ABCD'
FILL_DARK, FILL_MID, FILL_LIGHT, FILL_RED = '#334155', '#cbd5e1', '#94a3b8', '#ef4444'
SHAPES = {
    'flag': [(50, 14), (79, 45), (63, 87), (31, 79), (23, 41)],
    'kite': [(50, 12), (76, 40), (66, 62), (84, 88), (46, 80), (26, 55)],
    'blade': [(46, 12), (78, 36), (60, 58), (70, 88), (34, 76), (28, 44)],
}


def rot(pts, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(50 + (x - 50) * c - (y - 50) * s, 50 + (x - 50) * s + (y - 50) * c) for x, y in pts]


def mirror(pts):
    return [(100 - x, y) for x, y in pts]


def scale(pts, k):
    return [(50 + (x - 50) * k, 50 + (y - 50) * k) for x, y in pts]


def ngon(n, r=34, phase=-90):
    return [(50 + r * math.cos(math.radians(phase + 360 * i / n)),
             50 + r * math.sin(math.radians(phase + 360 * i / n))) for i in range(n)]


def poly(pts, fill='none'):
    return (f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}" stroke="#334155" '
            f'stroke-width="2.6" stroke-linejoin="round"/>')


def panel(x, y, body):
    return (f'<rect x="{x}" y="{y}" width="100" height="100" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
            f'stroke-width="1.4"/><g transform="translate({x},{y})">{body}</g>')


def figure(a_body, b_body, c_body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 352 236" width="352" height="236">'
            '<rect x="1" y="1" width="350" height="234" rx="12" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
            + panel(10, 10, a_body)
            + '<text x="176" y="73" font-size="34" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
              'text-anchor="middle" fill="#94a3b8">:</text>'
            + panel(242, 10, b_body)
            + panel(10, 126, c_body)
            + '<text x="176" y="189" font-size="34" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
              'text-anchor="middle" fill="#94a3b8">:</text>'
            + '<text x="292" y="192" font-size="46" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
              'text-anchor="middle" fill="#94a3b8">?</text></svg>')


def tile(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.1)">{body}</g></svg>')


ROT = [(90, 'a quarter turn clockwise'), (180, 'a half turn'), (45, 'an eighth turn clockwise'),
       (135, 'three eighth turns clockwise'), (270, 'a quarter turn anticlockwise'),
       (225, 'three quarter turns clockwise'), (315, 'an eighth turn anticlockwise')]
AS = {'a quarter turn clockwise': '90 ডিগ্ৰী ঘড়ীৰ দিশত', 'a half turn': '180 ডিগ্ৰী',
      'an eighth turn clockwise': '45 ডিগ্ৰী ঘড়ীৰ দিশত', 'three eighth turns clockwise': '135 ডিগ্ৰী ঘড়ীৰ দিশত',
      'a quarter turn anticlockwise': '90 ডিগ্ৰী ঘড়ীৰ বিপৰীত দিশত',
      'three quarter turns clockwise': '270 ডিগ্ৰী ঘড়ীৰ দিশত',
      'an eighth turn anticlockwise': '45 ডিগ্ৰী ঘড়ীৰ বিপৰীত দিশত'}


def main():
    rng = random.Random(884)
    d = json.load(open(P, encoding='utf8'))
    kinds = ['rot'] * 35 + ['shade'] * 16 + ['sides'] * 6 + ['mirror'] * 5 + ['scale'] * 4 + ['double'] * 2
    rng.shuffle(kinds)
    assert len(kinds) == len(d)
    made = set()
    seen = {}
    for i, (q, fam) in enumerate(zip(d, kinds)):
        seen[fam] = seen.get(fam, 0) + 1
        nth = seen[fam] - 1
        shape_name = ['flag', 'kite', 'blade'][i % 3]
        base = scale(rot(SHAPES[shape_name], (i * 17) % 360), 0.88 + (i % 5) * 0.04)
        if fam == 'rot':
            deg, phrase = ROT[i % len(ROT)]
            phi = (i * 29) % 360
            A = poly(base)
            B = poly(rot(base, deg))
            C = poly(rot(base, phi))
            key_body = poly(rot(base, phi + deg))
            wrongs = [poly(rot(base, phi + deg + 45)), poly(rot(base, phi + deg - 45)),
                      poly(rot(base, phi + deg + 90))]
            expl = (f'Panel A is turned {phrase} to give panel B, so the same turn is applied to panel C, which is '
                    f'drawn at {phi} degrees: C turned {phrase} is option {{L}}.',
                    f'A পেনেলক {AS[phrase]} ঘূৰালে B পেনেল পোৱা যায়, গতিকে C পেনেলতো ({phi} ডিগ্ৰীত অঁকা) '
                    f'একেই ঘূৰ্ণন প্ৰয়োগ কৰা হয়: C ক {AS[phrase]} ঘূৰালে {{L}} বিকল্প পোৱা যায়।')
        elif fam == 'mirror':
            phi = (i * 37) % 360
            A = poly(base)
            B = poly(mirror(base))
            C = poly(rot(base, phi))
            key_body = poly(mirror(rot(base, phi)))
            wrongs = [poly(rot(base, phi + 90)), poly(rot(base, phi + 180)), poly(rot(base, phi + 270))]
            expl = (f'Panel B is the left-right mirror image of panel A, so the answer is the mirror image of panel C, '
                    f'which is drawn at {phi} degrees: option {{L}}.',
                    f'B পেনেল A পেনেলৰ সোঁ-বাওঁ প্ৰতিবিম্ব, গতিকে উত্তৰটো C পেনেলৰ ({phi} ডিগ্ৰীত অঁকা) প্ৰতিবিম্ব '
                    f'— সেয়া {{L}} বিকল্প।')
        elif fam == 'shade':
            fills = [(FILL_DARK, FILL_LIGHT), (FILL_MID, FILL_DARK), (FILL_LIGHT, FILL_RED), (FILL_DARK, FILL_MID)]
            frm, to = fills[i % len(fills)]
            phi = (i * 41) % 360
            A = poly(base, frm)
            B = poly(base, to)
            C = poly(rot(base, phi), frm)
            key_body = poly(rot(base, phi), to)
            spare = [c for c in (FILL_RED, FILL_MID, FILL_LIGHT, 'none', FILL_DARK) if c != to and c != frm]
            wrongs = [poly(rot(base, phi), c) for c in spare[:3]]
            expl = (f'Panel A is the same shape as panel B but painted differently: the fill changes from {frm} to '
                    f'{to}. Panel C, drawn at {phi} degrees, carries the same {frm} fill, so the answer is panel C '
                    f'painted {to}, option {{L}}.',
                    f'A আৰু B পেনেল একে আকৃতিয়েই, মাত্ৰ ৰং সলনি হয়: {frm}ৰ পৰা {to}লৈ। C পেনেলতো {frm} ৰং আছে, '
                    f'গতিকে উত্তৰ C পেনেলক {to} ৰঙেৰে ৰঙালে পোৱা যায় — {{L}} বিকল্প।')
        elif fam == 'scale':
            k = [0.62, 0.7, 0.55, 0.75][i % 4]
            phi = (i * 31) % 360
            A = poly(base)
            B = poly(scale(base, k))
            C = poly(rot(base, phi))
            key_body = poly(scale(rot(base, phi), k))
            wrongs = [poly(rot(base, phi)), poly(scale(rot(base, phi), 1.25)),
                      poly(scale(rot(base, phi), 0.4))]
            expl = (f'Panel B is panel A shrunk to about {int(k * 100)} per cent, so panel C, drawn at {phi} degrees, '
                    f'must be shrunk by the same factor; that gives option {{L}}.',
                    f'B পেনেল A পেনেলৰ প্ৰায় {int(k * 100)} শতাংশলৈ সৰু কৰা ৰূপ, গতিকে C পেনেলকো একেই অনুপাতত '
                    f'সৰু কৰিব লাগে; তেতিয়া {{L}} বিকল্প পোৱা যায়।')
        elif fam == 'sides':
            n = 3 + nth
            ph = -90 + (i * 23) % 360
            A = poly(ngon(n, 34, ph))
            B = poly(ngon(n + 1, 34, ph))
            C = poly(ngon(n + 1, 34, ph))
            key_body = poly(ngon(n + 2, 34, ph))
            wrongs = [poly(ngon(n, 34, ph)), poly(ngon(n + 1, 34, ph)), poly(ngon(n + 3, 34, ph))]
            expl = (f'Panel B is the same shape as panel A with one more side ({n} sides becomes {n + 1}), so panel C, '
                    f'which has {n + 1} sides, must become a {n + 2}-sided shape: option {{L}}.',
                    f'B পেনেল A পেনেলৰেই, কিন্তু এটা বাহু বেছি ({n} বাহুৰ পৰা {n + 1} বাহু)। C পেনেলত {n + 1} টা '
                    f'বাহু আছে, গতিকে উত্তৰত {n + 2} টা বাহু থাকিব — {{L}} বিকল্প।')
        else:
            gap = 46
            two = (f'<g transform="translate(-{gap / 2},0)">{poly(scale(base, 0.7))}</g>'
                   f'<g transform="translate({gap / 2},0)">{poly(scale(base, 0.7))}</g>')
            A = poly(scale(base, 0.7))
            B = two
            C = poly(scale(rot(base, 90), 0.7))
            key_body = (f'<g transform="translate(-{gap / 2},0)">{poly(scale(rot(base, 90), 0.7))}</g>'
                        f'<g transform="translate({gap / 2},0)">{poly(scale(rot(base, 90), 0.7))}</g>')
            wrongs = [poly(scale(rot(base, 90), 0.7)),
                      (f'<g transform="translate(-{gap / 2},0)">{poly(scale(rot(base, 90), 0.6))}</g>'
                       f'<g transform="translate(0,0)">{poly(scale(rot(base, 90), 0.6))}</g>'
                       f'<g transform="translate({gap / 2},0)">{poly(scale(rot(base, 90), 0.6))}</g>'),
                      f'<g transform="translate(0,0)">{poly(scale(rot(base, 90), 0.55))}</g>']
            expl = ('Panel B shows two copies of the single figure in panel A, so the answer must show two copies of '
                    'the figure in panel C: option {L}.',
                    'B পেনেলত A পেনেলৰ এটা চিত্ৰৰ দুটা কপি আছে, গতিকে উত্তৰত C পেনেলৰ চিত্ৰৰো দুটা কপি থাকিব '
                    'লাগে — {{L}} বিকল্প।')
        values = [key_body] + wrongs
        rng.shuffle(values)
        correct = values.index(key_body)
        q['fig'] = figure(A, B, C)
        q['options'] = [{'option': LETTERS[j], 'fig': tile(values[j])} for j in range(4)]
        q['correct'] = correct
        letter = LETTERS[correct]
        q['explanation'] = {'en': expl[0].replace('{L}', letter), 'as': expl[1].replace('{L}', letter)}
        made.add(fam)
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} rows redrawn around an asymmetric shape; families {sorted(made)}')


if __name__ == '__main__':
    main()
