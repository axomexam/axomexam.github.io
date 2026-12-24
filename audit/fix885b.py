#!/usr/bin/env python3
"""Batch 885b: eight rows of the figure-classification bank repeated another row's puzzle.

The figures differ in their markup but not in what a solver sees: same kinds of shape, same paint, same size, same odd
position, same option letter. Each repeat is redrawn with a different base shape (keeping every panel's paint, size and
the odd position), which makes it its own puzzle. Explanations are regenerated afterwards by `fix885.py`.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
from figclass import panels, signature, odd_one
from fix885 import describe

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-classification/question-001.json'
LETTERS = '1234'


def ngon(n, r, cx=50, cy=50, phase=-90):
    return [(cx + r * math.cos(math.radians(phase + 360 * i / n)),
             cy + r * math.sin(math.radians(phase + 360 * i / n))) for i in range(n)]


def shape_svg(kind, r, fill, stroke, phase):
    if kind == 'circle':
        return f'<circle cx="50" cy="50" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="2.6"/>'
    n = {'triangle': 3, 'square': 4, 'pentagon': 5, 'hexagon': 6, 'heptagon': 7, 'octagon': 8}[kind]
    pts = ngon(n, r, phase=phase)
    return (f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="2.6" stroke-linejoin="round"/>')


def panel(x, y, body):
    return (f'<rect x="{x}" y="{y}" width="100" height="100" rx="8" fill="#f8fafc" stroke="#cbd5e1" '
            f'stroke-width="1.4"/><g transform="translate({x},{y})">{body}</g>')


def build(panels_spec):
    """panels_spec: four (body) strings in panel order."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 120" width="468" height="120">'
            '<rect x="1" y="1" width="466" height="118" rx="12" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
            + panel(10, 10, panels_spec[0]) + panel(126, 10, panels_spec[1])
            + panel(242, 10, panels_spec[2]) + panel(358, 10, panels_spec[3]) + '</svg>')


def paint(shape):
    fill = re.search(r'fill=(\S+)', shape['fill']).group(1)
    stroke = re.search(r'stroke=(\S+)', shape['fill']).group(1)
    return fill, stroke


def describe_text(ps, odd, field, letter):
    return describe(ps, odd, field, letter)[0]


CYCLE = ['triangle', 'square', 'pentagon', 'hexagon', 'heptagon', 'octagon', 'circle']


def redraw(ps, field, odd, variant):
    """Same paint, one common size, same odd position; the base shape is what changes."""
    bodies = []
    r = signature(ps[0])['size'] / 2 * 0.95
    for j, p in enumerate(ps):
        fill, stroke = paint(p['shapes'][0])
        if field in ('kinds', 'sides'):
            kind = CYCLE[variant % len(CYCLE)] if j != odd else CYCLE[(variant + 3) % len(CYCLE)]
            if kind == CYCLE[variant % len(CYCLE)]:
                kind = CYCLE[(variant + 4) % len(CYCLE)]
        else:
            kind = CYCLE[variant % len(CYCLE)]
        phase = -90 + (variant * 13 + j * 9) % 360
        body = shape_svg(kind, r, fill, stroke, phase)
        if len(p['shapes']) > 1:
            inner_fill, inner_stroke = paint(p['shapes'][1])
            body += (f'<circle cx="50" cy="50" r="{r * 0.22:.2f}" fill="{inner_fill}" '
                     f'stroke="{inner_stroke}" stroke-width="1.4"/>')
        bodies.append(body)
    return build(bodies)


def main():
    d = json.load(open(P, encoding='utf8'))
    sig = [q['explanation']['en'] for q in d]
    seen = {}
    redrawn = 0
    for i, q in enumerate(d):
        if sig[i] not in seen:
            seen[sig[i]] = i
            continue
        ps = panels(q['fig'])
        odd, field = odd_one(ps)
        for variant in range(1, 12):
            q['fig'] = redraw(ps, field, odd, variant)
            new_ps = panels(q['fig'])
            if len(new_ps) != 4:
                continue
            got = odd_one(new_ps)
            if got != (odd, field):
                continue
            old_kinds = {sh['kind'] for p in ps for sh in p['shapes']}
            if {sh['kind'] for p in new_ps for sh in p['shapes']} == old_kinds:
                continue
            new_sig = describe_text(new_ps, odd, field, q['options'][q['correct']]['en'])
            if new_sig in seen:
                continue
            seen[new_sig] = i
            redrawn += 1
            break
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{redrawn} repeated puzzles redrawn on a different base shape')


if __name__ == '__main__':
    main()
