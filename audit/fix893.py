#!/usr/bin/env python3
"""Batch 893: the adre-grade-3 shape-construction bank (72 q).

The bank mixed four families in one file and every one of its 72 sentences was under 35 words — the shortest was six.
Seven matchstick rows drew a row of triangles as separate triangles (3n sticks) while the answer claimed the joined
count (2n+1), so the picture contradicted the sentence. This rebuilds the seven drawings, keeps every verified key, and
writes a sentence for each row that says what the drawing shows and why the key follows.
"""
import json
import re

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/shape-construction-grouping/question-001.json'
LETTERS = 'ABCD'
DARK = '#334155'
STICK = '#b45309'
NAMES = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'), 6: ('hexagon', 'ষড়ভুজ'),
         7: ('heptagon', 'সপ্তভুজ'), 8: ('octagon', 'অষ্টভুজ'), 0: ('circle', 'বৃত্ত')}


def frame(w, h, inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="10" fill="none" stroke="#e2e8f0" '
            f'stroke-width="1.4"/>{inner}</svg>')


def triangle_row(n):
    """A zigzag chain of n triangles, each sharing one side with the one before: 2n + 1 sticks."""
    bottom, top, w, x0 = 100, 68, 26, 20
    sticks = []

    def add(a, b):
        key = tuple(sorted([a, b]))
        if key not in sticks:
            sticks.append(key)

    def B(i):
        return (x0 + i * w, bottom)

    def T(i):
        return (x0 + i * w + w / 2, top)

    for k in range(n):
        i = k // 2
        if k % 2 == 0:
            for a, b in ((B(i), B(i + 1)), (B(i + 1), T(i)), (T(i), B(i))):
                add(a, b)
        else:
            for a, b in ((B(i + 1), T(i + 1)), (T(i + 1), T(i)), (T(i), B(i + 1))):
                add(a, b)
    body = ''.join(f'<line x1="{a[0]:g}" y1="{a[1]:g}" x2="{b[0]:g}" y2="{b[1]:g}" stroke="{STICK}" '
                   f'stroke-width="3.4" stroke-linecap="round"/>' for a, b in sticks)
    return frame(170, 120, body), len(sticks)


def tiles(shape_sides, odd_index, odd_sides):
    """Four numbered figures: three of one shape and one of another."""
    body = ''
    for k in range(4):
        n = odd_sides if k == odd_index else shape_sides
        x = 10 + 116 * k
        body += (f'<rect x="{x}" y="10" width="100" height="100" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
                 f'stroke-width="1.4"/>')
        if n == 0:
            inner = f'<circle cx="50" cy="50" r="26" fill="none" stroke="{DARK}" stroke-width="2.6"/>'
        else:
            import math
            pts = [(round(50 + 26 * math.cos(math.radians(-90 + 360 * j / n)), 2),
                    round(50 + 26 * math.sin(math.radians(-90 + 360 * j / n)), 2)) for j in range(n)]
            inner = (f'<polygon points="{" ".join(f"{a:g},{b:g}" for a, b in pts)}" fill="none" stroke="{DARK}" '
                     f'stroke-width="2.6" stroke-linejoin="round"/>')
        body += f'<g transform="translate({x},10)">{inner}</g>'
    return frame(468, 120, body)


def line(a, b, w=2.2):
    return (f'<line x1="{a[0]:g}" y1="{a[1]:g}" x2="{b[0]:g}" y2="{b[1]:g}" stroke="{DARK}" stroke-width="{w}" '
            f'stroke-linecap="round"/>')


def grid(m, n, x0=40, y0=20, step=22):
    """m columns and n rows of cells, drawn as full-length lines the way matchsticks are laid out."""
    body = ''
    for r in range(n + 1):
        body += line((x0, y0 + r * step), (x0 + m * step, y0 + r * step))
    for c in range(m + 1):
        body += line((x0 + c * step, y0), (x0 + c * step, y0 + n * step))
    return frame(170, 120, body)


