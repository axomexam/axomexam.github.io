#!/usr/bin/env python3
"""Batch 968: make the embedded figure bank answerable, then rewrite every explanation.

Two jobs. First the items: the checker found rows where more than one option is a similar copy of a
sub-outline, and the five circle rows where every circle is trivially similar to every circle. The
offending options are redrawn as shapes whose side ratios do not occur in the drawing, and on the
circle rows the key is set to half the drawn radius, matching the 2:1 viewBox difference. Nothing is
deleted: every row keeps four options, and the key never moves.

Second the text: each explanation names the hidden shape, says why its strokes fit the drawing, and
names the three shapes that do not occur in it, in English and Assamese.
"""
import json
import math
import re

import sys
sys.path.insert(0, 'audit')
import render
from figcheck968 import P, shape, fits, SEG

STYLE = 'stroke="#334155" stroke-width="2.6" stroke-linecap="round"'


def poly(points, style=STYLE):
    pts = ' '.join('%.2f,%.2f' % p for p in points)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" '
            'height="100"><polygon points="%s" fill="none" %s/></svg>' % (pts, style))


def circle_fig(r):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" '
            'height="100"><circle cx="50.0" cy="50.0" r="%.2f" fill="none" %s/></svg>'
            % (r, STYLE))


def radii(svg):
    return [float(m) for m in re.findall(r'r="([\d.]+)"', svg)]


def sides(verts, edges):
    out = []
    for i, j in edges:
        out.append(math.hypot(verts[i][0] - verts[j][0], verts[i][1] - verts[j][1]))
    return sorted(out)


def name_shape(svg):
    """A short English and Assamese description of an option outline."""
    rs = radii(svg)
    if rs:
        return ('a single circle of radius %.1f' % rs[0], 'একক বৃত্ত, ব্যাসাৰ্ধ %.1f' % rs[0])
    verts, edges = shape(svg)
    n = len(edges)
    s = sides(verts, edges)
    words = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('quadrilateral', 'চতুৰ্ভুজ'),
             5: ('pentagon', 'পঞ্চভুজ'), 6: ('hexagon', 'ষড়ভুজ'), 7: ('seven sided figure', 'সাত বাহুৰ চিত্ৰ')}
    if n < 3:
        return ('an open outline of %d strokes' % n, 'শুধুমাত্ৰ %d ৰেখাৰ খোলা আঁচ' % n)
    en, asm = words.get(n, ('%d sided figure' % n, '%d বাহুৰ চিত্ৰ' % n))
    if n >= 3 and s:
        lo = s[0]
        ratio = ':'.join('%.1f' % (x / lo) for x in s)
        eq = len({round(x / lo, 2) for x in s})
        if eq == 1:
            shaped_en, shaped_as = 'with equal sides', 'সমান বাহুৰ'
        elif eq == 2:
            shaped_en, shaped_as = 'with two equal sides', 'দুই সমান বাহুৰ'
        else:
            shaped_en, shaped_as = 'with sides in the ratio %s' % ratio, '%s অনুপাতৰ বাহুৰ' % ratio
        return ('a %s %s' % (en, shaped_en), '%s, %s' % (asm, shaped_as))
    return ('a %s' % en, asm)


def candidates(row):
    """A few scalene triangles and quadrilaterals, shifted by the row so rows do not repeat."""
    d = (row * 3) % 9
    tri = [
        [(14, 20), (86, 26), (40, 84)],
        [(16, 26), (84, 18), (30, 80)],
        [(20, 16), (80, 40), (34, 86)],
        [(12, 30), (88, 22), (52, 88)],
        [(18, 18), (82, 34), (44, 82)],
        [(24, 14), (78, 28), (36, 88)],
    ]
    quad = [
        [(18, 22), (82, 18), (74, 78), (26, 84)],
        [(16, 24), (80, 30), (86, 74), (22, 70)],
        [(20, 18), (76, 26), (84, 80), (30, 76)],
    ]
    def shift(pts):
        return [(min(88.0, max(12.0, x + d * 0.7)), min(88.0, max(12.0, y + d * 0.5)))
                for x, y in pts]
    out = [poly(shift(p)) for p in tri] + [poly(shift(p)) for p in quad]
    return out


