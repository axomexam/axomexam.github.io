#!/usr/bin/env python3
"""Batch 890: the adre-grade-3 pattern-completion bank (57 q).

Twenty of the fifty-seven rows could not be answered: in nine of them every panel drew the same figure, so the stated
rule ("one more square is added", "the figure turns 45 degrees") was invisible, and in eleven the four options
collapsed into two or three pictures, so more than one option completed the pattern. Sentences repeated as well — 36
different sentences for 57 rows. Every row is rebuilt with four panels that show one rule, four different options and a
sentence of its own. Families keep their proportions: dots grow 14, dots alternate 6, shading alternates 8, turn 12,
one-or-two figures alternate 6, sides grow 6, one more figure 5.
"""
import json
import random
import sys

sys.path.insert(0, 'audit')
from fix887 import CARRIERS, DARK, RED, SIDES, arrow, circle, dots, many, ngon, poly

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/pattern-completion/question-001.json'
LETTERS = 'ABCD'
TURNS = [30, 45, 90, 135, 180]


def shape(kind, r=30, fill='none'):
    return circle(r, fill) if kind == 'circle' else poly(ngon(SIDES[kind], r), fill)


def panel(x, body):
    return (f'<rect x="{x}" y="10" width="100" height="100" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
            f'stroke-width="1.4"/><g transform="translate({x},10)">{body}</g>')


def figure(bodies):
    xs = [10 + 116 * k for k in range(4)]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 584 120" width="584" height="120">'
            '<rect x="1" y="1" width="582" height="118" rx="12" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
            + ''.join(panel(x, b) for x, b in zip(xs, bodies)) + '</svg>')


def tile(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.1)">{body}</g></svg>')


