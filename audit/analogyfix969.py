#!/usr/bin/env python3
"""Batch 969: rewrite the explanations of the figure analogy bank from the drawings.

Each row is described in the order the solver sees it: what A is, what B is, the rule that the two
share, what C is, and which option continues the rule. The three wrong options are named too, each
with the reason it breaks the rule. Figure options carry no text, so the description does the work:
the container, its number of sides or its size, the shading, and where the dot sits.
"""
import json
import math

import render
from analogy969 import (P, elements, figure, kind_of, sides_of, size_of, dot_uv, angles,
                        split_picture, rule_family)

NAMES = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'),
         6: ('hexagon', 'ষড়ভুজ')}


def zone_words(u, v, out):
    hx = 'left' if u < -0.35 else ('right' if u > 0.35 else 'centre')
    vy = 'top' if v < -0.35 else ('bottom' if v > 0.35 else 'middle')
    hxas = 'বাওঁ' if u < -0.35 else ('সোঁ' if u > 0.35 else 'মাজ')
    vyas = 'ওপৰ' if v < -0.35 else ('তল' if v > 0.35 else 'মাজ')
    if out:
        return ('outside at the %s %s' % (vy, hx), 'বাহিৰত %s %s কোণত' % (vyas, hxas))
    if hx == 'centre' and vy == 'middle':
        return ('at the centre', 'মাজত')
    return ('inside at the %s %s' % (vy, hx), 'ভিতৰত %s %s কোণত' % (vyas, hxas))


def describe(fig):
    """A short English and Assamese label for one figure."""
    if not fig['shapes']:
        ang = angles(fig)
        n = len(ang)
        return ('a figure of %d stroke%s pointing at %s degrees'
                % (n, '' if n == 1 else 's', ', '.join(str(x) for x in ang)),
                '%d ৰেখাৰ চিত্ৰ, %s ডিগ্ৰীত' % (n, ', '.join(str(x) for x in ang)))
    kind = kind_of(fig)
    if kind == 'circle':
        base_en, base_as = 'a circle', 'এটা বৃত্ত'
    else:
        base_en, base_as = NAMES.get(sides_of(fig), ('a %d sided shape' % sides_of(fig),
                                                     '%d বাহুৰ চিত্ৰ' % sides_of(fig)))
        base_en, base_as = 'a ' + base_en, 'এটা ' + base_as
    bits_en, bits_as = [base_en], [base_as]
    if size_of(fig) > 60:
        bits_en.append('drawn large')
        bits_as.append('ডাঙৰকৈ আঁকা')
    if fig['shapes'][0][2]:
        bits_en.append('filled in')
        bits_as.append('ভৰাই ৰখা')
    if len(fig['shapes']) > 1:
        bits_en.append('with a smaller copy inside')
        bits_as.append('ভিতৰত সৰু প্ৰতিলিপিৰ সৈতে')
    if fig['halves']:
        a, b = fig['halves'][0]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360
        side = {(0): ('right', 'সোঁ'), (90): ('bottom', 'তল'),
                (180): ('left', 'বাওঁ'), (270): ('top', 'ওপৰ')}.get(
                    min((0, 90, 180, 270), key=lambda k: min(abs(ang - k), 360 - abs(ang - k))))
        bits_en.append('with the %s half shaded' % side[0])
        bits_as.append('%s আধা ৰঙিন' % side[1])
    for d in fig['dots']:
        zw = zone_words(*dot_uv(d[:2], fig))
        bits_en.append('with a dot %s' % zw[0])
        bits_as.append('যাৰ এটা বিন্দু %s' % zw[1])
    head, rest = bits_en[0], bits_en[1:]
    head_as, rest_as = bits_as[0], bits_as[1:]
    return (head + ''.join(', ' + x for x in rest), head_as + ''.join(', ' + x for x in rest_as))


RULE = {
    'turn': ('turning the figure 90 degrees clockwise', 'চিত্ৰটো 90 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰোৱা'),
    'turn180': ('turning the figure 180 degrees', 'চিত্ৰটো 180 ডিগ্ৰী ঘূৰোৱা'),
}


