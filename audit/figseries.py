#!/usr/bin/env python3
"""Read a figure series and work out which option comes next.

Each panel is reduced to what a solver can follow: the direction of the arrow, how many dots or figures it holds, how
many sides the main shape has, whether it is shaded, and where a red marker sits. A feature that changes across the
panels is continued by its own step (a constant turn, a constant increase, or an alternation), and only one option may
match every continued feature.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
from figmatrix import _shapes, _size, _regular, tile_scale

PANEL = re.compile(r'<rect x="(\d+)" y="(10)" width="110" height="110"')
TOL = 0.12


def panels(fig):
    """Every drawn panel, with the panel origin subtracted."""
    marks = [(int(m.group(1)), int(m.group(2))) for m in PANEL.finditer(fig)]
    out = []
    for k, (x, y) in enumerate(marks):
        start = fig.index(f'<rect x="{x}" y="{y}"')
        end = fig.index(f'<rect x="{marks[k + 1][0]}" y="{marks[k + 1][1]}"') if k + 1 < len(marks) else len(fig)
        fragment = fig[start:end]
        shapes = _shapes(fragment)
        for s in shapes:
            s['pts'] = [(px - x, py - y) for px, py in s['pts']]
        out.append((shapes, tile_scale(fragment)))
    return out


def features(shapes, tile=1.0):
    dots = [s for s in shapes if s['kind'] == 'circle' and s['r'] <= 9]
    red = [s for s in shapes if s['kind'] == 'circle' and s['r'] <= 9 and 'ef4444' in s['fill']]
    body = [s for s in shapes if s not in dots]
    polys = [s for s in body if s['kind'] in ('poly', 'polyline')]
    big = max(body, key=_size, default=None)
    arrow = _arrow(body)
    corner = 0
    if red:
        cx, cy = red[0]['pts'][0]
        # clockwise ring: 0 north-east, 1 south-east, 2 south-west, 3 north-west
        corner = 0 if (cx >= 50 and cy < 50) else 1 if cx >= 50 else 2 if cy >= 50 else 3
    return {'dots': len(dots), 'reds': len(red), 'count': len(body),
            'arrow': 1 if any(s['kind'] == 'line' for s in body) else 0,
            'sides': max([s['sides'] for s in polys], default=0),
            'shaded': 1 if big is not None and big['fill'] != 'none' else 0,
            'size': round(_size(big) / tile, 1) if big is not None else 0.0,
            'angle': round(arrow, 0), 'corner': corner,
            'regular': 1 if big is not None and _regular(big) else 0}


def _arrow(body):
    """Direction of the arrow: the line from the tail to the filled tip."""
    lines = [s for s in body if s['kind'] == 'line']
    filled = [s for s in body if s['kind'] == 'poly' and s['fill'] != 'none' and s['sides'] == 3]
    if not lines:
        return 0.0
    line = max(lines, key=lambda s: math.dist(s['pts'][0], s['pts'][1]))
    (x1, y1), (x2, y2) = line['pts']
    if filled:
        tip = filled[0]['pts'][0]
        cx = sum(p[0] for p in filled[0]['pts']) / 3
        cy = sum(p[1] for p in filled[0]['pts']) / 3
        # the shaft end nearest the arrow head is the tail
        if math.dist((x1, y1), (cx, cy)) < math.dist((x2, y2), (cx, cy)):
            x1, y1, x2, y2 = x2, y2, x1, y1
        del tip
    return math.degrees(math.atan2(y2 - y1, x2 - x1)) % 360


def series(fig):
    return [features(sh, t) for sh, t in panels(fig)]


def _step_ok(values, tol=1e-6):
    steps = [values[i + 1] - values[i] for i in range(len(values) - 1)]
    return steps, all(abs(s - steps[0]) <= tol for s in steps)


def continue_series(fs):
    """What the next panel must show, and the rule that decided it."""
    pred, rules = {}, []
    for f in ('dots', 'count', 'sides', 'size'):
        vals = [x[f] for x in fs]
        if len(set(vals)) == 1:
            pred[f] = vals[-1]
            continue
        steps, ok = _step_ok([round(v, 2) for v in vals])
        if ok and steps and steps[0] != 0:
            pred[f] = round(vals[-1] + steps[0], 2)
            rules.append((f, f'step {steps[0]:+g}'))
        elif len(set(vals)) == 2 and all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)):
            pred[f] = vals[0] if len(vals) % 2 == 0 else vals[-1]
            rules.append((f, f'alternates {vals[0]}/{vals[1]}'))
    vals = [x['shaded'] for x in fs]
    if len(set(vals)) > 1:
        if vals == [vals[0]] * len(vals):
            pred['shaded'] = vals[0]
        elif all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)):
            pred['shaded'] = 1 - vals[-1]
            rules.append(('shaded', 'alternates'))
        else:
            pred['shaded'] = vals[-1]
    if len({x['corner'] for x in fs}) > 1 and len({x['reds'] for x in fs}) == 1:
        corners = [x['corner'] for x in fs]
        steps = [(corners[i + 1] - corners[i]) % 4 for i in range(len(corners) - 1)]
        if len(set(steps)) == 1:
            pred['corner'] = (corners[-1] + steps[0]) % 4
            rules.append(('corner', f'moves {steps[0]} corner'))
    if len({x['angle'] for x in fs}) > 1 and all(x['arrow'] for x in fs):
        angs = [x['angle'] for x in fs]
        steps = [round((angs[i + 1] - angs[i]) % 360, 1) for i in range(len(angs) - 1)]
        if len(set(steps)) == 1 and steps[0] != 0:
            pred['angle'] = round((angs[-1] + steps[0]) % 360, 1)
            rules.append(('angle', f'turns {steps[0]:g}'))
    return pred, rules


def match(pred, feats):
    for f, v in pred.items():
        got = feats[f]
        if f == 'angle':
            if min(abs((got - v) % 360), 360 - abs((got - v) % 360)) > 6:
                return False
        elif f == 'size':
            if abs(got - v) > max(2.5, TOL * max(got, v)):
                return False
        elif round(got, 2) != round(v, 2):
            return False
    return True


def option_features(option):
    return features(_shapes(option['fig']), tile_scale(option['fig']))


if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = none = 0
    for i, q in enumerate(d):
        fs = series(q['fig'])
        pred, rules = continue_series(fs)
        hits = [j for j, o in enumerate(q['options']) if match(pred, option_features(o))]
        if not rules:
            none += 1
            print(f'[{i}] no progression found across {len(fs)} panels')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} does not fit {pred}; matching {hits} (rules {rules})')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options fit {pred}: {hits}')
        else:
            ok += 1
    print(f'unique: {ok} | key does not fit: {bad} | several fit: {amb} | no rule: {none} of {len(d)}')
