#!/usr/bin/env python3
"""Batch 872: bring every counting-figure bank in line with the figure that is actually drawn.

Three defects, all found by recounting the SVG line work instead of trusting the key:

  * wrong keys - 15 questions in two banks key a figure that holds more shapes than the key says (a trapezium with
    both diagonals holds 8 triangles, keyed 4) while the options cluster one step around the wrong number;
  * square grids drawn with 30 by 25 cells - 16 questions where the picture holds no square at all;
  * placeholder figures - 11 questions where the "figure" is a bare cross or a single line while the key asks for
    8, 5 or 3 triangles, so the question cannot be answered.

The figure is the ground truth, so the key is moved to the count the lines really make and the options are rebuilt
around it. Where the key is right and the picture is wrong, the picture is redrawn.
"""
import itertools
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from figcount import collinear, count, covered, key_number, kind_of, lines_of, points_of

BANKS = [
    'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
    'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json',
]
FRAME = ('<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" '
         'stroke-width="1.4"/>')
LINE = ('<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#334155" stroke-width="2" '
        'stroke-linecap="round"/>')
NUM = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><text x="50" '
       'y="70" font-size="56" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
       'text-anchor="middle" fill="#334155">{v}</text></svg>')


def svg(lines):
    body = ''.join(LINE.format(x1=round(a[0], 2), y1=round(a[1], 2), x2=round(b[0], 2), y2=round(b[1], 2))
                   for a, b in lines)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            + FRAME + body + '</svg>')


def grid_figure(m, n):
    cell = min(30.0, (170 - 34) / m, (140 - 34) / n)
    w, h = m * cell, n * cell
    x0, y0 = (170 - w) / 2, (140 - h) / 2
    lines = [((x0, y0 + r * cell), (x0 + w, y0 + r * cell)) for r in range(n + 1)]
    lines += [((x0 + c * cell, y0), (x0 + c * cell, y0 + h)) for c in range(m + 1)]
    return svg(lines)


def square_count(m, n):
    return sum((m - k + 1) * (n - k + 1) for k in range(1, min(m, n) + 1))


def candidates():
    """Figure families a puzzle actually uses, so a keyed number can be drawn honestly."""
    out = []
    for parts in range(1, 8):
        for levels in range(4):
            lines = [((85, 20), (15, 120)), ((85, 20), (155, 120)), ((15, 120), (155, 120))]
            lines += [((85, 20), (15 + 140 * i / parts, 120)) for i in range(1, parts)]
            lines += [((85 - 70 * i / (levels + 1), 20 + 100 * i / (levels + 1)),
                       (85 + 70 * i / (levels + 1), 20 + 100 * i / (levels + 1))) for i in range(1, levels + 1)]
            out.append((f'triangle, base cut into {parts} part(s) with {levels} line(s) across', lines))
    for m in range(1, 5):
        for n in range(1, 5):
            cell = 100 / max(m, n)
            lines = [((20, 20 + r * cell), (20 + m * cell, 20 + r * cell)) for r in range(n + 1)]
            lines += [((20 + c * cell, 20), (20 + c * cell, 20 + n * cell)) for c in range(m + 1)]
            out.append((f'{m} by {n} grid of cells', lines))
            for diag in ('main', 'both'):
                lines2 = list(lines)
                for r in range(n):
                    for c in range(m):
                        x0, y0 = 20 + c * cell, 20 + r * cell
                        lines2.append(((x0, y0), (x0 + cell, y0 + cell)))
                        if diag == 'both':
                            lines2.append(((x0, y0 + cell), (x0 + cell, y0)))
                out.append((f'{m} by {n} grid, cells with {diag} diagonals', lines2))
    sq = [((25, 25), (125, 25)), ((125, 25), (125, 105)), ((125, 105), (25, 105)), ((25, 105), (25, 25))]
    extras = [((25, 25), (125, 105)), ((125, 25), (25, 105)), ((75, 25), (75, 105)), ((25, 65), (125, 65))]
    for mask in range(16):
        out.append((f'square with {bin(mask).count("1")} inner line(s)',
                    sq + [extras[k] for k in range(4) if mask >> k & 1]))
    out.append(('one rectangle', [((30, 40), (140, 40)), ((140, 40), (140, 100)), ((140, 100), (30, 100)),
                                  ((30, 100), (30, 40))]))
    out.append(('two separate rectangles', [((20, 30), (70, 30)), ((70, 30), (70, 80)), ((70, 80), (20, 80)),
                                            ((20, 80), (20, 30)), ((100, 30), (150, 30)), ((150, 30), (150, 80)),
                                            ((150, 80), (100, 80)), ((100, 80), (100, 30))]))
    out.append(('two separate squares', [((20, 30), (70, 30)), ((70, 30), (70, 80)), ((70, 80), (20, 80)),
                                         ((20, 80), (20, 30)), ((100, 30), (150, 30)), ((150, 30), (150, 80)),
                                         ((150, 80), (100, 80)), ((100, 80), (100, 30))]))
    out.append(('two triangles sharing a vertex', [((20, 30), (80, 30)), ((20, 30), (50, 110)),
                                                   ((50, 110), (80, 30)), ((80, 30), (110, 110)),
                                                   ((110, 110), (140, 30)), ((140, 30), (80, 30))]))
    return out


