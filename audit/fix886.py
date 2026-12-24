#!/usr/bin/env python3
"""Batch 886: the adre-grade-3 figure-matrix bank (66 q).

Seven of the sixty-six questions drew an empty matrix — eight blank cells and four blank options — and twenty-two rows
offered the same figure more than once among the options, so more than one option answered the rule. Every row is
rebuilt from its own rule family with a filled matrix, four distinct options and exactly one that follows the rule.
The family proportions are kept (turn 14, dots up 8, grows 8, checkerboard 8, dots = row + column + 1 6, dots down 6,
column shape with dots down 5, more figures 4, shaded row with three dots 4, one more side per column 2, pentagon
column with shaded row 1) and each row carries its own shape, count and wording so no two rows pose the same puzzle.
"""
import json
import math
import random

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-matrix/question-001.json'
LETTERS = 'ABCD'
DARK, RED = '#334155', '#ef4444'
FLAG = [(50, 14), (79, 45), (63, 87), (31, 79), (23, 41)]
ARROW = [(50, 12), (82, 50), (62, 50), (62, 88), (38, 88), (38, 50), (18, 50)]
TURNERS = [('flag', 'পতাকা', FLAG), ('arrow', 'কাঁড়', ARROW)]
TURNS = [30, 45, 60, 75, 90, 105, 135, 150]
CARRIERS = [('circle', 'বৃত্ত'), ('triangle', 'ত্ৰিভুজ'), ('square', 'বৰ্গ'), ('pentagon', 'পঞ্চভুজ'),
            ('hexagon', 'ষড়ভুজ'), ('heptagon', 'সপ্তভুজ'), ('octagon', 'অষ্টভুজ')]
SIDES = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8}


def rot(pts, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(50 + (x - 50) * c - (y - 50) * s, 50 + (x - 50) * s + (y - 50) * c) for x, y in pts]


def scaled(pts, k):
    return [(50 + (x - 50) * k, 50 + (y - 50) * k) for x, y in pts]


def ngon(n, r=30, phase=-90):
    return [(50 + r * math.cos(math.radians(phase + 360 * i / n)),
             50 + r * math.sin(math.radians(phase + 360 * i / n))) for i in range(n)]


def poly(pts, fill='none'):
    return (f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}" stroke="{DARK}" '
            f'stroke-width="2.6" stroke-linejoin="round"/>')


def circle(r, fill='none'):
    return f'<circle cx="50" cy="50" r="{r:.2f}" fill="{fill}" stroke="{DARK}" stroke-width="2.6"/>'


def shape(kind, r=30, fill='none', phase=-90, scale=1.0):
    if kind == 'circle':
        return circle(r * scale, fill)
    return poly(scaled(ngon(SIDES[kind], r, phase), scale), fill)


def dots(n, rad=15, r=4.2):
    return ''.join(f'<circle cx="{50 + rad * math.cos(math.radians(-90 + 360 * k / max(n, 1))):.2f}" '
                   f'cy="{50 + rad * math.sin(math.radians(-90 + 360 * k / max(n, 1))):.2f}" r="{r}" fill="{RED}"/>'
                   for k in range(n))


def cell(x, y, body):
    return (f'<rect x="{x}" y="{y}" width="92" height="92" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
            f'stroke-width="1.4"/><g transform="translate({x},{y}) scale(0.92)">{body}</g>')


def figure(bodies):
    xs = [(10, 10), (114, 10), (218, 10), (10, 114), (114, 114), (218, 114), (10, 218), (114, 218)]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" width="320" height="320">'
             '<rect x="1" y="1" width="318" height="318" rx="12" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>']
    parts += [cell(x, y, body) for (x, y), body in zip(xs, bodies)]
    parts.append('<rect x="218" y="218" width="92" height="92" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
                 'stroke-width="1.4"/><text x="264" y="284" font-size="42" font-family="Arial, Helvetica, sans-serif" '
                 'font-weight="700" text-anchor="middle" fill="#94a3b8">?</text></svg>')
    return ''.join(parts)


def tile(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.1)">{body}</g></svg>')


