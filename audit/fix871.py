#!/usr/bin/env python3
"""Batch 871: repair the counting-figure bank (adre-grade-3, 56 questions).

Two defects, one of them severe:

  * the 16 "how many squares" figures are drawn as 30 by 25 cells, so the figure holds no square at all while the
    key asks for 5, 14, 55 or 91 - the question cannot be answered from the picture;
  * all 56 explanations restate the number ("The figure has 3 triangles in all") instead of counting.

The keys themselves are right: the triangle and rectangle keys agree with an independent count of the drawn line
work (audit/figcount.py), and every square key equals the square-grid formula for the grid that is drawn.
"""
import itertools
import json
import math
import sys

sys.path.insert(0, 'audit')
from figcount import covered, cross, parse, points_of, TOL

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'
FRAME = ('<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" '
         'stroke-width="1.4"/>')
LINE = ('<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#334155" stroke-width="2" '
        'stroke-linecap="round"/>')


def grid_of(segs):
    xs = sorted({round(p[0], 3) for s in segs for p in s})
    ys = sorted({round(p[1], 3) for s in segs for p in s})
    return xs, ys


def square_figure(m, n):
    """A grid of m by n unit squares, centred, with cells that are actually square."""
    cell = min(30.0, (170 - 34) / m, (140 - 34) / n)
    w, h = m * cell, n * cell
    x0, y0 = (170 - w) / 2, (140 - h) / 2
    out = [FRAME]
    for r in range(n + 1):
        y = round(y0 + r * cell, 3)
        out.append(LINE.format(x1=round(x0, 3), y1=y, x2=round(x0 + w, 3), y2=y))
    for c in range(m + 1):
        x = round(x0 + c * cell, 3)
        out.append(LINE.format(x1=x, y1=round(y0, 3), x2=x, y2=round(y0 + h, 3)))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">' + \
        ''.join(out) + '</svg>'


def count_squares(m, n):
    return sum((m - k + 1) * (n - k + 1) for k in range(1, min(m, n) + 1))


def triangles(segs):
    pts = points_of(segs)
    out = []
    for a, b, c in itertools.combinations(pts, 3):
        if abs(cross(a, b, c)) < TOL:
            continue
        if covered(a, b, segs) and covered(b, c, segs) and covered(c, a, segs):
            out.append((a, b, c))
    return out


def breakdown(tris):
    """Group the triangles by the height of the horizontal side they stand on, then by how wide it is."""
    levels = {}
    for t in tris:
        flat = None
        for i in range(3):
            p, q = t[i], t[(i + 1) % 3]
            if abs(p[1] - q[1]) < TOL:
                flat = (round(p[1], 3), abs(p[0] - q[0]))
                break
        if flat is None:
            continue
        levels.setdefault(flat[0], []).append(round(flat[1], 3))
    return levels


def words(n):
    return {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight',
            9: 'nine', 10: 'ten'}.get(n, str(n))


def as_words(n):
    return {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ', 9: 'ন', 10: 'দহ'}.get(
        n, str(n))


