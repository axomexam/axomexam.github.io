#!/usr/bin/env python3
"""Batch 891: the adre-grade-3 rule-detection bank (69 q).

The panels and the four sentences did not always agree. Sixteen rows keyed a rule the panels did not follow — several
of them drew a blank strip or lost the dots of the fourth panel — and in three rows two of the four sentences were both
true ("the arrow turns 180 degrees" and "the arrow alternates between two directions"). Twenty-four sentences covered
all sixty-nine rows. Every row is rebuilt from one rule: four panels that follow it, its own sentence, and three
distractors that are checked against the panels and found false.
"""
import json
import math
import random
import sys

sys.path.insert(0, 'audit')
import rules as R
from fix887 import DARK, RED, arrow, circle, dots, ngon, poly

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/rule-detection/question-001.json'
LETTERS = 'ABCD'

TEXT = {
    'The number of dots increases by 1 at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা 1 কৈ বাঢ়ে',
    'The number of dots increases by 2 at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা 2 কৈ বাঢ়ে',
    'The number of dots increases by 3 at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা 3 কৈ বাঢ়ে',
    'The number of dots decreases by 1 at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা 1 কৈ কমে',
    'The number of dots decreases by 2 at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা 2 কৈ কমে',
    'The number of dots doubles at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা দুগুণ হয়',
    'The number of dots stays the same at every step': 'প্ৰতিটো ধাপত বিন্দুৰ সংখ্যা একে থাকে',
    'The number of sides increases by one at every step': 'প্ৰতিটো ধাপত বাহুৰ সংখ্যা এটা কৈ বাঢ়ে',
    'The number of sides increases at every step': 'প্ৰতিটো ধাপত বাহুৰ সংখ্যা বাঢ়ে',
    'The number of sides decreases by one at every step': 'প্ৰতিটো ধাপত বাহুৰ সংখ্যা এটা কৈ কমে',
    'The number of sides stays the same at every step': 'প্ৰতিটো ধাপত বাহুৰ সংখ্যা একে থাকে',
    'The size of the figure increases at every step': 'প্ৰতিটো ধাপত চিত্ৰৰ আকাৰ বাঢ়ে',
    'The size of the figure decreases at every step': 'প্ৰতিটো ধাপত চিত্ৰৰ আকাৰ কমে',
    'The figure becomes larger at every step': 'প্ৰতিটো ধাপত চিত্ৰ ডাঙৰ হয়',
    'The figure becomes smaller at every step': 'প্ৰতিটো ধাপত চিত্ৰ সৰু হয়',
    'The figure alternates between shaded and unshaded at every step':
        'প্ৰতিটো ধাপত চিত্ৰ ৰঙিন আৰু ৰঙহীন হৈ সলনি হয়',
    'The figure alternates between unshaded and shaded at every step':
        'প্ৰতিটো ধাপত চিত্ৰ ৰঙহীন আৰু ৰঙিন হৈ সলনি হয়',
    'The figure is shaded at every step': 'প্ৰতিটো ধাপত চিত্ৰ ৰঙিন থাকে',
    'The figure is unshaded at every step': 'প্ৰতিটো ধাপত চিত্ৰ ৰঙহীন থাকে',
    'The length of the arrow increases at every step': 'প্ৰতিটো ধাপত কাঁড়ডালৰ দৈৰ্ঘ্য বাঢ়ে',
    'The arrow alternates between two directions': 'কাঁড়ডাল দুটা দিশৰ মাজত পালি-পালি সলনি হয়',
    'The arrow turns 30 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 30 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 45 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 45 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 60 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 60 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 90 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 90 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 120 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 120 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 180 degrees clockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 180 ডিগ্ৰী ঘড়ীৰ দিশত ঘূৰে',
    'The arrow turns 30 degrees anticlockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 30 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The arrow turns 45 degrees anticlockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 45 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The arrow turns 60 degrees anticlockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 60 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The arrow turns 90 degrees anticlockwise at every step': 'প্ৰতিটো ধাপত কাঁড়ডাল 90 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The arrow turns 120 degrees anticlockwise at every step':
        'প্ৰতিটো ধাপত কাঁড়ডাল 120 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The arrow turns 180 degrees anticlockwise at every step':
        'প্ৰতিটো ধাপত কাঁড়ডাল 180 ডিগ্ৰী ঘড়ীৰ বিপৰীতে ঘূৰে',
    'The number of figures increases by one at every step': 'প্ৰতিটো ধাপত চিত্ৰৰ সংখ্যা এটা কৈ বাঢ়ে',
    'The number of figures doubles at every step': 'প্ৰতিটো ধাপত চিত্ৰৰ সংখ্যা দুগুণ হয়',
    'The number of figures stays the same at every step': 'প্ৰতিটো ধাপত চিত্ৰৰ সংখ্যা একে থাকে',
}
POOL = list(TEXT)
KINDS = ['circle', 'triangle', 'square', 'pentagon', 'hexagon', 'heptagon', 'octagon']
KIND_AS = {'circle': 'বৃত্ত', 'triangle': 'ত্ৰিভুজ', 'square': 'বৰ্গ', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ',
           'heptagon': 'সপ্তভুজ', 'octagon': 'অষ্টভুজ'}