def rule_sentence(fam, text):
    kind, arg = fam
    t = text.lower()
    if kind == 'turn':
        if arg == 90:
            return ('turning the figure 90 degrees clockwise', 'চিত্ৰটো 90 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰোৱা')
        if arg == -90:
            return ('turning the figure 90 degrees anticlockwise', 'চিত্ৰটো 90 ডিগ্ৰী ঘড়ীৰ বিপৰীত দিশত ঘূৰোৱা')
        return ('turning the figure 180 degrees', 'চিত্ৰটো 180 ডিগ্ৰী ঘূৰোৱা')
    if kind == 'mirror':
        if arg == 'u':
            return ('mirroring the dot in the left-right axis', 'বিন্দুটো বাওঁ-সোঁ অক্ষত প্ৰতিবিম্ব কৰা')
        return ('mirroring the dot in the top-bottom axis', 'বিন্দুটো ওপৰ-তল অক্ষত প্ৰতিবিম্ব কৰা')
    if kind == 'sides':
        if arg == 1:
            return ('adding one side to the figure', 'চিত্ৰত এটা বাহু যোগ কৰা')
        return ('removing one side from the figure', 'চিত্ৰৰ পৰা এটা বাহু বাদ দিয়া')
    if kind == 'shade':
        return ('reversing the shading, filled to empty', 'ৰং ওলোটা কৰা, ভৰা পৰা ৰঙহীনলৈ')
    if kind == 'bigger':
        return ('drawing the same shape larger', 'একে আকৃতি ডাঙৰকৈ আঁকা')
    if kind == 'adddot':
        return ('adding one dot inside the figure', 'চিত্ৰৰ ভিতৰত এটা বিন্দু যোগ কৰা')
    if kind == 'dotout':
        return ('moving the dot from inside to outside', 'বিন্দুটো ভিতৰৰ পৰা বাহিৰলৈ লৈ যোৱা')
    if kind in ('lines', 'spokes'):
        return ('adding one more stroke to the figure', 'চিত্ৰত আৰু এটা ৰেখা যোগ কৰা')
    if kind == 'inner':
        return ('adding a smaller copy of the same shape inside', 'একে আকৃতিৰ সৰু প্ৰতিলিপি ভিতৰত যোগ কৰা')
    if kind == 'half':
        return ('turning the shaded half 90 degrees clockwise', 'ৰঙিন আধাটো 90 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰোৱা')
    return ('the rule the pair shows', 'যোৰটোৱে দেখুওৱা নিয়ম')


def main():
    qs = json.load(open(P, encoding='utf8'))
    rules = {k: tuple(v) for k, v in json.load(
        open('audit/analogy969-rules.json', encoding='utf8')).items()}
    for i, q in enumerate(qs):
        pic = split_picture(q['fig'])
        fam = rules[str(i)]
        rule_en, rule_as = rule_sentence(fam, '')
        key = q['options'][q['correct']]
        kf = figure(elements(key['fig']))
        da, db, dc, dk = (describe(pic['A']), describe(pic['B']), describe(pic['C']),
                          describe(kf))
        wrong = []
        for j, o in enumerate(q['options']):
            if j != q['correct']:
                wrong.append(describe(figure(elements(o['fig']))))
        en = ('A is %s and B is %s, so the pair shows %s. The stem figure C is %s, and %s gives '
              'exactly option %s, %s. The other three cannot follow the rule: %s, %s, and %s each '
              'break it. Check: %s continues the rule of the pair.'
              % (da[0], db[0], rule_en, dc[0], rule_en, key['option'], dk[0],
                 wrong[0][0], wrong[1][0], wrong[2][0], dk[0]))
        asm = ('A হৈছে %s আৰু B হৈছে %s, গতিকে যোৰটোৱে %s দেখুৱায়। মূল চিত্ৰ C হৈছে %s, আৰু %s কৰিলে '
               'ঠিক %s নম্বৰ বিকল্প পোৱা যায়, যিটো %s। বাকী তিনিটা নিয়ম মানি চলিব নোৱাৰে: %s, %s আৰু '
               '%s প্ৰতিটোৱে নিয়ম ভাঙে। পৰীক্ষা: %s যোৰটোৰ নিয়ম আগবঢ়াই লৈ যায়।'
               % (da[1], db[1], rule_as, dc[1], rule_as, key['option'], dk[1],
                  wrong[0][1], wrong[1][1], wrong[2][1], dk[1]))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(P, qs)
    print('rewrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