def main():
    data = parse(P)
    changed_sq = 0
    for q, segs in data:
        if 'square' not in q['q']['en']:
            continue
        xs, ys = grid_of(segs)
        m, n = len(xs) - 1, len(ys) - 1
        key = int(q['options'][q['correct']]['en'])
        assert count_squares(m, n) == key, (m, n, key)
        q['fig'] = square_figure(m, n)
        changed_sq += 1

    out = []
    for q, segs in data:
        if 'triangle' in q['q']['en']:
            tris = triangles(segs)
            key = int(q['options'][q['correct']]['en'])
            assert len(tris) == key, (q['id'], len(tris), key)
            levels = breakdown(tris)
            bottom = max(levels)
            parts = sorted(levels[bottom])
            unit = min(parts)
            groups = []
            for width in sorted(set(parts)):
                groups.append((int(round(width / unit)), parts.count(width)))
            en = [f'The base is cut into {words(len(groups) and max(g[0] for g in groups))} equal parts, and a '
                  f'triangle standing on the base is fixed by two points on it. ']
            en.append('Counting by width: ' + ', '.join(f'{c} of {words(w)} part' + ('s' if w > 1 else '')
                                                        for w, c in groups) +
                      f', which gives {sum(c for _, c in groups)}.')
            for level in sorted(levels, reverse=True):
                if level == bottom:
                    continue
                ws = sorted(levels[level])
                u = min(ws)
                g = [(int(round(w / u)), ws.count(w)) for w in sorted(set(ws))]
                en.append(f' The line drawn higher up adds ' + ', '.join(
                    f'{c} of {words(w)} part' + ('s' if w > 1 else '') for w, c in g) + '.')
            en.append(f' The total is {key}.')
            en = ''.join(en)
            as_ = (f'ভূমিক ৰেখাখণ্ড {as_words(max(g[0] for g in groups))} টা সমান ভাগত বিভক্ত, আৰু ভূমিৰ ওপৰত থকা '
                   f'ত্ৰিভুজ দুটা বিন্দুৱে নিৰ্ধাৰণ কৰে। প্ৰস্থ অনুসৰি: ' +
                   ', '.join(f'{as_words(w)} ভাগৰ {c} টা' for w, c in groups) +
                   f', মুঠ {sum(c for _, c in groups)} টা। ')
            for level in sorted(levels, reverse=True):
                if level == bottom:
                    continue
                ws = sorted(levels[level])
                u = min(ws)
                g = [(int(round(w / u)), ws.count(w)) for w in sorted(set(ws))]
                as_ += 'ওপৰৰ ৰেখাই ' + ', '.join(f'{as_words(w)} ভাগৰ {c} টা' for w, c in g) + ' যোগ কৰে। '
            as_ += f'মুঠ {key} টা।'
        elif 'square' in q['q']['en']:
            xs, ys = grid_of(parse_fig(q['fig']))
            m, n = len(xs) - 1, len(ys) - 1
            key = int(q['options'][q['correct']]['en'])
            steps = [(k, (m - k + 1) * (n - k + 1)) for k in range(1, min(m, n) + 1)]
            if len(steps) == 1:
                en = (f'The grid is one square wide and {max(m, n)} long, so no square larger than a single cell '
                      f'can sit inside it. The {max(m, n)} cells are each one square, and the total is {key}.')
                as_ = (f'জালখন এটা বৰ্গ বহল আৰু {max(m, n)} টা দীঘল, গতিকে এটা কোঠালিতকৈ ডাঙৰ বৰ্গ ইয়াত '
                       f'নাথাকে। {max(m, n)} টা কোঠালিৰ প্ৰতিটোৱে এটা বৰ্গ, মুঠ {key} টা।')
            else:
                en = (f'The figure is a grid of {m} columns and {n} rows of unit squares. A square of side one: '
                      f'{m} × {n} = {steps[0][1]}. ' +
                      '; '.join(f'side {k}: {m - k + 1} × {n - k + 1} = {c}' for k, c in steps[1:]) +
                      f'. The total is {key}.')
                as_ = (f'চিত্ৰখন {m} স্তম্ভ আৰু {n} শাৰীৰ একক বৰ্গৰ জাল। এক একক বাহুৰ বৰ্গ: {m} × {n} = '
                       f'{steps[0][1]}। ' +
                       '; '.join(f'{k} একক বাহু: {m - k + 1} × {n - k + 1} = {c}' for k, c in steps[1:]) +
                       f'। মুঠ {key} টা।')
        else:
            xs, ys = grid_of(segs)
            m, n = len(xs) - 1, len(ys) - 1
            key = int(q['options'][q['correct']]['en'])
            v, h = m + 1, n + 1
            assert (v * (v - 1) // 2) * (h * (h - 1) // 2) == key, (m, n, key)
            en = (f'The figure has {v} vertical and {h} horizontal lines. Every rectangle is fixed by two vertical '
                  f'and two horizontal lines, so the count is C({v},2) × C({h},2) = {v * (v - 1) // 2} × '
                  f'{h * (h - 1) // 2} = {key}.')
            as_ = (f'চিত্ৰখনত {v} টা উলম্ব আৰু {h} টা অনুভূমিক ৰেখা আছে। প্ৰতিটো আয়ত দুটা উলম্ব আৰু দুটা অনুভূমিক '
                   f'ৰেখাই নিৰ্ধাৰণ কৰে, গতিকে C({v},2) × C({h},2) = {v * (v - 1) // 2} × {h * (h - 1) // 2} = {key}।')
        q['explanation'] = {'en': en, 'as': as_}
        out.append(q)

    json.dump(out, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(out)} questions written, {changed_sq} square figures redrawn')


def parse_fig(svg):
    import re
    segs = []
    for m in re.finditer(r'<line\b([^>]*)/?>', svg):
        a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
        segs.append(((float(a['x1']), float(a['y1'])), (float(a['x2']), float(a['y2']))))
    return segs


if __name__ == '__main__':
    main()
