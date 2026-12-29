#!/usr/bin/env python3
"""Batch 1242, RRB NTPC pattern completion: rewrite all 70 explanations from the grid itself.

Each row's text names the grid size, the empty cell, the step at which a figure repeats, the cell that
already carries the answer and the figure it holds, then names one option that fails. Both languages are
built from the same numbers, so the digits gate holds and no two rows share a sentence.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patterncheck as pc
import render

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/pattern-completion/question-001.json'

NAME = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'),
        6: ('hexagon', 'ষড়ভুজ'), 8: ('octagon', 'অষ্টভুজ'), 10: ('decagon', 'দশভুজ'),
        12: ('dodecagon', 'দ্বাদশভুজ')}
BULGE = {0: ('right', 'সোঁ'), 90: ('down', 'তল'), 180: ('left', 'বাওঁ'), 270: ('up', 'ওপৰ'),
         360: ('right', 'সোঁ')}


def name(fig):
    kind = fig[0]
    if kind == 'polygon':
        n = fig[1]
        return NAME.get(n, (f'{n} sided polygon', f'{n} বাহুৰ বহুভুজ'))
    if kind == 'circle':
        return (f'circle of radius {fig[1]}', f'{fig[1]} ব্যাসাৰ্ধৰ বৃত্ত')
    if kind == 'half disc':
        d_en, d_as = BULGE.get(int(fig[1]) % 360, ('sideways', 'কাষলৈ'))
        return (f'shaded half disc bulging {d_en}', f'{d_as}লৈ ফুলা ছাঁ দিয়া আধা বৃত্ত')
    if kind == 'cross':
        slanted = any(a not in (0, 90) for a in fig[1])
        return ('slanted cross', 'হেলনীয়া ক্ৰছ') if slanted else ('upright cross', 'থিয় ক্ৰছ')
    return ('line', 'ৰেখা')


def step_text(step):
    dr, dc = step
    if dr == 0:
        unit = 'column' if abs(dc) == 1 else 'columns'
        return (f'{abs(dc)} {unit} {"across" if dc > 0 else "back"} in the same row',
                f'একে শাৰীত {abs(dc)} কলম {"সোঁফালে" if dc > 0 else "বাওঁফালে"}')
    if dc == 0:
        unit = 'row' if abs(dr) == 1 else 'rows'
        return (f'{abs(dr)} {unit} {"down" if dr > 0 else "up"} in the same column',
                f'একে স্তম্ভত {abs(dr)} শাৰী {"তললৈ" if dr > 0 else "ওপৰলৈ"}')
    return (f'{abs(dr)} row{"s" if abs(dr) > 1 else ""} {"down" if dr > 0 else "up"} and '
            f'{abs(dc)} column{"s" if abs(dc) > 1 else ""} {"across" if dc > 0 else "back"}',
            f'{abs(dr)} শাৰী {"তললৈ" if dr > 0 else "ওপৰলৈ"} আৰু {abs(dc)} কলম '
            f'{"সোঁফালে" if dc > 0 else "বাওঁফালে"}')


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, row in enumerate(qs):
        g, rows, cols = pc.grid(pc.cells(row['fig']))
        e = [k for k, v in g.items() if v[0] == 'empty'][0]
        found, src = {}, {}
        for dr, dc in pc.STEPS:
            pairs, ok = 0, True
            for (r, c), f in g.items():
                if f[0] in ('empty', 'blank'):
                    continue
                q = (r + dr, c + dc)
                if q in g and g[q][0] not in ('empty', 'blank'):
                    pairs += 1
                    if g[q] != f:
                        ok = False
                        break
            if not ok or pairs < 2:
                continue
            for d, s in (((dr, dc), (e[0] - dr, e[1] - dc)), ((-dr, -dc), (e[0] + dr, e[1] + dc))):
                if s in g and g[s][0] not in ('empty', 'blank'):
                    found[d] = g[s]
                    src[d] = s
        best = min(found, key=lambda d: (abs(d[0]) + abs(d[1]), d))
        want = found[best]
        s = src[best]
        en_step, as_step = step_text(best)
        en_name, as_name = name(want)
        letter = row['options'][row['correct']]['option']
        wrong = None
        for j, o in enumerate(row['options']):
            if j != row['correct']:
                wrong = (o['option'], name(pc.figure(o['fig'])))
                break
        wl, (w_en, w_as) = wrong
        en = (f'The grid has {rows} rows and {cols} columns, and a figure repeats {en_step}, so the cell at '
              f'row {e[0] + 1}, column {e[1] + 1} has to carry what already sits at row {s[0] + 1}, column '
              f'{s[1] + 1}, which is the {en_name}. That makes option {letter} the answer, while option {wl} '
              f'shows a {w_en} and does not repeat at that step. Check: \'the empty cell takes the '
              f'{en_name}.\'')
        as_ = (f'গ্ৰিডত {rows} শাৰী আৰু {cols} কলম আছে, আৰু এটা চিত্ৰ {as_step} পুনৰায় আহে, সেয়ে {e[0] + 1} '
               f'নং শাৰীৰ {e[1] + 1} নং কলমত সেই চিত্ৰই থাকিব যি {s[0] + 1} নং শাৰীৰ {s[1] + 1} নং কলমত '
               f'আছে, অৰ্থাৎ {as_name}। সেয়ে বিকল্প {letter} শুদ্ধ, আনহাতে বিকল্প {wl} ত {w_as} আছে যি '
               f'সেই খোজত পুনৰায় নাহে। পৰীক্ষা: \'খালী কলমত {as_name} থাকে।\'')
        row['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'rewrote {len(qs)} explanations')


if __name__ == '__main__':
    main()
