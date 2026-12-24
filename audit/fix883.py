#!/usr/bin/env python3
"""Batch 883: the adre-grade-3 embedded-figures bank (117 q).

The drawing decides the answer here, and the drawing is read as a planar graph (`audit/embedfig.py`): every polygon,
rect and free line becomes a segment, segments split at their crossings, and the closed shapes are classified as
n-gons or k-point stars. What that showed:

* six rows keyed a five-pointed star while the figure's star has six points — three of them also carry a circle, which
  is the only option actually drawn, so the key moves there; the other three get a six-pointed star option, matching
  the figure;
* sixty-three rows offered a second option that is embedded as well (usually the outline shape beside the inner
  shape), which makes the question answerable two ways; each such distractor is redrawn as a shape the figure does not
  contain, so exactly one option is embedded;
* every explanation called a star a "decagon" or said nothing beyond the letter, and is rebuilt from the drawing.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
from embedfig import _prim_kind, kinds, prims

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json'
POOL = [('ngon', 3), ('ngon', 4), ('ngon', 5), ('ngon', 6), ('ngon', 8), ('ngon', 10),
        ('star', 5), ('star', 6), ('circle', 0)]
NAME = {('ngon', 3): ('triangle', 'ত্ৰিভুজ'), ('ngon', 4): ('square', 'বৰ্গ'), ('ngon', 5): ('pentagon', 'পঞ্চভুজ'),
        ('ngon', 6): ('hexagon', 'ষড়ভুজ'), ('ngon', 8): ('octagon', 'অষ্টভুজ'),
        ('ngon', 10): ('decagon', 'দশভুজ'), ('star', 5): ('five-pointed star', 'পাঁচ কোণীয়া তৰা'),
        ('star', 6): ('six-pointed star', 'ছয় কোণীয়া তৰা'), ('circle', 0): ('circle', 'বৃত্ত')}
LETTERS = 'ABCD'


def kind_name(k):
    return NAME.get(k, ('shape', 'আকৃতি'))


def shape_svg(kind, scale=1.1):
    """An option tile in the style the bank already uses."""
    if kind[0] == 'circle':
        body = f'<circle cx="50" cy="50" r="22.56" fill="none" stroke="#334155" stroke-width="2.6"/>'
    else:
        if kind[0] == 'ngon':
            n, rs = kind[1], [27.0]
        else:
            n, rs = 2 * kind[1], [27.0, 11.5]
        pts = []
        for i in range(n):
            r = rs[0] if len(rs) == 1 else rs[i % 2]
            a = -math.pi / 2 + 2 * math.pi * i / n
            pts.append(f'{50 + r * math.cos(a):.3f},{50 + r * math.sin(a):.3f}')
        body = (f'<polygon points="{" ".join(pts)}" fill="none" stroke="#334155" stroke-width="2.6" '
                f'stroke-linejoin="round"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale({scale})">{body}</g></svg>')


def opt_kind(fig):
    polys, circles, _ = prims(fig)
    if circles:
        return ('circle', 0)
    if polys:
        return _prim_kind(polys[0])
    return None


def prim_kinds(fig):
    polys, circles, _ = prims(fig)
    out = [_prim_kind(p) for p in polys]
    if circles:
        out.append(('circle', 0))
    return out


def _join(items, conj):
    items = list(items)
    if not items:
        return 'other shapes'
    if len(items) == 1:
        return items[0]
    return ', '.join(items[:-1]) + f' {conj} ' + items[-1]


def explain(kind, letter, style, outline=None, chords=0, others=()):
    en, as_ = kind_name(kind)
    o_en, o_as = kind_name(outline) if outline else (en, as_)
    missing_en = _join([kind_name(k)[0] for k in others], 'and')
    missing_as = _join([kind_name(k)[1] for k in others], 'আৰু')
    if style == 'circle':
        return ((f'The drawing is a {o_en} with a {en} drawn through it, and of the four options only {letter} is a '
                 f'{en} as well. The {missing_en} offered are not closed anywhere in this drawing, so {letter} is the '
                 f'shape embedded in the figure.'),
                (f'চিত্ৰখন এটা {o_as}ৰ মাজেৰে এটা {as_} টনা হৈছে, আৰু চাৰিটা বিকল্পৰ ভিতৰত {letter} টোৱেইহে '
                 f'{as_}। দিয়া {missing_as} এই চিত্ৰখনত ক\'তো বন্ধ নহয়, গতিকে {letter} টোৱেই চিত্ৰখনৰ ভিতৰত '
                 f'লুকাই থকা আকৃতি।'))
    if style == 'inner':
        chord_txt = 'a single chord' if chords == 1 else f'the {chords} chords'
        return ((f'The outline is a {o_en} and {chord_txt} drawn inside it '
                 f'{"close" if chords != 1 else "closes"} a {en}. Of the four options only {letter} is a {en}; the '
                 f'{missing_en} offered are not closed anywhere in this drawing, so {letter} is the shape embedded '
                 f'in the figure.'),
                (f'বাহিৰৰ আকৃতিটো এটা {o_as}, আৰু তাৰ ভিতৰত টনা {chords} টা জ্যাই এটা {as_} বন্ধ কৰে। চাৰিটা '
                 f'বিকল্পৰ ভিতৰত {letter} টোৱেইহে {as_}; দিয়া {missing_as} এই চিত্ৰখনত ক\'তো বন্ধ নহয়, গতিকে '
                 f'{letter} টোৱেই চিত্ৰখনৰ ভিতৰত লুকাই থকা আকৃতি।'))
    sides = kind[1] if kind[0] == 'ngon' else 2 * kind[1]
    return ((f'The drawing is built on a {en}: its outline has {sides} sides and nothing is closed inside it'
             + (f', the {chords} line{"s" if chords != 1 else ""} drawn inside only divide it' if chords else '')
             + f'. Of the four options only {letter} is a {en} as well; the {missing_en} offered are never closed in '
               f'this drawing, so {letter} is the shape embedded in the figure.'),
            (f'চিত্ৰখন এটা {as_}ৰ ওপৰত সজা: ইয়াৰ বাহিৰৰ ৰেখাত {sides} টা বাহু আছে আৰু ভিতৰত একো বন্ধ নহয়'
             + (f', ভিতৰত টনা {chords} টা ৰেখাই মাত্ৰ ভাগ কৰেহে' if chords else '')
             + f'। চাৰিটা বিকল্পৰ ভিতৰত {letter} টোৱেইহে {as_}; দিয়া {missing_as} এই চিত্ৰখনত কেতিয়াও বন্ধ '
               f'নহয়, গতিকে {letter} টোৱেই চিত্ৰখনৰ ভিতৰত লুকাই থকা আকৃতি।'))


def main():
    d = json.load(open(P, encoding='utf8'))
    key_moved = star_fixed = replaced = 0
    for q in d:
        closed = kinds(q['fig'])
        opts = [opt_kind(o['fig']) for o in q['options']]
        key = opts[q['correct']]
        if key not in closed:
            circles = [j for j, k in enumerate(opts) if k == ('circle', 0)]
            if ('circle', 0) in closed and circles:
                q['correct'] = circles[0]
                key_moved += 1
            elif key == ('star', 5) and ('star', 6) in closed:
                q['options'][q['correct']]['fig'] = shape_svg(('star', 6))
                opts[q['correct']] = ('star', 6)
                star_fixed += 1
        key = opts[q['correct']]
        for j, k in enumerate(opts):
            if j == q['correct'] or k not in closed:
                continue
            used = {opts[x] for x in range(4) if x != j} | closed
            fresh = next((c for c in POOL if c not in used), None)
            if fresh is None:
                continue
            q['options'][j]['fig'] = shape_svg(fresh)
            opts[j] = fresh
            replaced += 1
        prims_kinds = prim_kinds(q['fig'])
        style = 'circle' if key == ('circle', 0) and ('circle', 0) in prims_kinds else (
            'outline' if len(prims_kinds) == 1 and key == prims_kinds[0] else 'inner')
        outline = (prim_kinds(q['fig']) or [key])[0]
        others = [k for j, k in enumerate(opts) if j != q['correct'] and k not in closed]
        q['explanation'] = dict(zip(('en', 'as'), explain(key, LETTERS[q['correct']], style, outline,
                                                         len(prims(q['fig'])[2]), others)))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{key_moved} keys moved to the circle, {star_fixed} star options redrawn as six-pointed, '
          f'{replaced} embedded distractors replaced, {len(d)} explanations rebuilt')


if __name__ == '__main__':
    main()
