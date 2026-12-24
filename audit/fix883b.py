#!/usr/bin/env python3
"""Batch 883 part two: rebuild the rows of the embedded-figures bank that repeated another row's puzzle.

Sixty-six rows drew the very same figure (only the scale differed) with the same options, so the bank held 51 puzzles
for 117 questions. Each repeat is now drawn from a different outline and a different chord, the answer follows the
shape that chord closes, and the three distractors are shapes the new figure does not contain. A row is only rebuilt
if its new (figure, options) signature is one no other row uses.
"""
import json
import math
import random
import sys

sys.path.insert(0, 'audit')
import fix883 as F
from embedfig import kinds, prims

P = F.P


def main():
    rng = random.Random(883)
    d = json.load(open(P, encoding='utf8'))

    def sig(q):
        polys, circles, lines = prims(q['fig'])
        return (tuple(tuple(sorted((round(x, 1), round(y, 1)) for x, y in p)) for p in polys),
                tuple((round(c[0], 1), round(c[1], 1), round(c[2], 1)) for c in circles),
                tuple(sorted((tuple(round(v, 1) for v in a), tuple(round(v, 1) for v in b)) for a, b in lines)),
                tuple(F.opt_kind(o['fig']) for o in q['options']))

    seen = {}
    dups = []
    for i, q in enumerate(d):
        s = sig(q)
        if s in seen:
            dups.append(i)
        else:
            seen[s] = i
    print(f'{len(dups)} rows repeat an earlier puzzle')

    def build(n, chord, scale_note=None):
        cx, cy, r = 85.0, 72.0, 52.0
        pts = []
        for i in range(n):
            a = -math.pi / 2 + 2 * math.pi * i / n
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        poly = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        fig = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
               '<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
               f'<polygon points="{poly}" fill="none" stroke="#334155" stroke-width="2.2" stroke-linejoin="round"/>')
        if chord:
            a, b = chord
            fig += (f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" '
                    f'stroke="#334155" stroke-width="2" stroke-linecap="round"/>')
        return fig + '</svg>', pts

    cands = []
    for n in (4, 5, 6, 7, 8, 9, 10, 3):
        for i in range(n):
            for j in range(i + 2, n):
                if i == 0 and j == n - 1:
                    continue
                cands.append((n, (i, j)))

    rebuilt = 0
    for i in dups:
        q = d[i]
        done = False
        for n, chord in cands:
            fig, pts = build(n, chord)
            closed = kinds(fig)
            if len(closed) < 2:
                continue
            inner = [k for k in closed if k != ('ngon', n)]
            if not inner:
                continue
            answer = sorted(inner, key=lambda k: (k[0] != 'ngon', k[1]))[0]
            free = [c for c in F.POOL if c not in closed and c != answer]
            if len(free) < 3:
                continue
            values = [answer] + rng.sample(free, 3)
            rng.shuffle(values)
            opts = [{'option': F.LETTERS[j], 'fig': F.shape_svg(values[j])} for j in range(4)]
            trial = {'fig': fig, 'options': opts, 'correct': values.index(answer)}
            s = sig(trial)
            if s in seen:
                continue
            seen[s] = i
            q['fig'] = fig
            q['options'] = opts
            q['correct'] = trial['correct']
            closed_k = sorted(kinds(fig))
            others = [k for j, k in enumerate(values) if j != q['correct']]
            q['explanation'] = dict(zip(('en', 'as'), F.explain(
                answer, F.LETTERS[q['correct']], 'inner', ('ngon', n), 1, others)))
            rebuilt += 1
            done = True
            break
        if not done:
            print('  could not rebuild row', i)
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{rebuilt} rows redrawn on a new outline and chord')


if __name__ == '__main__':
    main()
