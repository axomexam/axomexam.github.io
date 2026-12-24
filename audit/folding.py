#!/usr/bin/env python3
"""Work out a fold-and-punch pattern from the drawing.

The sheet is the square between (18, 18) and (168, 168); a crease is a dashed line, a punch a small circle. Punching
through folded paper marks every layer, so the unfolded sheet shows the orbit of the punched point under reflection in
each crease, kept inside the sheet. The checker compares that orbit with the holes drawn in each option and demands that
exactly one option shows it.
"""
import json
import re
import sys

SHEET = (18.0, 18.0, 168.0, 168.0)
CREASE = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*dasharray')
HOLE = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"')


def creases(fig):
    out = []
    for x1, y1, x2, y2 in CREASE.findall(fig):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        if abs(x1 - x2) < 0.5:
            out.append(('v', x1))
        elif abs(y1 - y2) < 0.5:
            out.append(('h', y1))
    return out


def holes(fig):
    return [(round(float(x), 1), round(float(y), 1)) for x, y, r in HOLE.findall(fig) if float(r) < 12]


def inside(p):
    return SHEET[0] - 0.5 <= p[0] <= SHEET[2] + 0.5 and SHEET[1] - 0.5 <= p[1] <= SHEET[3] + 0.5


def unfold(punched, folds):
    """The set of holes an unfolded sheet shows."""
    seen = {p for p in punched if inside(p)}
    frontier = set(seen)
    while frontier:
        new = set()
        for x, y in frontier:
            for kind, at in folds:
                q = (round(2 * at - x, 1), y) if kind == 'v' else (x, round(2 * at - y, 1))
                if inside(q) and q not in seen:
                    new.add(q)
        seen |= new
        frontier = new
    return seen


def expected(fig):
    return unfold(holes(fig), creases(fig))


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = 0
    for i, q in enumerate(d):
        want = expected(q['fig'])
        got = [set(holes(o['fig'])) for o in q['options']]
        hits = [j for j in range(4) if got[j] == want]
        if not hits:
            bad += 1
            print(f'[{i}] no option shows the unfolded pattern {sorted(want)}: options {[sorted(g) for g in got]}')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} shows {sorted(got[q["correct"]])}, the unfolded pattern is {sorted(want)} '
                  f'and appears in {hits}')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options show the unfolded pattern: {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | wrong: {bad} | ambiguous: {amb} of {len(d)}')


if __name__ == '__main__':
    main()
