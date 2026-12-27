"""Batch 1130: write both explanations for the embedded-figure rows.

The key of every row is checked geometrically by audit/geom1130.py: only the key option closes on
lines that are drawn. Row 12 carried a second pentagon that also fitted, and that option now holds
an octagon which no line of the drawing can close. The lines that carry the key figure are named in
the explanation, so each row says something only true of itself.
"""
import collections
import json
import sys

sys.path.insert(0, 'audit')
import desc1130 as D  # noqa: E402
import geom1130 as G  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json'
SHAPE = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('four-sided figure', 'চতুৰ্ভুজ'), 5: ('pentagon', 'পঞ্চভুজ'),
         6: ('hexagon', 'ষড়ভুজ'), 10: ('ten-sided figure', 'দশভুজ'), 12: ('twelve-sided figure', 'দ্বাদশভুজ')}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        segs = G.segments(q['fig'])
        lines = len(segs)
        verts = len(G.poly_edges(q['options'][key]['fig']))
        shape_en, shape_as = SHAPE[verts]
        L = 'ABCD'[key]
        used = D.match(q['options'][key]['fig'], segs)
        if not used:
            raise SystemExit('row %d: the key does not close on the drawing' % i)
        comp = collections.Counter()
        for (x1, y1), (x2, y2) in segs:
            dx, dy = abs(x2 - x1), abs(y2 - y1)
            comp['h' if dx > 3 * dy else 'v' if dy > 3 * dx else 's'] += 1
        en_list = D.join([D.describe(s, 'en') for s in used], 'en')
        as_list = D.join([D.describe(s, 'as') for s in used], 'as')
        q['explanation'] = {
            'en': ("The drawing has %d straight lines, %d horizontal, %d vertical and %d sloping; the %s in option %s closes on "
                   "%s, so it is the figure already drawn inside it. No other option closes on those lines. Check: 'the %s in "
                   "option %s is already drawn inside the figure'."
                   % (lines, comp['h'], comp['v'], comp['s'], shape_en, L, en_list, shape_en, L)),
            'as': ("চিত্ৰখনত %d টা সৰলৰেখা আছে: %d টা আনুভূমিক, %d টা উলম্ব আৰু %d টা হেলনীয়া; বিকল্প %s ৰ %s টো %s ৰ ওপৰত "
                   "মূৰে-মূৰে পৰে, গতীয়ে ই চিত্ৰখনত আগতে অঁকা হৈ আছে। আন কোনো বিকল্প সেই ৰেখাবোৰৰ ওপৰত বন্ধ নহয়। পৰীক্ষা: "
                   "'বিকল্প %s ৰ %s চিত্ৰখনৰ ভিতৰত আঁকি আছে'।"
                   % (lines, comp['h'], comp['v'], comp['s'], L, shape_as, as_list, L, shape_as)),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