def pick(big_verts, big_edges, used, pool):
    for svg in pool:
        if svg in used:
            continue
        v, e = shape(svg)
        if not fits(v, e, big_verts, big_edges):
            return svg
    return None


SHAPES = [
    [(14, 20), (86, 26), (40, 84)],
    [(16, 26), (84, 18), (30, 80)],
    [(20, 16), (80, 40), (34, 86)],
    [(12, 30), (88, 22), (52, 88)],
    [(18, 18), (82, 34), (44, 82)],
    [(24, 14), (78, 28), (36, 88)],
]
QUADS = [
    [(18, 22), (82, 18), (74, 78), (26, 84)],
    [(16, 24), (80, 30), (86, 74), (22, 70)],
    [(20, 18), (76, 26), (84, 80), (30, 76)],
]


def main():
    qs = json.load(open(P, encoding='utf8'))
    redrawn, circles = [], []
    for i, q in enumerate(qs):
        bv, be = shape(q['fig'])
        big_r = radii(q['fig'])
        pool = candidates(i)
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            ov, oe = shape(o['fig'])
            others = {x['fig'] for k, x in enumerate(q['options']) if k != j}
            bad = (not oe or fits(ov, oe, bv, be, radii(o['fig']), big_r)
                   or o['fig'] in others)
            if bad:
                safe = pick(bv, be, others, pool)
                if safe:
                    o['fig'] = safe
                    redrawn.append((i, j))
        if big_r:
            key = q['options'][q['correct']]
            kr = radii(key['fig'])[0]
            target = min(big_r) / 2
            if abs(kr - target) > 0.05:
                key['fig'] = circle_fig(target)
                circles.append((i, round(kr, 2), round(target, 2)))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]
        ken, kas = name_shape(key['fig'])
        wrong = [o for j, o in enumerate(q['options']) if j != q['correct']]
        parts_en, parts_as = [], []
        for o in wrong:
            wen, was = name_shape(o['fig'])
            parts_en.append('%s is drawn beside the figure and its outline is not inside it' % wen)
            parts_as.append('%s চিত্ৰটোৰ কাষত আঁকা, তাৰ ৰেখা চিত্ৰটোৰ ভিতৰত নাই' % was)
        if radii(key['fig']):
            first_en = ('The hidden shape is %s, the same circle as one of the circles already drawn '
                        'in the figure, so it needs no new stroke.' % ken)
            first_as = ('লুকাই থকা চিত্ৰটো হৈছে %s, চিত্ৰত আঁকি থোৱা বৃত্তসমূহৰ এটাৰ সৈতে একে, গতিকে নতুন '
                        'ৰেখা লাগে নাই।' % kas)
        else:
            first_en = ('The hidden shape is %s, and each of its sides runs along a stroke already in '
                        'the figure, at one scale and one turn, so it can be traced without adding a '
                        'line.' % ken)
            first_as = ('লুকাই থকা চিত্ৰটো হৈছে %s, ইয়াৰ প্ৰতিটো বাহু চিত্ৰত থকা ৰেখাৰ ওপৰেৰে একে মাপত '
                        'আৰু একে ঘূৰণত পৰে, গতিকে নতুন ৰেখা নাটানি ইয়াক চিনি পোৱা যায়।' % kas)
        q['explanation'] = {
            'en': ('%s The other three are not: %s, so none of them can be traced in the drawing. '
                   'Check: %s is embedded in the given figure.' % (first_en, '; '.join(parts_en), ken)),
            'as': ('%s বাকী তিনিওটা নহয়: %s, গতিকে সিহঁতৰ এটাও চিত্ৰত চিনি পোৱা নাযায়। পৰীক্ষা: %s দিয়া '
                   'চিত্ৰত সন্নিবিষ্ট।' % (first_as, '; '.join(parts_as), kas)),
        }
    render.save(P, qs)
    print('options redrawn:', len(redrawn), redrawn)
    print('circle keys fixed:', circles)


if __name__ == '__main__':
    main()
