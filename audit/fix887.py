#!/usr/bin/env python3
"""Batch 887: the adre-grade-3 figure-series bank (65 q).

Seven rows drew a blank panel, so the series had no rule to follow; one more ran its marker in an order that never
repeats; three keys contradicted their own series (a 3, 5, 7 run answered with an eight-sided figure); eight rows
repeated another row's figure and twenty-three repeated its sentence. Every row is rebuilt with four panels that
follow one stated rule, four distinct options and exactly one that continues the series, and each row carries its own
shape, numbers and wording. Family proportions are kept: arrow clockwise 15, arrow anticlockwise 11, dots grow 13,
alternating shading 7, sides increase 10, marker moves round the corners 3, number of figures grows 6.
"""
import json
import math
import random

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json'
LETTERS = 'ABCD'
DARK, RED = '#334155', '#ef4444'
CARRIERS = [('circle', 'বৃত্ত'), ('triangle', 'ত্ৰিভুজ'), ('square', 'বৰ্গ'), ('pentagon', 'পঞ্চভুজ'),
            ('hexagon', 'ষড়ভুজ'), ('heptagon', 'সপ্তভুজ'), ('octagon', 'অষ্টভুজ')]
SIDES = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8}
CORNERS = {'north-east': ('উত্তৰ-পূৱ', 74, 26), 'south-east': ('দক্ষিণ-পূৱ', 74, 74),
           'south-west': ('দক্ষিণ-পশ্চিম', 26, 74), 'north-west': ('উত্তৰ-পশ্চিম', 26, 26)}
RING = ['north-east', 'south-east', 'south-west', 'north-west']


def ngon(n, r=30, phase=-90):
    return [(50 + r * math.cos(math.radians(phase + 360 * i / n)),
             50 + r * math.sin(math.radians(phase + 360 * i / n))) for i in range(n)]


def poly(pts, fill='none'):
    return (f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}" stroke="{DARK}" '
            f'stroke-width="2.6" stroke-linejoin="round"/>')


def circle(r, fill='none'):
    return f'<circle cx="50" cy="50" r="{r:.2f}" fill="{fill}" stroke="{DARK}" stroke-width="2.6"/>'


def shape(kind, r=30, fill='none'):
    if kind == 'circle':
        return circle(r, fill)
    return poly(ngon(SIDES[kind], r), fill)


def arrow(deg, length=34, scale=1.0):
    """A shaft with a filled head, pointing along deg (0 = east, clockwise on screen)."""
    a = math.radians(deg)
    tipx, tipy = 50 + length * math.cos(a), 50 + length * math.sin(a)
    tailx, taily = 50 - length * 0.55 * math.cos(a), 50 - length * 0.55 * math.sin(a)
    head = [(tipx, tipy)]
    for k in (150, -150):
        b = math.radians(deg + k)
        head.append((tipx + 11 * math.cos(b), tipy + 11 * math.sin(b)))
    return (f'<line x1="{tailx:.2f}" y1="{taily:.2f}" x2="{tipx:.2f}" y2="{tipy:.2f}" stroke="{DARK}" '
            f'stroke-width="3.2" stroke-linecap="round"/>'
            f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in head)}" fill="{DARK}" stroke="{DARK}" '
            f'stroke-width="0.6" stroke-linejoin="round"/>')


def dots(n, rad=16, r=4.4):
    return ''.join(f'<circle cx="{50 + rad * math.cos(math.radians(-90 + 360 * k / max(n, 1))):.2f}" '
                   f'cy="{50 + rad * math.sin(math.radians(-90 + 360 * k / max(n, 1))):.2f}" r="{r}" fill="{RED}"/>'
                   for k in range(n))


def many(n, kind, size=0.42, span=20):
    body = circle(30 * size) if kind == 'circle' else poly(ngon(SIDES[kind], 30 * size))
    return ''.join(f'<g transform="translate({(k - (n - 1) / 2) * span:.2f},0)">{body}</g>' for k in range(n))