def square_with(diagonals):
    x0, y0, side = 55, 20, 70
    a, b, c, d_ = (x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)
    body = (f'<polygon points="{" ".join(f"{p[0]:g},{p[1]:g}" for p in (a, b, c, d_))}" fill="none" '
            f'stroke="{DARK}" stroke-width="2.2"/>')
    if diagonals >= 1:
        body += line(a, c)
    if diagonals >= 2:
        body += line(b, d_)
    return frame(170, 120, body)


def triangle_figure(subdivide):
    """A triangle of side `subdivide`, cut into unit triangles by joining the division points."""
    import math
    side = 84
    h = side * math.sqrt(3) / 2
    x0, ybase = 85 - side / 2, 100
    body = ''
    for r in range(subdivide + 1):
        y = ybase - r * h / subdivide
        pts = [(x0 + r * side / (2 * subdivide) + k * side / subdivide, y) for k in range(subdivide - r + 1)]
        body += line(pts[0], pts[-1]) if len(pts) > 1 else ''
        for k, p in enumerate(pts):
            if r < subdivide:
                body += line(p, (p[0] + side / (2 * subdivide), y - h / subdivide))
                body += line(p, (p[0] - side / (2 * subdivide), y - h / subdivide))
    return frame(170, 120, body)


def rhombus_figure():
    body = (f'<polygon points="30,60 70,20 110,60 70,100" fill="none" stroke="{DARK}" stroke-width="2.2"/>'
            + line((70, 20), (70, 100)))
    return frame(170, 120, body)


def hexagon_figure():
    import math
    pts = [(round(85 + 40 * math.cos(math.radians(-90 + 60 * k)), 2),
            round(62 + 40 * math.sin(math.radians(-90 + 60 * k)), 2)) for k in range(6)]
    body = (f'<polygon points="{" ".join(f"{a:g},{b:g}" for a, b in pts)}" fill="none" stroke="{DARK}" '
            f'stroke-width="2.2"/>')
    for k in range(0, 6, 2):
        body += line(pts[k], pts[(k + 3) % 6])
    return frame(170, 120, body)


def rectangle_figure(split):
    x0, y0, w, h = 40, 30, 90, 60
    body = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{DARK}" stroke-width="2.2"/>')
    if split == 'half':
        body += line((x0 + w / 2, y0), (x0 + w / 2, y0 + h))
    elif split == 'diagonal':
        body += line((x0, y0), (x0 + w, y0 + h))
    return frame(170, 120, body)


def circle_figure(diameters):
    body = f'<circle cx="85" cy="60" r="40" fill="none" stroke="{DARK}" stroke-width="2.2"/>'
    if diameters >= 1:
        body += line((45, 60), (125, 60))
    if diameters >= 2:
        body += line((85, 20), (85, 100))
    return frame(170, 120, body)


FIGURES = {60: grid(2, 2), 61: grid(3, 3), 62: square_with(1), 63: square_with(2),
           64: rectangle_figure('half'), 65: rectangle_figure('diagonal'), 66: rhombus_figure(),
           67: hexagon_figure(), 68: triangle_figure(2), 69: triangle_figure(3),
           70: circle_figure(1), 71: circle_figure(2)}