def build(fam, i, j, v=0):
    """Cells in row-major order with the bottom-right left out, the correct option, three wrong ones, two sentences."""
    if fam == 'rot':
        turn = TURNS[j % len(TURNS)]
        tname, tas, tpts = TURNERS[(j + v) % len(TURNERS)]
        start = (i * 17 + 15 * v) % 360
        base = rot(tpts, start)
        bodies = [poly(rot(base, c * turn)) for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        correct = poly(rot(base, 2 * turn))
        wrongs = [poly(rot(base, 0)), poly(rot(base, turn)), poly(rot(base, 3 * turn))]
        en = (f'Starting from the {tname} turned {start} degrees, every row turns it {turn} degrees clockwise at each '
              f'step, so the missing cell holds the {tname} turned {start + 2 * turn} degrees: option {{L}}.')
        as_ = (f'{start} ডিগ্ৰীত থকা {tas}ৰ পৰা আৰম্ভ কৰি প্ৰতিটো শাৰীত প্ৰতি খোজত {turn} ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে, '
               f'গতিকে অনুপস্থিত খোপাত {start + 2 * turn} ডিগ্ৰীত ঘূৰোৱা {tas}টো থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    name, as_name = CARRIERS[(i + j + v) % len(CARRIERS)]
    if fam in ('dotsup', 'dotsdown', 'rc'):
        rad = (15, 17, 19)[(j + v) % 3]
        if fam == 'dotsup':
            start = 1 + j % 2
            counts = [start + c for c in range(3)]
            en = (f'In every row the number of dots inside the {name} goes up by one from left to right '
                  f'({counts[0]}, {counts[1]}, {counts[2]}), so the missing cell holds {counts[2]} dots: '
                  f'option {{L}}.')
            as_ = (f'প্ৰতিটো শাৰীত {as_name}টোৰ ভিতৰৰ বিন্দু বাওঁফালৰ পৰা সোঁফাললৈ এটাকৈ বাঢ়ে '
                   f'({counts[0]}, {counts[1]}, {counts[2]}), গতিকে অনুপস্থিত খোপাত {counts[2]} টা বিন্দু থাকিব '
                   f'— {{L}} বিকল্প।')
        elif fam == 'dotsdown':
            start = 3 + j % 2
            counts = [start - c for c in range(3)]
            en = (f'In every row the number of dots inside the {name} goes down by one from left to right '
                  f'({counts[0]}, {counts[1]}, {counts[2]}), so the missing cell holds {counts[2]} dot: '
                  f'option {{L}}.')
            as_ = (f'প্ৰতিটো শাৰীত {as_name}টোৰ বিন্দু বাওঁফালৰ পৰা সোঁফাললৈ এটাকৈ কমে '
                   f'({counts[0]}, {counts[1]}, {counts[2]}), গতিকে অনুপস্থিত খোপাত {counts[2]} টা বিন্দু থাকিব '
                   f'— {{L}} বিকল্প।')
        else:
            counts = None
            en = (f'The number of dots inside the {name} is one more than the row number plus the column number, so '
                  f'the missing cell, at row 3 column 3, holds five dots: option {{L}}.')
            as_ = (f'{as_name}টোৰ বিন্দুৰ সংখ্যা শাৰী আৰু স্তম্ভৰ সংখ্যাৰ যোগফলতকৈ এটা বেছি, গতিকে তৃতীয় শাৰী '
                   f'তৃতীয় স্তম্ভৰ খোপাত পাঁচ টা বিন্দু থাকিব — {{L}} বিকল্প।')
        bodies = []
        for r in range(3):
            for c in range(3):
                if (r, c) == (2, 2):
                    continue
                n = counts[c] if counts else r + c + 1
                bodies.append(shape(name) + dots(n, rad))
        want = counts[2] if counts else 5
        others = [n for n in (want - 1, want + 1, want + 2, want + 3) if n > 0][:3]
        correct = shape(name) + dots(want, rad)
        wrongs = [shape(name) + dots(n, rad) for n in others]
        return bodies, correct, wrongs, en, as_
    if fam == 'grow':
        sizes = [0.55, 0.78, 1.0] if j % 2 == 0 else [0.5, 0.72, 0.95]
        bodies = [shape(name, scale=sizes[c]) for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        correct = shape(name, scale=sizes[2])
        wrongs = [shape(name, scale=sizes[0]), shape(name, scale=sizes[1]),
                  shape(name, scale=round(sizes[2] * 1.15, 2))]
        en = (f'In every row the {name} grows larger from left to right, so the missing cell holds the largest '
              f'version of the shape: option {{L}}.')
        as_ = (f'প্ৰতিটো শাৰীত {as_name}টো বাওঁফালৰ পৰা সোঁফাললৈ ডাঙৰ হয়, গতিকে অনুপস্থিত খোপাত আটাইতকৈ ডাঙৰ '
               f'আকৃতিটো থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'checker':
        flip = j % 2
        bodies = [shape(name, fill=DARK if (r + c + flip) % 2 == 0 else 'none')
                  for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        want_dark = (2 + 2 + flip) % 2 == 0
        correct = shape(name, fill=DARK if want_dark else 'none')
        other = 'none' if want_dark else DARK
        wrongs = [shape(name, fill=other), shape(name, fill=other, scale=0.75),
                  shape(name, fill=other, scale=1.2)]
        en = (f'The {name} is shaded on a checkerboard pattern, and the missing cell sits on an even row-plus-column '
              f'sum, so it must be shaded: option {{L}}.')
        as_ = (f'{as_name}টো চেকাৰবৰ্ডৰ দৰে পালি-পালি ৰঙিন হয়, আৰু অনুপস্থিত খোপাৰ শাৰী আৰু স্তম্ভৰ যোগফল যুগ্ম, '
               f'গতিকে সেইটো ৰঙিন হ\'ব লাগে — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'colshape':
        names = [CARRIERS[(i + 2 * v + c) % len(CARRIERS)] for c in range(3)]
        start = 1 + j % 2
        bodies = [shape(names[c][0]) + dots(start + r) for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        correct = shape(names[2][0]) + dots(start + 2)
        wrongs = [shape(names[2][0]) + dots(start + 1), shape(names[2][0]) + dots(start + 3),
                  shape(names[0][0]) + dots(start + 2)]
        en = (f'Each column keeps its own shape — {names[0][0]}, {names[1][0]}, {names[2][0]} — and the dots go up by '
              f'one down every row, so the missing cell is a {names[2][0]} with {start + 2} dots: option {{L}}.')
        as_ = (f'প্ৰতিটো স্তম্ভই নিজৰ আকৃতি ৰাখে — {names[0][1]}, {names[1][1]}, {names[2][1]} — আৰু প্ৰতিটো শাৰীত '
               f'তললৈ বিন্দু এটাকৈ বাঢ়ে, গতিকে অনুপস্থিত খোপাত {start + 2} বিন্দুৰ {names[2][1]} থাকিব — '
               f'{{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'morefig':
        size = [0.5, 0.62, 0.72][(j + v) % 3]
        phase = -90 + 30 * ((j + v) % 3)

        def many(n, span=18):
            return ''.join(f'<g transform="translate({(k - (n - 1) / 2) * span:.2f},0)">'
                           f'{poly(scaled(ngon(SIDES[name], 30, phase), size))}</g>' for k in range(n))

        bodies = [many(c + 1) for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        correct = many(3)
        wrongs = [many(1), many(2), many(4)]
        en = (f'In every row the number of small {name}s goes up by one from left to right (1, 2, 3), so the missing '
              f'cell holds three of them: option {{L}}.')
        as_ = (f'প্ৰতিটো শাৰীত সৰু {as_name}ৰ সংখ্যা বাওঁফালৰ পৰা সোঁফাললৈ এটাকৈ বাঢ়ে (1, 2, 3), গতিকে অনুপস্থিত '
               f'খোপাত তিনি টা থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'rowcol':
        bodies = []
        for r in range(3):
            for c in range(3):
                if (r, c) == (2, 2):
                    continue
                bodies.append(shape(name, fill=DARK if r == 2 else 'none') + (dots(3) if c == 2 else ''))
        correct = shape(name, fill=DARK) + dots(3)
        wrongs = [shape(name, fill='none') + dots(3), shape(name, fill=DARK) + dots(2),
                  shape(name, fill='none') + dots(1)]
        en = (f'The third row of {name}s is always shaded and the third column always carries three dots, so the '
              f'missing cell is a shaded {name} with three dots: option {{L}}.')
        as_ = (f'তৃতীয় শাৰীৰ {as_name} সদায় ৰঙিন আৰু তৃতীয় স্তম্ভত সদায় তিনি টা বিন্দু থাকে, গতিকে অনুপস্থিত '
               f'খোপাত তিনি বিন্দুৰ ৰঙিন {as_name} থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'sides':
        first = 3 + (j + v) % 3
        names = [CARRIERS[(first - 3 + c) % len(CARRIERS)] for c in range(3)]
        bodies = [shape(names[c][0]) for r in range(3) for c in range(3) if (r, c) != (2, 2)]
        correct = shape(names[2][0])
        wrongs = [shape(names[0][0]), shape(names[1][0]), shape(CARRIERS[(first + 3) % len(CARRIERS)][0])]
        en = (f'Every column holds a shape with one more side than the column before it — {names[0][0]}, '
              f'{names[1][0]}, {names[2][0]} — so the missing cell is a {names[2][0]}: option {{L}}.')
        as_ = (f'প্ৰতিটো স্তম্ভত আগৰ স্তম্ভতকৈ এটা বাহু বেছি থকা আকৃতি থাকে — {names[0][1]}, {names[1][1]}, '
               f'{names[2][1]} — গতিকে অনুপস্থিত খোপাত {names[2][1]} থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    # pent: a pentagon column over a shaded bottom row
    bodies = []
    for r in range(3):
        for c in range(3):
            if (r, c) == (2, 2):
                continue
            body = shape(name) if c == 2 else shape('square')
            bodies.append(body.replace('fill="none"', f'fill="{DARK}"') if r == 2 else body)
    correct = shape(name, fill=DARK)
    spare = next(c[0] for c in CARRIERS if c[0] not in (name, 'square'))
    wrongs = [shape(name, fill='none'), shape('square', fill=DARK), shape(spare, fill=DARK)]
    en = (f'The third column always holds a {name} and the third row is always shaded, so the missing cell is a '
          f'shaded {name}: option {{L}}.')
    as_ = (f'তৃতীয় স্তম্ভত সদায় {as_name} থাকে আৰু তৃতীয় শাৰী সদায় ৰঙিন, গতিকে অনুপস্থিত খোপাত ৰঙিন '
           f'{as_name} থাকিব — {{L}} বিকল্প।')
    return bodies, correct, wrongs, en, as_


def main():
    rng = random.Random(886)
    d = json.load(open(P, encoding='utf8'))
    fams = (['rot'] * 14 + ['dotsup'] * 8 + ['grow'] * 8 + ['checker'] * 8 + ['rc'] * 6 + ['dotsdown'] * 6
            + ['colshape'] * 5 + ['morefig'] * 4 + ['rowcol'] * 4 + ['sides'] * 2 + ['pent'] * 1)
    rng.shuffle(fams)
    counts, used_fig, used_en, used_as = {}, set(), set(), set()
    for i, (q, fam) in enumerate(zip(d, fams)):
        j = counts.get(fam, 0)
        counts[fam] = j + 1
        for v in range(40):
            bodies, correct, wrongs, en, as_ = build(fam, i, j, v)
            values = [correct] + wrongs
            rng2 = random.Random(886 + i)
            rng2.shuffle(values)
            k = values.index(correct)
            fig = figure(bodies)
            text_en, text_as = en.replace('{L}', LETTERS[k]), as_.replace('{L}', LETTERS[k])
            if fig in used_fig or text_en in used_en or text_as in used_as:
                continue
            break
        used_fig.add(fig)
        used_en.add(text_en)
        used_as.add(text_as)
        q['fig'] = fig
        q['options'] = [{'fig': tile(x)} for x in values]
        q['correct'] = k
        q['explanation'] = {'en': text_en, 'as': text_as}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} matrices rebuilt; per family {counts}')


if __name__ == '__main__':
    main()
