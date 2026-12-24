#!/usr/bin/env python3
"""Check a rule-detection row: the panels must follow exactly one of the four stated rules.

The panels are read the same way as a pattern strip, plus the length of the arrow, which some options talk about. Each
option is a sentence, so it is turned into a test on the panel readings — "the number of dots doubles", "the arrow turns
45 degrees clockwise", "the figure is shaded at every step" — and the row passes only when exactly one of those tests
holds and the key points at it.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import pattern as PT
from figmatrix import _shapes
from figseries import features


def panels(fig):
    """The panels of the strip, with their shapes in local coordinates."""
    out = []
    for shapes in PT.panels(fig):
        out.append(shapes)
    return out


def read(fig):
    """Everything the sentences can talk about."""
    rows = []
    for shapes in panels(fig):
        f = features(shapes, 1.0)
        lines = [s for s in shapes if s['kind'] == 'line']
        f['alen'] = round(max((math.dist(s['pts'][0], s['pts'][1]) for s in lines), default=0), 1)
        rows.append(f)
    return rows


def _step(vals):
    steps = [round(vals[i + 1] - vals[i], 2) for i in range(len(vals) - 1)]
    return steps[0] if steps and all(abs(s - steps[0]) < 0.6 for s in steps) else None


def _alt(vals):
    return len(set(vals)) == 2 and all(vals[i] != vals[i + 1] for i in range(len(vals) - 1))


def holds(text, rows):
    """Does this sentence describe the panels?"""
    t = text.lower()
    dots = [r['dots'] for r in rows]
    sides = [r['sides'] for r in rows]
    size = [r['size'] for r in rows]
    count = [r['count'] for r in rows]
    shaded = [r['shaded'] for r in rows]
    angle = [r['angle'] for r in rows]
    alen = [r['alen'] for r in rows]
    if 'number of dots' in t:
        if 'doubles' in t:
            return all(abs(dots[k + 1] - 2 * dots[k]) < 0.6 for k in range(len(dots) - 1))
        if 'stays the same' in t:
            return len(set(dots)) == 1
        m = re.search(r'(increases|decreases) by (\d+)', t)
        if m:
            want = int(m.group(2)) * (1 if m.group(1) == 'increases' else -1)
            return _step(dots) == want
    if 'number of sides' in t:
        if 'stays the same' in t:
            return len(set(sides)) == 1
        if 'increases by one' in t:
            return _step(sides) == 1
        if 'decreases by one' in t:
            return _step(sides) == -1
        if 'increases' in t:
            return all(sides[k + 1] > sides[k] for k in range(len(sides) - 1))
        if 'decreases' in t:
            return all(sides[k + 1] < sides[k] for k in range(len(sides) - 1))
    if 'number of figures' in t:
        if 'doubles' in t:
            return all(abs(count[k + 1] - 2 * count[k]) < 0.6 for k in range(len(count) - 1))
        if 'stays the same' in t:
            return len(set(count)) == 1
        if 'increases by one' in t:
            return _step(count) == 1
    if 'size of the figure' in t or 'figure becomes' in t:
        if 'doubles' in t:
            return all(abs(size[k + 1] - 2 * size[k]) < 1.0 for k in range(len(size) - 1))
        if 'increases' in t or 'larger' in t:
            return all(size[k + 1] > size[k] + 0.4 for k in range(len(size) - 1))
        if 'decreases' in t or 'smaller' in t:
            return all(size[k + 1] < size[k] - 0.4 for k in range(len(size) - 1))
    if 'length of the arrow' in t:
        return all(alen[k + 1] > alen[k] + 0.3 for k in range(len(alen) - 1))
    if 'arrow' in t:
        if 'alternates' in t:
            return _alt([round(a) for a in angle])
        m = re.search(r'turns (\d+) degrees (clockwise|anticlockwise)', t)
        if m:
            want = int(m.group(1)) * (1 if m.group(2) == 'clockwise' else -1)
            steps = [round((angle[k + 1] - angle[k]) % 360, 1) for k in range(len(angle) - 1)]
            steps = [s if s <= 180 else s - 360 for s in steps]
            return steps and all(abs(s - want) < 3 for s in steps)
    if 'shaded' in t:
        if 'alternates' in t:
            return _alt(shaded)
        if 'unshaded' in t and 'at every step' in t:
            return all(s == 0 for s in shaded)
        if 'is shaded' in t and 'at every step' in t:
            return all(s == 1 for s in shaded)
    return None


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = unread = 0
    for i, q in enumerate(d):
        rows = read(q['fig'])
        verdicts = [holds(o['en'], rows) for o in q['options']]
        if any(v is None for v in verdicts):
            unread += 1
            print(f'[{i}] could not read {[o["en"] for o, v in zip(q["options"], verdicts) if v is None]}')
        true = [j for j, v in enumerate(verdicts) if v is True]
        if q['correct'] not in true:
            bad += 1
            print(f'[{i}] key {q["correct"]} ({q["options"][q["correct"]]["en"]}) does not hold; holding {true}')
        elif len(true) > 1:
            amb += 1
            print(f'[{i}] {len(true)} rules hold: {[q["options"][j]["en"] for j in true]}')
        else:
            ok += 1
    print(f'unique: {ok} | wrong: {bad} | ambiguous: {amb} | unreadable: {unread} of {len(d)}')


if __name__ == '__main__':
    main()
