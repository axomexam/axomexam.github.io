#!/usr/bin/env python3
"""Check a pattern-completion row: a strip of four panels, the fifth figure is the answer.

The strip is drawn as 100-unit cells with no extra scale, so the same feature reader the series bank uses applies: each
panel is reduced to its dots, figures, sides, shading, size and arrow direction, every feature that changes is carried
on by its own step, and exactly one option may match.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from figmatrix import _shapes
from figseries import continue_series, features, match

PANEL = re.compile(r'<rect x="(\d+)" y="(10)" width="100" height="100"')


def panels(fig):
    marks = [(int(a), int(b)) for a, b in PANEL.findall(fig)]
    out = []
    for k, (x, y) in enumerate(marks):
        start = fig.index(f'<rect x="{x}" y="{y}"')
        end = fig.index(f'<rect x="{marks[k + 1][0]}" y="{marks[k + 1][1]}"') if k + 1 < len(marks) else len(fig)
        shapes = _shapes(fig[start:end])
        for s in shapes:
            s['pts'] = [(px - x, py - y) for px, py in s['pts']]
        out.append(shapes)
    return out


def series(fig):
    return [features(sh, 1.0) for sh in panels(fig)]


def option_features(option):
    return features(_shapes(option['fig']), 1.0)


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = none = 0
    for i, q in enumerate(d):
        pred, rules = continue_series(series(q['fig']))
        hits = [j for j, o in enumerate(q['options']) if match(pred, option_features(o))]
        if not rules:
            none += 1
            print(f'[{i}] no progression found across {len(panels(q["fig"]))} panels')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} does not fit {pred}; matching {hits} (rules {rules})')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options fit {pred}: {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | wrong: {bad} | ambiguous: {amb} | no rule: {none} of {len(d)}')


if __name__ == '__main__':
    main()