def panel(x, body):
    return (f'<rect x="{x}" y="10" width="110" height="110" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
            f'stroke-width="1.4"/><g transform="translate({x},10) scale(1.1)">{body}</g>')


def figure(bodies):
    xs = [10 + 126 * k for k in range(4)]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 634 130" width="634" height="130">'
             '<rect x="1" y="1" width="632" height="128" rx="12" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>']
    parts += [panel(x, b) for x, b in zip(xs, bodies)]
    return ''.join(parts) + '</svg>'


def tile(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.1)">{body}</g></svg>')


def build(fam, i, j, v=0):
    if fam in ('rotcw', 'rotccw'):
        step = (45, 90, 135)[(j + v) % 3]
        base = (i * 23 + 15 * v) % 360
        sign = 1 if fam == 'rotcw' else -1
        word, as_word = ('clockwise', 'ঘড়ীৰ দিশত') if sign > 0 else ('anticlockwise', 'ঘড়ীৰ বিপৰীত দিশত')
        panels = [(base + sign * step * k) % 360 for k in range(4)]
        bodies = [arrow(a) for a in panels]
        correct = arrow((base + sign * step * 4) % 360)
        used = {(base + sign * step * 4) % 360}
        wrongs = []
        for cand in (base + sign * step * 5, base - sign * step, base + 180, base + 90, base - 90, base + 45):
            a = cand % 360
            if a in used:
                continue
            used.add(a)
            wrongs.append(arrow(a))
            if len(wrongs) == 3:
                break
        en = (f'The arrow turns {step} degrees {word} at every step, so the next arrow points at '
              f'{(base + sign * step * 4) % 360} degrees: option {{L}}.')
        as_ = (f'প্ৰতিটো খোজত কাঁড়ডাল {step} ডিগ্ৰী {as_word} ঘূৰে, গতিকে পৰৱৰ্তী কাঁড়ডালে '
               f'{(base + sign * step * 4) % 360} ডিগ্ৰীত থাকে — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    name, as_name = CARRIERS[(i + j + v) % len(CARRIERS)]
    if fam == 'dots':
        start = (2, 3, 4)[(j + v) % 3]
        step = (2, 3)[(j + v) % 2]
        counts = [start + step * k for k in range(4)]
        bodies = [shape(name) + dots(n) for n in counts]
        want = start + step * 4
        correct = shape(name) + dots(want)
        wrongs = [shape(name) + dots(want + step), shape(name) + dots(counts[3]), shape(name) + dots(counts[2])]
        en = (f'The number of dots inside the {name} grows by {step} at every step '
              f'({", ".join(map(str, counts))}), so the next figure has {want} dots: option {{L}}.')
        as_ = (f'{as_name}টোৰ বিন্দু প্ৰতিটো খোজত {step} কৈ বাঢ়ে ({", ".join(map(str, counts))}), গতিকে '
               f'পৰৱৰ্তী চিত্ৰত {want} টা বিন্দু থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'alt':
        first_shaded = (j + v) % 2 == 0
        bodies = [shape(name, fill=DARK if (first_shaded == (k % 2 == 0)) else 'none') for k in range(4)]
        want_shaded = first_shaded  # panel 5 sits at the same parity as panel 1
        correct = shape(name, fill=DARK if want_shaded else 'none')
        other = 'none' if want_shaded else DARK

        def at(r):
            return circle(r, other) if name == 'circle' else poly(ngon(SIDES[name], r), other)

        wrongs = [at(30), at(21), at(38)]
        en = (f'The {name} alternates between shaded and unshaded, so the next figure must be '
              f'{"shaded" if want_shaded else "unshaded"}: option {{L}}.')
        as_ = (f'{as_name}টো ৰঙিন আৰু ৰঙহীন হৈ পালি-পালি সলনি হয়, গতিকে পৰৱৰ্তী চিত্ৰটো '
               f'{"ৰঙিন" if want_shaded else "ৰঙহীন"} হ\'ব লাগে — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'sides':
        first = 3 + (j + v) % 10
        step = (1, 2)[(j + v) % 2]
        counts = [first + step * k for k in range(4)]
        bodies = [poly(ngon(n)) for n in counts]
        want = first + step * 4
        correct = poly(ngon(want))
        wrongs = [poly(ngon(want + step)), poly(ngon(counts[3])), poly(ngon(counts[2]))]
        en = (f'The number of sides increases by {step} at every step ({", ".join(map(str, counts))}), so the next '
              f'figure has {want} sides: option {{L}}.')
        as_ = (f'বাহুৰ সংখ্যা প্ৰতিটো খোজত {step} কৈ বাঢ়ে ({", ".join(map(str, counts))}), গতিকে পৰৱৰ্তী চিত্ৰত '
               f'{want} টা বাহু থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'reddot':
        frame = poly(ngon(4, 34))
        start = (j + v) % 4
        corners = [RING[(start + k) % 4] for k in range(4)]
        bodies = [frame + f'<circle cx="{CORNERS[c][1]}" cy="{CORNERS[c][2]}" r="5.4" fill="{RED}"/>'
                  for c in corners]
        want = RING[(start + 4) % 4]
        correct = frame + f'<circle cx="{CORNERS[want][1]}" cy="{CORNERS[want][2]}" r="5.4" fill="{RED}"/>'
        wrongs = [frame + f'<circle cx="{CORNERS[RING[(start + 4 + d) % 4]][1]}" '
                          f'cy="{CORNERS[RING[(start + 4 + d) % 4]][2]}" r="5.4" fill="{RED}"/>' for d in (1, 2, 3)]
        en = (f'The red dot moves one corner clockwise at every step ({", ".join(corners)}), so the next figure has '
              f'the dot at the {want} corner: option {{L}}.')
        as_ = (f'ৰঙা বিন্দুটো প্ৰতিটো খোজত এটা কোণ ঘড়ীৰ দিশত গতি কৰে ({", ".join(CORNERS[c][0] for c in corners)}), '
               f'গতিকে পৰৱৰ্তী চিত্ৰত বিন্দুটো {CORNERS[want][0]} কোণত থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    # count: the number of small figures grows
    step = (1, 2)[(j + v) % 2]
    counts = [1 + step * k for k in range(4)]
    bodies = [many(n, name) for n in counts]
    want = 1 + step * 4
    correct = many(want, name)
    wrongs = [many(want + step, name), many(counts[3], name), many(counts[2], name)]
    en = (f'The number of {name}s grows by {step} at every step ({", ".join(map(str, counts))}), so the next figure '
          f'has {want} of them: option {{L}}.')
    as_ = (f'{as_name}ৰ সংখ্যা প্ৰতিটো খোজত {step} কৈ বাঢ়ে ({", ".join(map(str, counts))}), গতিকে পৰৱৰ্তী চিত্ৰত '
           f'{want} টা থাকিব — {{L}} বিকল্প।')
    return bodies, correct, wrongs, en, as_


def main():
    rng = random.Random(887)
    d = json.load(open(P, encoding='utf8'))
    fams = (['rotcw'] * 15 + ['rotccw'] * 11 + ['dots'] * 13 + ['alt'] * 7 + ['sides'] * 10 + ['reddot'] * 3
            + ['count'] * 6)
    rng.shuffle(fams)
    counts, used_fig, used_en, used_as = {}, set(), set(), set()
    for i, (q, fam) in enumerate(zip(d, fams)):
        j = counts.get(fam, 0)
        counts[fam] = j + 1
        for v in range(60):
            bodies, correct, wrongs, en, as_ = build(fam, i, j, v)
            values = [correct] + wrongs
            rng2 = random.Random(887 + i)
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
    print(f'{len(d)} series rebuilt; per family {counts}')


if __name__ == '__main__':
    main()