SIDES = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8}


DOT_R = 4.4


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


def many(n, kind, span=20):
    body = shape(kind, 12)
    return ''.join(f'<g transform="translate({(k - (n - 1) / 2) * span:.2f},0)">{body}</g>' for k in range(n))


def build(fam, i, j, v=0):
    kind = KINDS[(i + j + v) % len(KINDS)]
    if fam == 'dotsgrow':
        step = (1, 2, 3)[(j + v) % 3]
        start = (1, 2)[(j + v) % 2]
        seq = [start + step * k for k in range(4)]
        bodies = [shape(kind) + dots(n, r=DOT_R) for n in seq]
        rule = f'The number of dots increases by {step} at every step'
        detail_en = f'the dots go {", ".join(map(str, seq))}'
        detail_as = f'বিন্দুবোৰ {", ".join(map(str, seq))} হয়'
    elif fam == 'dotsdec':
        step = (1, 2)[(j + v) % 2]
        start = (6, 7, 8)[(j + v) % 3]
        seq = [start - step * k for k in range(4)]
        bodies = [shape(kind) + dots(n, r=DOT_R) for n in seq]
        rule = f'The number of dots decreases by {step} at every step'
        detail_en = f'the dots go {", ".join(map(str, seq))}'
        detail_as = f'বিন্দুবোৰ {", ".join(map(str, seq))} হয়'
    elif fam == 'dotsdouble':
        seq = [1, 2, 4, 8]
        bodies = [shape(kind) + dots(n, r=DOT_R) for n in seq]
        rule = 'The number of dots doubles at every step'
        detail_en = 'the dots go 1, 2, 4, 8'
        detail_as = 'বিন্দুবোৰ 1, 2, 4, 8 হয়'
    elif fam == 'dotsconst':
        n = (3, 4, 5)[(j + v) % 3]
        bodies = [shape(kind) + dots(n, r=DOT_R) for _ in range(4)]
        rule = 'The number of dots stays the same at every step'
        detail_en = f'every panel carries the same {n} dots'
        detail_as = f'প্ৰতিখন ফলকতে একে {n} টা বিন্দু থাকে'
    elif fam == 'shadealt':
        first = (j + v) % 2 == 0
        bodies = [shape(kind, fill=DARK if (k % 2 == 0) == first else 'none') for k in range(4)]
        rule = ('The figure alternates between shaded and unshaded at every step' if first
                else 'The figure alternates between unshaded and shaded at every step')
        detail_en = ('the strip opens shaded, then unshaded' if first else 'the strip opens unshaded, then shaded')
        detail_as = ('শাৰীটো ৰঙিনেৰে আৰম্ভ হয়, তাৰ পিছত ৰঙহীন' if first else 'শাৰীটো ৰঙহীনেৰে আৰম্ভ হয়, তাৰ পিছত ৰঙিন')
    elif fam == 'shadeconst':
        on = (j + v) % 2 == 0
        bodies = [shape(kind, fill=DARK if on else 'none') for _ in range(4)]
        rule = 'The figure is shaded at every step' if on else 'The figure is unshaded at every step'
        detail_en = 'no panel changes its shading' if on else 'no panel is shaded at all'
        detail_as = 'কোনো ফলকে ৰং সলনি নকৰে' if on else 'কোনো ফলক ৰঙিন নহয়'
    elif fam == 'sidesup':
        first = 3 + (j + v) % 4
        seq = [first + k for k in range(4)]
        bodies = [poly(ngon(n)) for n in seq]
        rule = 'The number of sides increases by one at every step'
        detail_en = f'the sides go {", ".join(map(str, seq))}'
        detail_as = f'বাহুবোৰ {", ".join(map(str, seq))} হয়'
    elif fam == 'sidesdown':
        first = 8 - (j + v) % 3
        seq = [first - k for k in range(4)]
        bodies = [poly(ngon(n)) for n in seq]
        rule = 'The number of sides decreases by one at every step'
        detail_en = f'the sides go {", ".join(map(str, seq))}'
        detail_as = f'বাহুবোৰ {", ".join(map(str, seq))} হয়'
    elif fam == 'sidesconst':
        n = 5 + (j + v) % 2
        bodies = [poly(ngon(n)) for _ in range(4)]
        rule = 'The number of sides stays the same at every step'
        detail_en = f'every panel is a {n}-sided figure'
        detail_as = f'প্ৰতিখন ফলক {n} বাহুৰ চিত্ৰ'
    elif fam in ('sizeup', 'sizedown'):
        up = fam == 'sizeup'
        first = (26, 30, 24)[(j + v) % 3]
        seq = [first + 8 * k for k in range(4)] if up else [first + 24 - 8 * k for k in range(4)]
        bodies = [shape(kind, r=s) for s in seq]
        rule = ('The size of the figure increases at every step' if up
                else 'The size of the figure decreases at every step')
        detail_en = f'the figures measure {", ".join(map(str, seq))}'
        detail_as = f'চিত্ৰবোৰৰ জোখ {", ".join(map(str, seq))}'
    elif fam == 'turn':
        step = (30, 45, 60, 90, 120, 180)[(j + v) % 6]
        cw = (i + j) % 2 == 0
        base = (i * 31 + 15 * v) % 360
        sign = 1 if cw else -1
        bodies = [arrow((base + sign * step * k) % 360) for k in range(4)]
        rule = f'The arrow turns {step} degrees {"clockwise" if cw else "anticlockwise"} at every step'
        detail_en = f'the arrow points {", ".join(f"{(base + sign * step * k) % 360:.0f}" for k in range(4))}'
        detail_as = f'কাঁড়ডালে {", ".join(f"{(base + sign * step * k) % 360:.0f}" for k in range(4))} দিশলৈ দেখুৱায়'
    else:  # countup
        step = (1, 1, 2)[(j + v) % 3]
        seq = [1 + step * k for k in range(4)]
        bodies = [many(n, kind, 20 if n <= 4 else 13) for n in seq]
        rule = 'The number of figures increases by one at every step'
        detail_en = f'the counts go {", ".join(map(str, seq))}'
        detail_as = f'সংখ্যাবোৰ {", ".join(map(str, seq))} হয়'
    detail_en = f'{detail_en} inside the {kind}'
    detail_as = f'{KIND_AS[kind]}টোৰ ভিতৰত {detail_as}'
    return bodies, rule, detail_en, detail_as