def build(fam, i, j, v=0):
    name, as_name = CARRIERS[(i + j + v) % len(CARRIERS)]
    if fam == 'dotsgrow':
        start = (1, 2, 3)[(j + v) % 3]
        step = (1, 2, 3)[(j + v) % 3]
        counts = [start + step * k for k in range(4)]
        bodies = [shape(name) + dots(n) for n in counts]
        want = start + step * 4
        correct = shape(name) + dots(want)
        wrongs = [shape(name) + dots(want + step), shape(name) + dots(counts[3]), shape(name) + dots(counts[2])]
        en = (f'The number of dots inside the {name} grows by {step} at each step '
              f'({", ".join(map(str, counts))}), so the next figure has {want} dots: option {{L}}.')
        as_ = (f'{as_name}টোৰ ভিতৰৰ বিন্দু প্ৰতিটো খোজত {step} কৈ বাঢ়ে ({", ".join(map(str, counts))}), গতিকে '
               f'পৰৱৰ্তী চিত্ৰত {want} টা বিন্দু থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'dotsalt':
        pairs = [(2, 5), (1, 4), (3, 6), (2, 4), (1, 3), (3, 5)]
        lo, hi = pairs[(j + v) % len(pairs)]
        bodies = [shape(name) + dots(lo if k % 2 == 0 else hi) for k in range(4)]
        correct = shape(name) + dots(lo)
        wrongs = [shape(name) + dots(hi), shape(name) + dots(hi + 1), shape(name) + dots(lo + 1)]
        en = (f'The dots alternate between {lo} and {hi}, and the strip starts with {lo}, so the next figure has {lo} '
              f'dots: option {{L}}.')
        as_ = (f'বিন্দুবোৰ {lo} আৰু {hi}ৰ মাজত পালি-পালি সলনি হয়, আৰু শাৰীটো {lo} ৰে আৰম্ভ হয়, গতিকে পৰৱৰ্তী '
               f'চিত্ৰত {lo} টা বিন্দু থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'shadealt':
        first_shaded = (j + v) % 2 == 0
        bodies = [shape(name, fill=DARK if (k % 2 == 0) == first_shaded else 'none') for k in range(4)]
        want_shaded = first_shaded  # the fifth panel has the same parity as the first
        correct = shape(name, fill=DARK if want_shaded else 'none')
        other = 'none' if want_shaded else DARK

        def at(r):
            return circle(r, other) if name == 'circle' else poly(ngon(SIDES[name], r), other)

        wrongs = [at(30), at(21), at(38)]
        en = (f'The {name} alternates between shaded and unshaded and the strip starts '
              f'{"shaded" if first_shaded else "unshaded"}, so the fifth figure is '
              f'{"shaded" if want_shaded else "unshaded"}: option {{L}}.')
        as_ = (f'{as_name}টো ৰঙিন আৰু ৰঙহীন হৈ পালি-পালি সলনি হয় আৰু শাৰীটো '
               f'{"ৰঙিন" if first_shaded else "ৰঙহীন"} ৰে আৰম্ভ হয়, গতিকে পঞ্চম চিত্ৰটো '
               f'{"ৰঙিন" if want_shaded else "ৰঙহীন"} হ\'ব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'turn':
        step = TURNS[(j + v) % len(TURNS)]
        cw = (j + v) % 2 == 0
        base = (i * 29 + 15 * v) % 360
        sign = 1 if cw else -1
        word, as_word = ('clockwise', 'ঘড়ীৰ দিশত') if cw else ('anticlockwise', 'ঘড়ীৰ বিপৰীত দিশত')
        bodies = [arrow((base + sign * step * k) % 360) for k in range(4)]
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
        en = (f'The arrow turns {step} degrees {word} at every step, so the fifth arrow points at '
              f'{(base + sign * step * 4) % 360} degrees: option {{L}}.')
        as_ = (f'প্ৰতিটো খোজত কাঁড়ডাল {step} ডিগ্ৰী {as_word} ঘূৰে, গতিকে পঞ্চম কাঁড়ডালে '
               f'{(base + sign * step * 4) % 360} ডিগ্ৰীত থাকে — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'countalt':
        span = (20, 24, 28)[(j + v) % 3]
        bodies = [many(1, name, 0.5, span) if k % 2 == 0 else many(2, name, 0.5, span) for k in range(4)]
        correct = many(1, name, 0.5, span)
        wrongs = [many(2, name, 0.5, span), many(3, name, 0.5, span), many(2, name, 0.5, span + 8)]
        en = (f'The strip alternates between one {name} and two {name}s, so the fifth figure holds one of them: '
              f'option {{L}}.')
        as_ = (f'শাৰীটো এটা {as_name} আৰু দুটা {as_name}ৰ মাজত পালি-পালি সলনি হয়, গতিকে পঞ্চম চিত্ৰত এটা থাকিব '
               f'— {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    if fam == 'sidesgrow':
        first = 3 + (j + v) % 6
        step = (1, 2)[(j + v) % 2]
        counts = [first + step * k for k in range(4)]
        bodies = [poly(ngon(n)) for n in counts]
        want = first + step * 4
        correct = poly(ngon(want))
        wrongs = [poly(ngon(want + step)), poly(ngon(counts[3])), poly(ngon(counts[2]))]
        en = (f'The number of sides grows by {step} at each step ({", ".join(map(str, counts))}), so the next figure '
              f'has {want} sides: option {{L}}.')
        as_ = (f'বাহুৰ সংখ্যা প্ৰতিটো খোজত {step} কৈ বাঢ়ে ({", ".join(map(str, counts))}), গতিকে পৰৱৰ্তী চিত্ৰত '
               f'{want} টা বাহু থাকিব — {{L}} বিকল্প।')
        return bodies, correct, wrongs, en, as_
    # countgrow: one more figure at every step
    step = (1, 2)[(j + v) % 2]
    counts = [1 + step * k for k in range(4)]
    bodies = [many(n, name) for n in counts]
    want = 1 + step * 4
    correct = many(want, name)
    wrongs = [many(want + step, name), many(counts[3], name), many(counts[2], name)]
    en = (f'One more {name} is added at every step ({", ".join(map(str, counts))}), so the next figure has {want} '
          f'of them: option {{L}}.')
    as_ = (f'প্ৰতিটো খোজত এটা {as_name} বেছি যোগ হয় ({", ".join(map(str, counts))}), গতিকে পৰৱৰ্তী চিত্ৰত {want} '
           f'টা থাকিব — {{L}} বিকল্প।')
    return bodies, correct, wrongs, en, as_


def main():
    rng = random.Random(890)
    d = json.load(open(P, encoding='utf8'))
    fams = (['dotsgrow'] * 14 + ['dotsalt'] * 6 + ['shadealt'] * 8 + ['turn'] * 12 + ['countalt'] * 6
            + ['sidesgrow'] * 6 + ['countgrow'] * 5)
    rng.shuffle(fams)
    counts, used_fig, used_en, used_as = {}, set(), set(), set()
    for i, (q, fam) in enumerate(zip(d, fams)):
        j = counts.get(fam, 0)
        counts[fam] = j + 1
        for v in range(60):
            bodies, correct, wrongs, en, as_ = build(fam, i, j, v)
            values = [correct] + wrongs
            rng2 = random.Random(890 + i)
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
    print(f'{len(d)} rows rebuilt; per family {counts}; distinct figures {len(used_fig)}, sentences {len(used_en)}')


if __name__ == '__main__':
    main()