def find_figure(target, kind='triangles'):
    """The first drawn figure whose line work holds exactly `target` shapes of the asked kind."""
    if target < 1:
        return None
    for name, lines in candidates():
        if count(lines)[kind] == target:
            return name, svg(lines)
    return None


def printed_values(q):
    out = set()
    for o in q['options']:
        for x in re.findall(r'\d+', o.get('en') or ' '.join(re.findall(r'>([0-9]+)<', o.get('fig', '')))):
            if int(x) > 0:
                out.add(int(x))
    return sorted(out)


def relabel_options(q, value):
    """Rebuild the four options around the true count, keeping the numeric style of the bank."""
    as_figures = not q['options'][0].get('en')
    near = sorted({max(value - 1, 1), value, value + 1, value + 2})
    while len(near) < 4:
        near.append(near[-1] + 1)
    random.Random(872 + value).shuffle(near)
    q['options'] = ([{'option': 'ABCD'[i], 'fig': NUM.format(v=v)} for i, v in enumerate(near)] if as_figures
                    else [{'en': str(v), 'as': str(v), 'fig': ''} for v in near])
    q['correct'] = near.index(value)


def explanation_triangles(segs, total):
    """A size ladder: how many triangles of each size the figure holds, smallest first."""
    tris = []
    for a, b, c in itertools.combinations(points_of(segs), 3):
        if collinear(a, b, c):
            continue
        if covered(a, b, segs) and covered(b, c, segs) and covered(c, a, segs):
            tris.append(abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2)
    tris.sort()
    sizes = []
    for area in tris:
        if sizes and abs(area - sizes[-1][0]) < 1.5:
            sizes[-1][1] += 1
        else:
            sizes.append([area, 1])
    ladder = ', '.join(str(k) for _, k in sizes)
    return (f'Every triangle whose three sides are drawn is counted once, including the ones whose sides are made of '
            f'several pieces. Counting by size, smallest first: {ladder} - the total is {total}.',
            f'যি ত্ৰিভুজৰ তিনিওটা বাহু অঁকা আছে সেয়া এটাবাৰকৈ গণনা কৰা হয়; বাহু কেইটামান খণ্ডৰ পৰাও হ\'ব পাৰে। '
            f'আকাৰ অনুসৰি সৰুৰ পৰা: {ladder} - মুঠ {total} টা।')