def main():
    global DOT_R
    rng = random.Random(891)
    d = json.load(open(P, encoding='utf8'))
    fams = (['dotsgrow'] * 20 + ['dotsdec'] * 4 + ['dotsdouble'] * 4 + ['dotsconst'] * 4 + ['shadealt'] * 10
            + ['shadeconst'] * 4 + ['sidesup'] * 6 + ['sidesdown'] * 3 + ['sidesconst'] * 2 + ['sizeup'] * 4
            + ['sizedown'] * 2 + ['turn'] * 6)
    rng.shuffle(fams)
    counts, used_fig, used_en, used_as, used_content, problems = {}, set(), set(), set(), set(), []
    fams_all = ['dotsgrow', 'dotsdec', 'dotsdouble', 'dotsconst', 'shadealt', 'shadeconst', 'sidesup', 'sidesdown',
                'sidesconst', 'sizeup', 'sizedown', 'turn', 'countup']
    for i, (q, fam) in enumerate(zip(d, fams)):
        j = counts.get(fam, 0)
        counts[fam] = j + 1
        order = [fam] + [f for f in fams_all if f != fam]
        done = False
        for v in range(240):
            DOT_R = (3.6, 4.4, 5.2)[v % 3]
            fam = order[(v // 60) % len(order)]
            bodies, rule, detail_en, detail_as = build(fam, i, j, v)
            fig = figure(bodies)
            rows = R.read(fig)
            if not R.holds(rule, rows):
                continue
            false_pool = [t for t in POOL if t != rule and R.holds(t, rows) is False]
            if len(false_pool) < 3:
                continue
            picks = random.Random(891 + i).sample(false_pool, 3)
            values = [rule] + picks
            random.Random(900 + i).shuffle(values)
            k = values.index(rule)
            en = (f'{detail_en[0].upper() + detail_en[1:]}, so the series follows one rule and only option '
                  f'{LETTERS[k]} states it: {rule[0].lower() + rule[1:]}.')
            as_ = (f'{detail_as}, গতিকে শাৰীটোৱে এটা নিয়ম মানে আৰু কেৱল {LETTERS[k]} বিকল্পই সেই নিয়মটো কয়: '
                   f'{TEXT[rule]}।')
            # the sentence carries the answer letter, so two rows could otherwise repeat the same question
            content = (detail_en, rule)
            if fig in used_fig or content in used_content or as_ in used_as:
                continue
            done = True
            break
        if not done:
            problems.append(i)
            continue
        used_fig.add(fig)
        used_content.add(content)
        used_en.add(en)
        used_as.add(as_)
        q['fig'] = fig
        q['options'] = [{'en': t, 'as': TEXT[t]} for t in values]
        q['correct'] = k
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} rows rebuilt; per family {counts}; distinct figures {len(used_fig)}, sentences {len(used_en)}; '
          f'problems {problems}')


if __name__ == '__main__':
    main()