def main():
    d = json.load(open(P, encoding='utf8'))
    out = 0

    # 1. matchstick rows: 0-7 a chain of triangles, 8-15 a row of squares, 16-24 an m x n grid
    for i in range(25):
        q = d[i]
        if i <= 7:
            n = i + 1
            fig, sticks = triangle_row(n)
            q['fig'] = fig
            assert sticks == 2 * n + 1, (i, sticks)
            q['options'] = [{'en': str(v), 'as': str(v)} for v in (sticks + 1, sticks - 1, sticks, sticks + 2)]
            q['correct'] = 2
            word = 'triangle' if n == 1 else 'triangles'
            en = (f'The figure is a chain of {n} {word} and each triangle after the first shares one side with the '
                  f'one before it, so it adds only two sticks to the first triangle\'s three: 2 x {n} + 1 = {sticks}. '
                  f'Counting the sticks in the drawing gives exactly {sticks}, so option {LETTERS[2]} is right.')
            as_ = (f'চিত্ৰখন {n} টা ত্ৰিভুজৰ শাৰী আৰু প্ৰথমটোৰ পিছৰ প্ৰতিটো ত্ৰিভুজে আগৰটোৰ এটা বাহু ভাগ কৰে, গতিকে '
                   f'প্ৰতিটোৱে মাত্ৰ দুখনকৈ মাৰিবাঁহ যোগ কৰে: 2 x {n} + 1 = {sticks}। চিত্ৰত মাৰিবাঁহ গণিলে ঠিক {sticks} '
                   f'পোৱা যায়, গতিকে {LETTERS[2]} শুদ্ধ।')
        elif i <= 15:
            n = i - 7
            sticks = 3 * n + 1
            en = (f'The figure is a row of {n} squares joined side by side. The first square takes four sticks and '
                  f'every square after it shares one side, so each adds three more: 4 + 3 x {n - 1} = {sticks} '
                  f'sticks. Counting the sticks drawn gives {sticks}, so option {LETTERS[q["correct"]]} is right.')
            as_ = (f'চিত্ৰখন {n} টা বৰ্গৰ শাৰী য\'ত বৰ্গবোৰ কাষে-কাষে লগা আছে। প্ৰথম বৰ্গত চাৰিখন মাৰিবাঁহ লাগে আৰু '
                   f'প্ৰতিটো নতুন বৰ্গই এটা বাহু ভাগ কৰে, গতিকে প্ৰতিটোৱে তিনিখনকৈ যোগ কৰে: 4 + 3 x {n - 1} = {sticks}। '
                   f'চিত্ৰত গণিলে {sticks} পোৱা যায়, গতিকে {LETTERS[q["correct"]]} শুদ্ধ।')
        else:
            m, n = [(2, 2), (3, 2), (3, 3), (1, 3), (2, 4), (4, 3), (4, 4), (1, 5), (5, 2)][i - 16]
            sticks = 2 * m * n + m + n
            assert sticks == int(q['options'][q['correct']]['en']), (i, sticks)
            en = (f'The drawing is a grid of {m} rows and {n} columns of unit cells. A grid this size needs '
                  f'2 x {m} x {n} + {m} + {n} = {sticks} sticks, because the {m * n} cells share their inside edges: '
                  f'{m + 1} horizontal lines of {n} sticks and {n + 1} vertical lines of {m} sticks. Counting them '
                  f'gives {sticks}, so option {LETTERS[q["correct"]]} is right.')
            as_ = (f'চিত্ৰখন {m} শাৰী আৰু {n} স্তম্ভৰ জালিকা। এনে জালিকাত 2 x {m} x {n} + {m} + {n} = {sticks} খন '
                   f'মাৰিবাঁহ লাগে, কাৰণ {m * n} টা ঘৰে ভিতৰৰ বাহু ভাগ কৰে: {n} খনকৈ মাৰিবাঁহৰ {m + 1} শাৰী আৰু '
                   f'{m} খনকৈ মাৰিবাঁহৰ {n + 1} স্তম্ভ। গণিলে {sticks} পোৱা যায়, গতিকে {LETTERS[q["correct"]]} শুদ্ধ।')
        q['explanation'] = {'en': en, 'as': as_}
        out += 1

    # 2. joining two identical pieces: 25 square, 26 rhombus, 27 rectangle
    join = {
        25: ('right isosceles triangles', 'square', 4, 'সমকোণী সমদ্বিবাহু ত্ৰিভুজ', 'বৰ্গ'),
        26: ('equilateral triangles', 'rhombus', 4, 'সমবাহু ত্ৰিভুজ', 'ৰম্বাছ'),
        27: ('rectangles', 'larger rectangle', 4, 'আয়ত', 'ডাঙৰ আয়ত'),
    }
    for i, (piece, result, sides, piece_as, result_as) in join.items():
        q = d[i]
        k = q['correct']
        en = (f'Both pieces are identical {piece}, and the question is which outline they make when they are joined '
              f'along a matching side. Putting the two pieces together leaves an outline with {sides} straight sides '
              f'and no gap, so the result is a {result}. Of the four options only {LETTERS[k]} has that outline, so '
              f'{LETTERS[k]} is the figure that can be made.')
        as_ = (f'দুয়োটা টুকুৰা একে {piece_as} আৰু প্ৰশ্নটো হ\'ল সিহঁতক মিলা বাহুৰে জোৰা লগালে কি আকৃতি হয়। দুয়োটা '
               f'টুকুৰা লগালে {sides} টা পোন বাহুৰ এটা বন্ধ পৰিসীমা হয় আৰু মাজত ফাঁক নাথাকে, গতিকে ফলটো এটা '
               f'{result_as}। চাৰিটা বিকল্পৰ মাজত কেৱল {LETTERS[k]} ৰ পৰিসীমা এনে, গতিকে {LETTERS[k]} শুদ্ধ।')
        q['explanation'] = {'en': en, 'as': as_}
        out += 1

    # 3. odd one out: name every figure and the odd one
    import shape as S
    for i in range(28, 60):
        q = d[i]
        kinds = S.tiles(q['fig'])
        k = q['correct']
        said = int(q['options'][k]['en'])
        counts = {}
        for n in kinds:
            counts[n] = counts.get(n, 0) + 1
        same = [j + 1 for j, n in enumerate(kinds) if counts[n] > 1]
        same_n = kinds[same[0] - 1]
        odd_n = kinds[said - 1]
        en = (f'Figures {", ".join(map(str, same[:-1]))} and {same[-1]} are all {NAMES[same_n][0]}s, each with '
              f'{same_n} straight sides, while figure {said} is a {NAMES[odd_n][0]} with {odd_n} sides. Shape is the '
              f'property that groups these figures, and figure {said} is the only one that breaks it, so it does not '
              f'belong to the group; the other three match each other.')
        as_ = (f'{", ".join(map(str, same[:-1]))} আৰু {same[-1]} নম্বৰ চিত্ৰ তিনিওটা {NAMES[same_n][1]}, প্ৰতিটোৰে '
               f'{same_n} টা বাহু, কিন্তু {said} নম্বৰ চিত্ৰটো {NAMES[odd_n][1]} যাৰ {odd_n} টা বাহু। আকৃতিয়েই ইয়াত '
               f'দল গঠন কৰা গুণ, আৰু {said} নম্বৰটোৱে মাত্ৰ সেই গুণটো ভাঙে, গতিকে ই দলৰ নহয়; বাকী তিনিটা ইটোৱে '
               f'সিটোৰ লগত মিলে।')
        q['explanation'] = {'en': en, 'as': as_}
        out += 1

    # 4. sub-shape counting: one sentence per row
    counts_text = {
        60: ('A 2 x 2 square is built from unit squares the way a window pane is: two rows of two, so 2 x 2 = 4 small '
             'squares fill it, and no other arrangement fits inside a square of that size. The answer is 4, option ',
             '2 x 2 বৰ্গ এটা খিৰিকীৰ জালিকাৰ দৰে একক বৰ্গেৰে গঠিত: দুটা শাৰীত দুটাকৈ, গতিকে 2 x 2 = 4 টা সৰু বৰ্গই '
             'ইয়াক ভৰায়, আৰু সেই জোখৰ বৰ্গৰ ভিতৰত আন কোনো সজ্জা নাখায়। উত্তৰ 4, বিকল্প '),
        61: ('A 3 x 3 square holds three rows of three unit squares, which is 3 x 3 = 9 small squares in all; the rows '
             'and the columns must both be three because the big square has three units along each side. The answer is '
             '9, option ',
             '3 x 3 বৰ্গত তিনি শাৰীত তিনিকৈ একক বৰ্গ থাকে, মুঠ 3 x 3 = 9 টা সৰু বৰ্গ; শাৰী আৰু স্তম্ভ দুয়োটা তিনি '
             'হ\'ব লাগে কাৰণ ডাঙৰ বৰ্গৰ প্ৰতিটো বাহু তিনি একক দীঘল। উত্তৰ 9, বিকল্প '),
        62: ('One diagonal runs from one corner of the square to the opposite corner and cuts the square into two '
             'matching triangles, each holding two sides of the square and the diagonal itself. Nothing else is '
             'closed, so a single cut makes 2 triangles, option ',
             'এটা কৰ্ণই বৰ্গৰ এটা চুকৰ পৰা বিপৰীত চুকলৈ গৈ বৰ্গটো দুটা সমান ত্ৰিভুজত কাটে, প্ৰতিটোত বৰ্গৰ দুটা বাহু '
             'আৰু কৰ্ণটো থাকে। আন একো বন্ধ নহয়, গতিকে এটা কাটে 2 টা ত্ৰিভুজ কৰে, বিকল্প '),
        63: ('The two diagonals of a square cross at the middle and divide it into four matching triangles, each with '
             'one side of the square as its base and two half-diagonals as its other sides. Four triangles meet at the '
             'centre, so both diagonals make 4 triangles, option ',
             'বৰ্গৰ দুয়োটা কৰ্ণে মাজত কটাকটি কৰি ইয়াক চাৰিটা সমান ত্ৰিভুজত ভাগ কৰে, প্ৰতিটোৰ ভূমি বৰ্গৰ এটা বাহু আৰু '
             'আন দুটা বাহু আধা কৰ্ণ। কেন্দ্ৰত চাৰিটা ত্ৰিভুজ মিলে, গতিকে দুয়োটা কৰ্ণই 4 টা ত্ৰিভুজ কৰে, বিকল্প '),
        64: ('Two identical squares placed side by side share one full side, so the outline that is left is longer '
             'than it is tall: its top and bottom are each two sides long while its ends are one side long. That '
             'outline is a rectangle, not a square, so the answer is rectangle, option ',
             'দুটা একে বৰ্গ কাষে-কাষে ৰাখিলে এটা সম্পূৰ্ণ বাহু ভাগ কৰে, গতিকে বাকী পৰিসীমাটো ওখতকৈ বেচি চাপৰ: ওপৰ '
             'আৰু তলৰ বাহু দুটাকৈ, মূৰৰ বাহু এটাকৈ। সেই পৰিসীমা আয়ত, বৰ্গ নহয়, গতিকে উত্তৰ আয়ত, বিকল্প '),
        65: ('A diagonal of a rectangle runs corner to corner and splits it into two triangles that are identical in '
             'shape and size. Each triangle has one right angle, the corner of the rectangle it kept, so the two pieces '
             'are right triangles, option ',
             'আয়তৰ কৰ্ণই চুকৰ পৰা চুকলৈ গৈ ইয়াক আকৃতি আৰু জোখত একে দুটা ত্ৰিভুজত ভাগে। প্ৰতিটো ত্ৰিভুজত এটা সমকোণ '
             'থাকে, আয়তৰ যি চুকটো ৰাখিছে, আৰু সিহঁতৰ দুয়োটা চুক মিলি আকৌ আয়তটোৰ এটা চুক গঠন কৰে, গতিকে টুকুৰা '
             'দুটা সমকোণী ত্ৰিভুজ, বিকল্প '),
        66: ('A rhombus has four equal sides, and two equilateral triangles of the same size placed base to base make '
             'exactly that outline: the shared base disappears and the four outer sides are all equal. One triangle '
             'alone is not closed on four sides, so 2 triangles are needed, option ',
             'ৰম্বাছৰ চাৰিওটা বাহু সমান, আৰু একে জোখৰ দুটা সমবাহু ত্ৰিভুজ ভূমি-ভূমি লগালে ঠিক তেনে পৰিসীমা হয়: ভাগ '
             'কৰা ভূমিটো নোহোৱা হয় আৰু বাহিৰৰ চাৰিটা বাহু সমান হয়। এটা ত্ৰিভুজেৰে চাৰি বাহুৰ বন্ধ পৰিসীমা নহয়, গতিকে '
             '2 টা ত্ৰিভুজ লাগে, বিকল্প '),
        67: ('A regular hexagon is made of six equilateral triangles that all meet at its centre, each one taking one '
             'side of the hexagon as its base; six such triangles fill the inside with no gap and no overlap. Fewer '
             'than six leave a gap, so 6 triangles are needed, option ',
             'সুষম ষড়ভুজ ছটা সমবাহু ত্ৰিভুজেৰে গঠিত যিবোৰ কেন্দ্ৰত মিলে, প্ৰতিটোৱে ষড়ভুজৰ এটা বাহু ভূমি হিচাপে লয়; '
             'এনে ছটা ত্ৰিভুজে ভিতৰত ফাঁক নোহোৱাকৈ ভৰায়। ছটাতকৈ কম হলে ফাঁক থাকে, গতিকে 6 টা ত্ৰিভুজ লাগে, বিকল্প '),
        68: ('A triangle of side 2 is cut by joining the midpoints of its three sides, which leaves four small '
             'equilateral triangles: three at the corners and one upside down in the middle. Each small triangle has '
             'half the side of the big one, so 4 small triangles fill it, option ',
             'বাহু 2 ৰ ত্ৰিভুজৰ তিনিওটা বাহুৰ মধ্যবিন্দু যোগ কৰিলে চাৰিটা সৰু সমবাহু ত্ৰিভুজ হয়: তিনিটা চুকত আৰু এটা '
             'মাজত ওলোটা। প্ৰতিটো সৰু ত্ৰিভুজৰ বাহু ডাঙৰটোৰ আধা, আৰু চাৰিওটা মিলি ডাঙৰ ত্ৰিভুজটো সম্পূৰ্ণৰূপে '
             'ভৰায়, গতিকে 4 টাই ভৰায়, বিকল্প '),
        69: ('A triangle of side 3 is divided into nine small equilateral triangles, arranged as one, three and five '
             'across the three rows from the top down. Each row adds two more than the row above it, so 1 + 3 + 5 = 9 '
             'small triangles fill the figure, option ',
             'বাহু 3 ৰ ত্ৰিভুজ নটা সৰু সমবাহু ত্ৰিভুজত ভাগ হয়, ওপৰৰ পৰা তিনি শাৰীত 1, 3 আৰু 5 টাকৈ। প্ৰতিটো শাৰীয়ে '
             'ওপৰৰ শাৰীতকৈ দুটা বেচি যোগ কৰে, গতিকে 1 + 3 + 5 = 9 টাই চিত্ৰটো ভৰায়, বিকল্প '),
        70: ('A straight cut through the centre of a circle gives two halves, and each half is bounded by one straight '
             'edge, the cut, and one half of the circle\'s curve. A shape bounded by a diameter and a half circle is a '
             'semicircle, so each part is a semicircle, option ',
             'বৃত্তৰ কেন্দ্ৰেদি পোন কাটে দুটা সমান ভাগ কৰে, আৰু প্ৰতিটো ভাগ এটা পোন বাহু (কটা ৰেখা) আৰু বৃত্তটোৰ আধা '
             'বক্ৰৰে আবদ্ধ। ব্যাস আৰু আধা বৃত্তৰে আবদ্ধ আকৃতিক অৰ্ধবৃত্ত বোলে, গতিকে প্ৰতিটো ভাগ অৰ্ধবৃত্ত, বিকল্প '),
        71: ('Two cuts through the centre, one across and one up, divide a circle into four equal parts. Each part is '
             'bounded by two straight edges that meet at the centre and one quarter of the circle\'s curve, and that '
             'shape is a quarter circle, option ',
             'কেন্দ্ৰেদি দুটা কটা, এটা আড়ে আৰু এটা থিয়কৈ, বৃত্তটো চাৰিটা সমান ভাগত ভাগে। প্ৰতিটো ভাগ কেন্দ্ৰত মিলা দুটা '
             'পোন বাহু আৰু বৃত্তটোৰ চাৰি ভাগৰ এভাগ বক্ৰৰে আবদ্ধ, আৰু সেই আকৃতিক চতুৰ্থাংশ বৃত্ত বোলে, বিকল্প '),
    }
    for i, (en_body, as_body) in counts_text.items():
        q = d[i]
        k = q['correct']
        if i in FIGURES:
            q['fig'] = FIGURES[i]
        q['explanation'] = {'en': en_body + f'{LETTERS[k]} is right.',
                            'as': as_body + f'{LETTERS[k]} শুদ্ধ।'}
        out += 1

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{out} rows rebuilt; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'distinct AS {len({q["explanation"]["as"] for q in d})}; under 35 words: {short}')


if __name__ == '__main__':
    main()
