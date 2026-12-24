#!/usr/bin/env python3
"""Batch 877 part four: give the repeated net questions a genuinely new net.

Eight net questions were printed twice with the same net and the same target. Renumbering that net would not help
because the available targets on it are used up, so each repeat gets a freshly drawn valid net: a random hexomino
that folds into a cube, with the asked number placed on one face and the correct opposite on the face it folds
against. The stem, the options and the key stay exactly as printed.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'
CELL = 46
MARGIN = 6


def fold(cells):
    """Normal of every square when the hexomino is folded, or None when it does not close into a cube."""
    cells = sorted(cells)
    start = cells[0]
    frames = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    todo = [start]
    while todo:
        cell = todo.pop()
        r, d, n = frames[cell]
        for (di, dj), (nr, nd, nn) in (
                ((1, 0), ((-n[0], -n[1], -n[2]), d, r)),
                ((-1, 0), (n, d, (-r[0], -r[1], -r[2]))),
                ((0, 1), (r, (-n[0], -n[1], -n[2]), d)),
                ((0, -1), (r, n, (-d[0], -d[1], -d[2])))):
            nb = (cell[0] + di, cell[1] + dj)
            if nb in cells and nb not in frames:
                frames[nb] = (nr, nd, nn)
                todo.append(nb)
    if len(frames) != 6:
        return None
    normals = {c: f[2] for c, f in frames.items()}
    if len(set(normals.values())) != 6:
        return None
    return normals


def random_net(rng, target, opposite):
    """A random valid net numbered so that `target` and `opposite` land on opposite faces."""
    while True:
        cells = {(0, 0)}
        while len(cells) < 6:
            c = rng.choice(sorted(cells))
            di, dj = rng.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            cells.add((c[0] + di, c[1] + dj))
        cells = sorted(cells)
        normals = fold(set(cells))
        if not normals:
            continue
        a = rng.choice(cells)
        b = [c for c in cells if normals[c] == tuple(-x for x in normals[a])][0]
        rest = [x for x in range(1, 7) if x not in (target, opposite)]
        rng.shuffle(rest)
        num = {a: target, b: opposite}
        for c in cells:
            if c not in num:
                num[c] = rest.pop()
        return cells, num


def net_svg(cells, num):
    xs = [c[0] for c in cells]
    ys = [c[1] for c in cells]
    w = (max(xs) - min(xs) + 1) * CELL + 2 * MARGIN
    h = (max(ys) - min(ys) + 1) * CELL + 2 * MARGIN
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 2}" height="{h * 2}" '
             f'role="img" aria-label="cube net">',
             f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="10" fill="none" stroke="#e2e8f0"/>']
    for c in cells:
        x = MARGIN + (c[0] - min(xs)) * CELL
        y = MARGIN + (c[1] - min(ys)) * CELL
        parts.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="#f8fafc" stroke="#334155" '
                     f'stroke-width="2"/>')
        parts.append(f'<text x="{x + CELL // 2}" y="{y + CELL // 2 + 8}" font-size="24" font-family="Arial, '
                     f'Helvetica, sans-serif" font-weight="700" text-anchor="middle" fill="#334155">'
                     f'{num[c]}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def main():
    rng = random.Random(877)
    d = json.load(open(P, encoding='utf8'))
    groups = {}
    for i, q in enumerate(d):
        s = q['q']['en']
        if 'net of a cube' in s and 'opposite' in s:
            t = re.search(r'opposite (\d)', s).group(1)
            groups.setdefault((q['fig'], t), []).append(i)
    n = 0
    for (_fig, t), idx in groups.items():
        if len(idx) < 2:
            continue
        for i in idx[1:]:
            q = d[i]
            opp = int(q['options'][q['correct']]['en'])
            cells, num = random_net(rng, int(t), opp)
            fig = net_svg(cells, num)
            pairs = net_pairs(fig)
            if not pairs or pairs.get(int(t)) != opp:
                print(f'  row {i}: drawn net did not fold as intended, skipped')
                continue
            q['fig'] = fig
            pl = '; '.join(f'{a} faces {b}' for a, b in sorted(pairs.items()) if a < b)
            q['explanation'] = {
                'en': (f'Folding the net along its edges brings two squares face to face at a time, and the fold '
                       f'pairs the squares as {pl}. So the square carrying {t} ends up facing the square carrying '
                       f'{opp}. The three pairs use all six numbers, so each number has exactly one opposite and '
                       f'the fold alone decides which.'),
                'as': (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                       f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {t} থকা বৰ্গটো {opp} থকা বৰ্গটোৰ বিপৰীত হয়। '
                       f'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে।')}
            n += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{n} repeated net questions given a freshly drawn net')


if __name__ == '__main__':
    main()