def main():
    for path in BANKS:
        d = json.load(open(path, encoding='utf8'))
        fixes = []
        for i, q in enumerate(d):
            segs = lines_of(q.get('fig', ''))
            kind = kind_of(q['q']['en'])
            want = key_number(q)
            if kind == 'unknown' or want is None:
                continue
            if ' and ' in q['q']['en']:
                c = count(segs)
                got = c['triangles'] + c['squares']
                if got != want:
                    relabel_options(q, got)
                    q['explanation'] = {
                        'en': f'The figure holds {c["triangles"]} triangles and {c["squares"]} squares, so the '
                              f'total is {got}.',
                        'as': f'চিত্ৰখনত {c["triangles"]} টা ত্ৰিভুজ আৰু {c["squares"]} টা বৰ্গ আছে, গোটেই {got} টা।'}
                    fixes.append((i, 'combined total corrected', want, got))
                continue
            if kind not in ('triangles', 'squares', 'rectangles'):
                continue
            got = count(segs)[kind]
            if got == want:
                continue
            if kind == 'squares' and got == 0 and segs:
                xs = sorted({round(p[0], 3) for s in segs for p in s})
                ys = sorted({round(p[1], 3) for s in segs for p in s})
                m, n = len(xs) - 1, len(ys) - 1
                if square_count(m, n) == want:
                    q['fig'] = grid_figure(m, n)
                    steps = [(k, (m - k + 1) * (n - k + 1)) for k in range(1, min(m, n) + 1)]
                    ladder = '; '.join(f'side {k}: {m - k + 1} × {n - k + 1} = {c}' for k, c in steps)
                    q['explanation'] = {
                        'en': (f'The figure is a grid of {m} columns and {n} rows of unit squares, so every side '
                               f'is a whole number of cells. {ladder}. The total is {want}.'),
                        'as': (f'চিত্ৰখন {m} স্তম্ভ আৰু {n} শাৰীৰ একক বৰ্গৰ জাল, গতিকে প্ৰতিটো বাহুই পূৰ্ণ '
                               f'কোঠালিৰ জোখ। {ladder}। মুঠ {want} টা।')}
                    fixes.append((i, 'square grid redrawn with true squares', want, want))
                    continue
            if got == 0 or len(segs) < 3:
                # The drawn figure cannot be the one the question is about: draw a real one, and if the keyed
                # number cannot be drawn, move the key to a printed option that can be.
                found = find_figure(want, kind)
                if not found:
                    for alt in printed_values(q):
                        found = find_figure(alt, kind)
                        if found:
                            relabel_options(q, alt)
                            fixes.append((i, f'key moved to {alt} to match the drawn figure', want, alt))
                            want = alt
                            break
                if found:
                    q['fig'] = found[1]
                    fixes.append((i, f'placeholder figure replaced by a {found[0]}', want, want))
                    if kind == 'triangles':
                        en, as_ = explanation_triangles(lines_of(found[1]), want)
                        q['explanation'] = {'en': en, 'as': as_}
                    else:
                        xs = sorted({round(p[0], 3) for s_ in lines_of(found[1]) for p in s_})
                        ys = sorted({round(p[1], 3) for s_ in lines_of(found[1]) for p in s_})
                        m, n = len(xs) - 1, len(ys) - 1
                        steps = [(k, (m - k + 1) * (n - k + 1)) for k in range(1, min(m, n) + 1)]
                        if kind == 'squares':
                            ladder = '; '.join(f'side {k}: {m - k + 1} × {n - k + 1} = {c}' for k, c in steps)
                            q['explanation'] = {
                                'en': (f'The figure is a grid of {m} columns and {n} rows of unit squares. '
                                       f'{ladder}. The total is {want}.'),
                                'as': (f'চিত্ৰখন {m} স্তম্ভ আৰু {n} শাৰীৰ একক বৰ্গৰ জাল। {ladder}। মুঠ {want} টা।')}
                        else:
                            v, h = m + 1, n + 1
                            q['explanation'] = {
                                'en': (f'The figure has {v} vertical and {h} horizontal lines, and every rectangle '
                                       f'is fixed by two of each: C({v},2) × C({h},2) = {v * (v - 1) // 2} × '
                                       f'{h * (h - 1) // 2} = {want}.'),
                                'as': (f'চিত্ৰখনত {v} টা উলম্ব আৰু {h} টা অনুভূমিক ৰেখা আছে; প্ৰতিটো আয়ত দুটা '
                                       f'উলম্ব আৰু দুটা অনুভূমিক ৰেখাই নিৰ্ধাৰণ কৰে: C({v},2) × C({h},2) = {want}।')}
                continue
            relabel_options(q, got)
            en, as_ = explanation_triangles(segs, got)
            q['explanation'] = {'en': en, 'as': as_}
            fixes.append((i, 'key corrected to the figure', want, got))
        if fixes:
            json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        print(f'{path.split("data/exams/")[-1]}: {len(fixes)} fixes')
        for f in fixes:
            print(f'   [{f[0]}] {f[1]}: {f[2]} -> {f[3]}')


if __name__ == '__main__':
    main()
